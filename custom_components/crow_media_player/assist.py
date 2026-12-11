"""Crow Media Player in Assist: quick phrases that need no AI.

* "Play {what} in the {room}" / "Play {what}" - a pin (station, playlist, album, artist, podcast, audiobook) by its
  name first, then a radio station by its name, then (on a Music Assistant speaker) anything Music Assistant finds
* "What's playing [in the {room}]?" - the song, station or show on that speaker (or whichever is playing)
* "Favourite this song" / "Add this song to my favourites" - the song playing now, in Music Assistant's favourites
* "Turn it up / down [in the {room}]" - the volume, a step at a time
* "Pause the music [in the {room}]" / "Pause everywhere"

The room is matched against the speakers' names. Switched on and off in the card editor (Assist), for everyone.
"""
from __future__ import annotations

import logging
from typing import Any

from homeassistant.core import HomeAssistant

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

PLAY = ["play {what} (in|on) [the] {room}", "play {what}", "put on {what} (in|on) [the] {room}", "put on {what}"]
NOW = ["what's playing [(in|on) [the] {room}]", "what is playing [(in|on) [the] {room}]",
       "what('s| is) this song", "what song is this", "who('s| is) this"]
FAV = ["favourite this [song]", "favorite this [song]", "add this [song] to my (favourites|favorites)",
       "I (love|like) this song"]
VOL = ["turn it (up|down) [(in|on) [the] {room}]", "turn the music (up|down) [(in|on) [the] {room}]",
       "make it (louder|quieter) [(in|on) [the] {room}]"]
PAUSE = ["pause the music [(in|on) [the] {room}]", "stop the music [(in|on) [the] {room}]", "pause everywhere",
         "stop the music everywhere"]


def _ent(result: Any, key: str) -> str:
    ents = getattr(result, "entities", None) or {}
    e = ents.get(key)
    return str(getattr(e, "value", "") or "").strip() if e else ""


def _speakers(hass: HomeAssistant) -> list[str]:
    m = hass.data.get(DOMAIN)
    out = list(m.speakers()) if m else []
    return out or [s.entity_id for s in hass.states.async_all("media_player")]


def _room(hass: HomeAssistant, room: str) -> str | None:
    """The speaker whose name best matches the room, or the one playing (or last played) when no room is said."""
    eids = _speakers(hass)
    if room:
        want = room.lower().strip()
        best = None
        for eid in eids:
            st = hass.states.get(eid)
            name = str((st.attributes.get("friendly_name") if st else "") or eid.split(".", 1)[1].replace("_", " ")).lower()
            if name == want:
                return eid
            if want in name or name in want:
                best = best or eid
        return best
    playing = [e for e in eids if (hass.states.get(e) and hass.states.get(e).state == "playing")]
    if playing:
        return playing[0]
    paused = [e for e in eids if (hass.states.get(e) and hass.states.get(e).state == "paused")]
    return paused[0] if paused else (eids[0] if eids else None)


def _name(hass: HomeAssistant, eid: str) -> str:
    st = hass.states.get(eid)
    return str((st.attributes.get("friendly_name") if st else "") or eid.split(".", 1)[1].replace("_", " ").title())


def register_sentences(hass: HomeAssistant):
    """Adds the phrases to Assist. Returns how to take them away (None if Assist isn't there)."""
    try:
        from homeassistant.components.conversation.agent_manager import get_agent_manager
        from homeassistant.components.conversation.trigger import TriggerDetails
    except ImportError:
        return None

    def on() -> bool:
        m = hass.data.get(DOMAIN)
        return bool(m) and (m.house.get("settings") or {}).get("assist", True) is not False

    async def play(user_input, result) -> str | None:
        m = hass.data.get(DOMAIN)
        if not m or not on():
            return None
        what, room = _ent(result, "what"), _ent(result, "room")
        eid = _room(hass, room)
        if not eid:
            return f"I couldn't find a speaker called {room}." if room else "There's no speaker to play on."
        uid = getattr(getattr(user_input, "context", None), "user_id", None)
        try:
            found = m.find_pin(what, uid=uid) or m.find_pin(what)
            if found:
                await m.async_play_item(eid, *found)
                return f"Playing {found[1].get('name') or found[1].get('title') or what} on {_name(hass, eid)}."
            if m._is_ma(eid) and hass.services.has_service("music_assistant", "play_media"):  # noqa: SLF001
                await hass.services.async_call("music_assistant", "play_media",
                                               {"entity_id": eid, "media_id": what, "enqueue": "replace"}, blocking=True)
                return f"Playing {what} on {_name(hass, eid)}."
            got = await m.async_play_station(eid, what)
            return f"Playing {got} on {_name(hass, eid)}."
        except Exception as err:  # noqa: BLE001 - said back rather than failing
            _LOGGER.debug("Crow Media Player: Assist couldn't play %s: %s", what, err)
            return f"I couldn't find {what} to play."

    async def now(user_input, result) -> str | None:
        m = hass.data.get(DOMAIN)
        if not m or not on():
            return None
        room = _ent(result, "room")
        eid = _room(hass, room)
        st = hass.states.get(eid) if eid else None
        if not st or st.state not in ("playing", "paused"):
            return f"Nothing's playing in the {room}." if room else "Nothing's playing."
        a = st.attributes
        title = a.get("media_title") or a.get("media_series_title") or a.get("app_name")
        artist = a.get("media_artist") or a.get("media_album_artist")
        if not title:
            return f"Something's playing on {_name(hass, eid)}, but it isn't saying what."
        paused = " (paused)" if st.state == "paused" else ""
        return f"{title}{' by ' + artist if artist else ''}, on {_name(hass, eid)}{paused}."

    async def fav(user_input, result) -> str | None:
        m = hass.data.get(DOMAIN)
        if not m or not on():
            return None
        eid = _room(hass, "")
        st = hass.states.get(eid) if eid else None
        a = st.attributes if st else {}
        if not a.get("media_title"):
            return "Nothing's playing to favourite."
        from .favourites import async_favourite
        try:
            await async_favourite(hass, m, uri=None, artist=a.get("media_artist"), title=a.get("media_title"),
                                  favourite=True, album=a.get("media_album_name"))
        except Exception as err:  # noqa: BLE001
            return str(err) or "I couldn't add that to your favourites."
        hass.bus.async_fire(f"{DOMAIN}_favourite_added", {"entity_id": eid, "title": a.get("media_title"),
                                                          "artist": a.get("media_artist")})
        return f"Added {a.get('media_title')} to your favourites."

    async def vol(user_input, result) -> str | None:
        if not on():
            return None
        room = _ent(result, "room")
        eid = _room(hass, room)
        st = hass.states.get(eid) if eid else None
        if not st:
            return "There's no speaker to change."
        text = (getattr(user_input, "text", "") or "").lower()
        up = any(w in text for w in ("up", "louder"))
        level = float(st.attributes.get("volume_level") or 0)
        level = max(0.0, min(1.0, level + (0.1 if up else -0.1)))
        await hass.services.async_call("media_player", "volume_set", {"entity_id": eid, "volume_level": round(level, 2)}, blocking=True)
        return f"{_name(hass, eid)} is at {round(level * 100)} percent."

    async def pause(user_input, result) -> str | None:
        if not on():
            return None
        text = (getattr(user_input, "text", "") or "").lower()
        room = _ent(result, "room")
        if "everywhere" in text:
            eids = [s.entity_id for s in hass.states.async_all("media_player") if s.state == "playing"]
        else:
            eid = _room(hass, room)
            eids = [eid] if eid else []
        if not eids:
            return "Nothing's playing."
        await hass.services.async_call("media_player", "media_pause", {"entity_id": eids}, blocking=True)
        return "Paused." if len(eids) == 1 else f"Paused {len(eids)} speakers."

    try:
        mgr = get_agent_manager(hass)
        undo = [mgr.register_trigger(TriggerDetails(sentences=PLAY, callback=play)),
                mgr.register_trigger(TriggerDetails(sentences=NOW, callback=now)),
                mgr.register_trigger(TriggerDetails(sentences=FAV, callback=fav)),
                mgr.register_trigger(TriggerDetails(sentences=VOL, callback=vol)),
                mgr.register_trigger(TriggerDetails(sentences=PAUSE, callback=pause))]
    except Exception as err:  # noqa: BLE001
        _LOGGER.debug("Crow Media Player: couldn't add Assist phrases: %s", err)
        return None

    def remove() -> None:
        for u in undo:
            try:
                u()
            except Exception:  # noqa: BLE001
                pass

    return remove
