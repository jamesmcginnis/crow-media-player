"""What the card asks the integration for, over Home Assistant's websocket."""
from __future__ import annotations

import functools
import logging

import voluptuous as vol

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback

from . import ai
from .const import DOMAIN
from .favourites import TYPES as FAV_TYPES, NoMusicAssistant, async_favourite, favourite_times
from .playlists import async_save_playlist

_LOGGER = logging.getLogger(__name__)


def _m(hass: HomeAssistant):
    m = hass.data.get(DOMAIN)
    if not m:
        raise websocket_api.HomeAssistantError("Crow Media Player isn't set up")
    return m


def _errors(fn):
    @functools.wraps(fn)
    async def wrapper(hass, connection, msg):
        try:
            await fn(hass, connection, msg)
        except (ValueError, TimeoutError) as err:
            connection.send_error(msg["id"], "invalid_format" if isinstance(err, ValueError) else "timeout",
                                  str(err) or "That took too long")
    return wrapper


@callback
def async_register(hass: HomeAssistant) -> None:
    for cmd in (ws_info, ws_subscribe, ws_data_get, ws_data_set, ws_log, ws_log_forget, ws_register, ws_sleep_set,
                ws_sleep_cancel, ws_alarm_save, ws_alarm_delete, ws_alarm_test, ws_ai, ws_ai_forget, ws_discover,
                ws_mixes, ws_mixes_make, ws_mixes_play, ws_resume, ws_screen_time, ws_screen_time_art, ws_favourite, ws_favourite_times, ws_playlist_save,
                ws_crow_where, ws_homescreen_where, ws_now_playing, ws_settings_get, ws_settings_set, ws_backup_list,
                ws_backup_make, ws_backup_restore, ws_health, ws_keys_set, ws_options_get, ws_options_set):
        websocket_api.async_register_command(hass, cmd)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/info"})
@websocket_api.async_response
async def ws_info(hass, connection, msg) -> None:
    from . import async_module_urls  # noqa: PLC0415 - the package imports this module
    m = _m(hass)
    connection.send_result(msg["id"], {"version": hass.data.get(f"{DOMAIN}_version"), "modules": await async_module_urls(hass),
                                       "is_admin": connection.user.is_admin, "favourites": True, "fav_times": True, "playlists": True, "playtime_art": True, **m.state_view()})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/subscribe"})
@callback
def ws_subscribe(hass, connection, msg) -> None:
    m = _m(hass)

    @callback
    def send(event: dict) -> None:
        connection.send_message(websocket_api.event_message(msg["id"], event))

    connection.subscriptions[msg["id"]] = m.subscribe(send)
    connection.send_result(msg["id"])


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/data/get", vol.Required("key"): vol.All(str, vol.Length(max=80))})
@websocket_api.async_response
async def ws_data_get(hass, connection, msg) -> None:
    value = await _m(hass).async_data_get(connection.user.id, msg["key"])
    connection.send_result(msg["id"], {"value": value})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/data/set", vol.Required("key"): vol.All(str, vol.Length(max=80)),
                                  vol.Required("value"): object})
@websocket_api.async_response
@_errors
async def ws_data_set(hass, connection, msg) -> None:
    _m(hass).data_set(connection.user.id, msg["key"], msg["value"])
    connection.send_result(msg["id"], {})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/log", vol.Optional("since", default=0): vol.Coerce(int)})
@websocket_api.async_response
async def ws_log(hass, connection, msg) -> None:
    connection.send_result(msg["id"], {"entries": _m(hass).log_since(msg["since"])})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/log/forget", vol.Optional("keys"): [str],
                                  vol.Optional("everything", default=False): bool})
@websocket_api.async_response
async def ws_log_forget(hass, connection, msg) -> None:
    if msg["everything"] and not connection.user.is_admin:
        raise websocket_api.Unauthorized()
    _m(hass).forget_plays(msg.get("keys"), everything=msg["everything"])
    connection.send_result(msg["id"], {})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/register", vol.Required("entities"): [str]})
@websocket_api.async_response
async def ws_register(hass, connection, msg) -> None:
    _m(hass).register_speakers(msg["entities"][:20])
    connection.send_result(msg["id"], {})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/sleep/set", vol.Required("entity_id"): str,
                                  vol.Optional("minutes"): vol.All(vol.Coerce(float), vol.Range(min=0.1, max=24 * 60)),
                                  vol.Optional("end_of_track", default=False): bool, vol.Optional("volume_entity"): str})
@websocket_api.async_response
@_errors
async def ws_sleep_set(hass, connection, msg) -> None:
    if not msg["entity_id"].startswith("media_player."):
        raise ValueError("Choose a speaker")
    view = _m(hass).sleep_set(msg["entity_id"], minutes=msg.get("minutes"), end_of_track=msg["end_of_track"],
                              volume_entity=msg.get("volume_entity"))
    connection.send_result(msg["id"], {"timer": view})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/sleep/cancel", vol.Required("entity_id"): str})
@websocket_api.async_response
async def ws_sleep_cancel(hass, connection, msg) -> None:
    _m(hass).sleep_cancel(msg["entity_id"], restore=True)
    connection.send_result(msg["id"], {})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/alarm/save", vol.Required("alarm"): dict})
@websocket_api.async_response
@_errors
async def ws_alarm_save(hass, connection, msg) -> None:
    connection.send_result(msg["id"], {"alarm": _m(hass).alarm_save(msg["alarm"]), "alarms": _m(hass).alarms_view()})


# "id" is Home Assistant's own message number on every websocket message, so a mix or alarm is named
# by mix_id / alarm_id (sent as "id" it was overwritten by the message number: "expected str at 'id'")
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/alarm/delete", vol.Required("alarm_id"): str})
@websocket_api.async_response
async def ws_alarm_delete(hass, connection, msg) -> None:
    _m(hass).alarm_delete(msg["alarm_id"])
    connection.send_result(msg["id"], {"alarms": _m(hass).alarms_view()})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/alarm/test", vol.Required("alarm_id"): str})
@websocket_api.async_response
@_errors
async def ws_alarm_test(hass, connection, msg) -> None:
    m = _m(hass)
    a = next((x for x in m.house["alarms"] if x["id"] == msg["alarm_id"]), None)
    if not a:
        raise ValueError("That alarm has gone")
    hass.async_create_task(m.async_ring(a))
    connection.send_result(msg["id"], {})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/ai", vol.Required("text"): vol.All(str, vol.Length(max=60000)),
                                  vol.Optional("agent_id"): vol.Any(str, None), vol.Optional("language"): vol.Any(str, None),
                                  vol.Optional("cache", default=False): bool})
@websocket_api.async_response
async def ws_ai(hass, connection, msg) -> None:
    m = _m(hass)
    try:
        out = await ai.async_process(hass, m, connection.context(msg), msg["text"], msg.get("agent_id"), msg.get("language"), msg["cache"])
    except TimeoutError:
        connection.send_error(msg["id"], "timeout", "The AI took too long to answer")
        return
    except Exception as err:  # noqa: BLE001 - the card shows its own friendly message
        connection.send_error(msg["id"], "ai_failed", str(err) or "The AI couldn't answer")
        return
    connection.send_result(msg["id"], out)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/ai/forget"})
@websocket_api.async_response
async def ws_ai_forget(hass, connection, msg) -> None:
    connection.send_result(msg["id"], {"forgotten": ai.forget(_m(hass))})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/discover"})
@websocket_api.async_response
async def ws_discover(hass, connection, msg) -> None:
    m = _m(hass)
    connection.send_result(msg["id"], {"episodes": m.house["podcasts"].get("episodes", []),
                                       "releases": m.house["releases"].get("albums", [])})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/mixes"})
@websocket_api.async_response
async def ws_mixes(hass, connection, msg) -> None:
    connection.send_result(msg["id"], _m(hass).mixes.view())


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/mixes/make", vol.Optional("kinds"): [str]})
@websocket_api.async_response
async def ws_mixes_make(hass, connection, msg) -> None:
    m = _m(hass)
    if not connection.user.is_admin:
        raise websocket_api.Unauthorized()
    if not m.mixes.ma_entry_id():
        connection.send_error(msg["id"], "no_music_assistant", "Made for You mixes need Music Assistant")
        return
    hass.async_create_task(m.mixes.async_make(msg.get("kinds") or None))
    connection.send_result(msg["id"], {})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/mixes/play", vol.Required("mix_id"): str, vol.Required("entity_id"): str,
                                  vol.Optional("mode", default="replace"): vol.In(["replace", "next", "add"]),
                                  vol.Optional("shuffle", default=False): bool, vol.Optional("start", default=0): vol.Coerce(int)})
@websocket_api.async_response
async def ws_mixes_play(hass, connection, msg) -> None:
    m = _m(hass)
    mix = m.house["mixes"].get(msg["mix_id"])
    if not mix:
        connection.send_error(msg["id"], "not_found", "That mix has gone")
        return
    try:
        n = await m.mixes.async_play(msg["entity_id"], mix, mode=msg["mode"], shuffle=msg["shuffle"], start=msg["start"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    except Exception as err:  # noqa: BLE001 - Music Assistant's own message
        connection.send_error(msg["id"], "play_failed", str(err) or "Music Assistant couldn't play it")
        return
    connection.send_result(msg["id"], {"songs": n})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/resume", vol.Required("entity_id"): str})
@websocket_api.async_response
async def ws_resume(hass, connection, msg) -> None:
    try:
        out = await _m(hass).async_resume(msg["entity_id"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    except Exception as err:  # noqa: BLE001 - the speaker's own message
        connection.send_error(msg["id"], "resume_failed", str(err) or "The speaker couldn't carry on")
        return
    connection.send_result(msg["id"], out)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/screen_time",
                                  vol.Optional("days", default=7): vol.All(vol.Coerce(int), vol.Range(min=1, max=400))})
@websocket_api.async_response
async def ws_screen_time(hass, connection, msg) -> None:
    """How long each Apple TV has been in use, day by day (see screentime.py)."""
    screen = getattr(_m(hass), "screen", None)
    if not screen:
        raise websocket_api.HomeAssistantError("Play Time isn't running")
    connection.send_result(msg["id"], screen.view(msg["days"]))


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/screen_time_art",
                                  vol.Required("keys"): vol.All([str], vol.Length(max=80))})
@websocket_api.async_response
async def ws_screen_time_art(hass, connection, msg) -> None:
    """The pictures kept for Play Time's titles (see playtime_art.py), by title key."""
    screen = getattr(_m(hass), "screen", None)
    if not screen:
        raise websocket_api.HomeAssistantError("Play Time isn't running")
    connection.send_result(msg["id"], {"art": await screen.art.async_get(msg["keys"])})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/favourite/times"})
@callback
def ws_favourite_times(hass, connection, msg) -> None:
    """When each favourite was added from the card (address or name -> milliseconds), newest first in lists."""
    connection.send_result(msg["id"], {"times": favourite_times(_m(hass))})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/favourite", vol.Optional("uri"): str,
                                  vol.Optional("artist"): str, vol.Optional("title"): str, vol.Optional("album"): str,
                                  vol.Optional("media_type", default="track"): vol.In(list(FAV_TYPES)),
                                  vol.Optional("favourite"): vol.Any(bool, None)})
@websocket_api.async_response
async def ws_favourite(hass, connection, msg) -> None:
    """Add to Music Assistant's favourites, take off them, or ask (no "favourite")."""
    try:
        out = await async_favourite(hass, _m(hass), uri=msg.get("uri"), artist=msg.get("artist"), title=msg.get("title"),
                                    media_type=msg["media_type"], favourite=msg.get("favourite"),
                                    album=msg.get("album"))
    except NoMusicAssistant as err:
        connection.send_error(msg["id"], "no_music_assistant", str(err))
        return
    except ValueError as err:
        connection.send_error(msg["id"], "not_found", str(err))
        return
    except Exception as err:  # noqa: BLE001 - Music Assistant's own message
        _LOGGER.debug("Favourite failed: %s", err, exc_info=True)
        connection.send_error(msg["id"], "favourite_failed", str(err) or "Music Assistant couldn't change the favourites")
        return
    if msg.get("favourite") is True:
        # for automations (event.crow_media_household)
        hass.bus.async_fire(f"{DOMAIN}_favourite_added", {"title": msg.get("title"), "artist": msg.get("artist"),
                                                          "media_type": msg["media_type"], "uri": out.get("uri")})
    connection.send_result(msg["id"], out)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/playlist/save", vol.Required("name"): vol.All(str, vol.Length(min=1, max=200)),
                                  vol.Optional("queue_id"): str, vol.Optional("uris"): [str],
                                  vol.Optional("songs"): [{vol.Optional("title"): str, vol.Optional("artist"): str, vol.Optional("album"): str,
                                                             vol.Optional("uri"): str}]})
@websocket_api.async_response
async def ws_playlist_save(hass, connection, msg) -> None:
    """Save songs (a queue, uris, or songs by name) as a new Music Assistant playlist."""
    try:
        out = await async_save_playlist(hass, _m(hass), name=msg["name"].strip(), uris=msg.get("uris"),
                                        songs=msg.get("songs"), queue_id=msg.get("queue_id"))
    except NoMusicAssistant as err:
        connection.send_error(msg["id"], "no_music_assistant", str(err))
        return
    except ValueError as err:
        connection.send_error(msg["id"], "not_found", str(err))
        return
    except Exception as err:  # noqa: BLE001 - Music Assistant's own message
        _LOGGER.debug("Saving a playlist failed: %s", err, exc_info=True)
        connection.send_error(msg["id"], "playlist_failed", str(err) or "Music Assistant couldn't make the playlist")
        return
    connection.send_result(msg["id"], out)


# ── the Crow projects, Homescreen, and the app's settings ───────────────────────────────────────────────────────
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/crow/where"})
@websocket_api.async_response
async def ws_crow_where(hass, connection, msg) -> None:
    """Where every Crow project is, for the Crow Apps sheet on the Home button (crow_projects.py)."""
    from . import crow_projects  # noqa: PLC0415
    connection.send_result(msg["id"], {"projects": await crow_projects.async_where_all(hass, connection.user)})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/homescreen/where"})
@websocket_api.async_response
async def ws_homescreen_where(hass, connection, msg) -> None:
    """Where Crow Homescreen is, for the bottom bar's Home button (homescreen.py)."""
    from . import homescreen  # noqa: PLC0415
    connection.send_result(msg["id"], {"installed": homescreen.installed(hass), "views": await homescreen.async_where(hass)})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/now_playing", vol.Optional("entity_id"): str})
@callback
def ws_now_playing(hass, connection, msg) -> None:
    """What a speaker is playing, for Crow Homescreen's Now Playing widget: the speaker asked for, or the one playing
    (or last playing) among the speakers the cards use."""
    m = _m(hass)
    eids = list(m.speakers())
    eid = msg.get("entity_id")
    if not eid:
        playing = [e for e in eids if (s := hass.states.get(e)) and s.state == "playing"]
        paused = [e for e in eids if (s := hass.states.get(e)) and s.state == "paused"]
        eid = (playing or paused or eids or [None])[0]
    st = hass.states.get(eid) if eid else None
    if not st:
        connection.send_result(msg["id"], {"entity_id": eid, "state": None})
        return
    a = st.attributes
    n = m.now.get(eid) or {}
    connection.send_result(msg["id"], {
        "entity_id": eid, "speaker": a.get("friendly_name"), "state": st.state, "kind": n.get("kind"),
        "title": a.get("media_title") or a.get("media_series_title"), "artist": a.get("media_artist"),
        "album": a.get("media_album_name"), "art": a.get("entity_picture"), "duration": a.get("media_duration"),
        "position": a.get("media_position"), "position_at": str(a.get("media_position_updated_at") or "") or None,
        "volume": a.get("volume_level"), "shuffle": a.get("shuffle"), "repeat": a.get("repeat"),
        "quality": n.get("quality"), "radio_mode": n.get("radio_mode")})


SETTINGS_SCHEMA = vol.Schema({
    vol.Optional("assist"): bool, vol.Optional("backups"): bool, vol.Optional("backups_keep"): vol.In([3, 7, 14, 30]),
    vol.Optional("panel"): vol.Schema({vol.Optional("enabled"): bool, vol.Optional("title"): vol.All(str, vol.Length(max=40)),
                                       vol.Optional("icon"): vol.All(str, vol.Length(max=60)), vol.Optional("config"): dict}),
})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/settings/get"})
@callback
def ws_settings_get(hass, connection, msg) -> None:
    s = _m(hass).house.get("settings") or {}
    p = s.get("panel") or {}
    connection.send_result(msg["id"], {"assist": s.get("assist", True) is not False, "backups": s.get("backups", True) is not False,
                                       "backups_keep": s.get("backups_keep") or 7, "backup_last": s.get("backup_last"),
                                       "panel": {"enabled": bool(p.get("enabled")), "title": p.get("title") or "Crow Media",
                                                 "icon": p.get("icon") or "mdi:music-circle"},
                                       "is_admin": connection.user.is_admin})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/settings/set", vol.Required("settings"): SETTINGS_SCHEMA})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_settings_set(hass, connection, msg) -> None:
    m = _m(hass)
    s = m.house.setdefault("settings", {})
    new = msg["settings"]
    for k in ("assist", "backups", "backups_keep"):
        if k in new:
            s[k] = new[k]
    if "panel" in new:
        s["panel"] = {**(s.get("panel") or {}), **new["panel"]}
    m.save_house()
    if "panel" in new:
        from . import async_panel_sync  # noqa: PLC0415 - the package imports this module
        await async_panel_sync(hass)
    connection.send_result(msg["id"], {"ok": True})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/backup/list"})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_backup_list(hass, connection, msg) -> None:
    from . import backup  # noqa: PLC0415
    m = _m(hass)
    connection.send_result(msg["id"], {"backups": await backup.async_list(m), "keep": backup.keep(m)})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/backup/make"})
@websocket_api.require_admin
@websocket_api.async_response
@_errors
async def ws_backup_make(hass, connection, msg) -> None:
    from . import backup  # noqa: PLC0415
    try:
        name = await backup.async_backup(_m(hass), "manual")
    except OSError as err:
        raise ValueError(f"The backup couldn't be written: {err}") from err
    connection.send_result(msg["id"], {"file": name})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/backup/restore", vol.Required("file"): vol.All(str, vol.Length(max=200))})
@websocket_api.require_admin
@websocket_api.async_response
@_errors
async def ws_backup_restore(hass, connection, msg) -> None:
    from . import backup  # noqa: PLC0415
    await backup.async_restore(_m(hass), msg["file"])
    connection.send_result(msg["id"], {"ok": True})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/health", vol.Optional("run", default=False): bool})
@websocket_api.async_response
async def ws_health(hass, connection, msg) -> None:
    """Health & Support: the last check (or a new one when asked)."""
    from . import health  # noqa: PLC0415
    m = _m(hass)
    res = await health.async_check(m) if msg["run"] or not getattr(m, "health", None) else m.health
    connection.send_result(msg["id"], res)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/keys/set", vol.Optional("tmdb_key"): vol.All(str, vol.Length(max=500))})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_keys_set(hass, connection, msg) -> None:
    """A card's own TheMovieDB key moved into Configure (so it's no longer in the dashboard's settings)."""
    m = _m(hass)
    opts = dict(m.entry.options)
    if "tmdb_key" in msg:
        opts["tmdb_key"] = msg["tmdb_key"].strip()
    hass.config_entries.async_update_entry(m.entry, options=opts)
    connection.send_result(msg["id"], {"ok": True})


# ── The household's choices from Configure, for the card's visual editor: which speakers Listening Recap counts, the
# TheMovieDB and Discogs keys, notifications and the Made for You mixes. The keys are only ever written from here,
# never read back (the editor is told whether there is one), so they stay in Home Assistant.
_OPT_BOOLS = ("notify_podcasts", "notify_releases", "mixes", "notify_mixes")


def _str_list(v):
    return [x for x in v if isinstance(x, str)] if isinstance(v, list) else []


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/options/get"})
@callback
def ws_options_get(hass, connection, msg) -> None:
    from .config_flow import CrowMediaPlayerOptionsFlow  # noqa: PLC0415
    from .mixes import DAYS, KINDS  # noqa: PLC0415
    o = _m(hass).entry.options
    notify = sorted(f"notify.{s}" for s in hass.services.async_services().get("notify", {})
                    if s not in ("send_message", "persistent_notification"))
    connection.send_result(msg["id"], {
        "speakers": _str_list(o.get("speakers")), "notify": _str_list(o.get("notify")),
        **{k: bool(o.get(k, k == "mixes")) for k in _OPT_BOOLS},
        "mix_kinds": CrowMediaPlayerOptionsFlow._mix_kinds(o), "mix_day": o.get("mix_day", "mon"), "mix_agent": o.get("mix_agent") or "",
        "has_tmdb": bool(str(o.get("tmdb_key") or "").strip()), "has_discogs": bool(str(o.get("discogs_token") or "").strip()),
        "kinds": list(KINDS), "days": list(DAYS), "notify_services": notify, "is_admin": connection.user.is_admin})


@websocket_api.websocket_command({
    vol.Required("type"): f"{DOMAIN}/options/set",
    vol.Required("options"): vol.Schema({
        vol.Optional("speakers"): [vol.All(str, vol.Length(max=255))],
        vol.Optional("notify"): [vol.All(str, vol.Length(max=255))],
        **{vol.Optional(k): bool for k in _OPT_BOOLS},
        vol.Optional("mix_kinds"): [str],
        vol.Optional("mix_day"): str,
        vol.Optional("mix_agent"): vol.Any(None, vol.All(str, vol.Length(max=255))),
        vol.Optional("tmdb_key"): vol.All(str, vol.Length(max=500)),
        vol.Optional("discogs_token"): vol.All(str, vol.Length(max=500)),
    }),
})
@websocket_api.require_admin
@websocket_api.async_response
@_errors
async def ws_options_set(hass, connection, msg) -> None:
    from .mixes import DAYS, KINDS  # noqa: PLC0415
    m = _m(hass)
    new = msg["options"]
    opts = dict(m.entry.options)
    for k in ("speakers", "notify", *_OPT_BOOLS):
        if k in new:
            opts[k] = new[k]
    if "mix_kinds" in new:
        opts["mix_kinds"] = [k for k in new["mix_kinds"] if k in KINDS]
        opts["mix_kinds_seen"] = list(KINDS)
    if "mix_day" in new:
        if new["mix_day"] not in DAYS:
            raise ValueError("That isn't a day of the week")
        opts["mix_day"] = new["mix_day"]
    # an empty agent, key or token: taken out (Home Assistant's AI Task chooses the mixes; no TMDB or Discogs)
    for k in ("mix_agent", "tmdb_key", "discogs_token"):
        if k in new:
            v = str(new[k] or "").strip()
            if v:
                opts[k] = v
            else:
                opts.pop(k, None)
    hass.config_entries.async_update_entry(m.entry, options=opts)
    connection.send_result(msg["id"], {"ok": True})
