"""Health & Support: checks that what Crow Media Player relies on is there and still answers the way it expects.

Run by Home Assistant itself every six hours (for binary_sensor.crow_media_player_problem), and whenever the card
editor's Health & Support asks. The card editor adds the checks that happen on the phone.
"""
from __future__ import annotations

import asyncio
import logging
from datetime import timedelta
from typing import TYPE_CHECKING

from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.event import async_call_later, async_track_time_interval
from homeassistant.util import dt as dt_util

from .const import DOMAIN

if TYPE_CHECKING:
    from .manager import CrowMedia

_LOGGER = logging.getLogger(__name__)
SIGNAL_HEALTH = f"{DOMAIN}_health"
EVERY = timedelta(hours=6)


async def _reach(m: "CrowMedia", url: str) -> str | None:
    try:
        async with asyncio.timeout(10):
            async with async_get_clientsession(m.hass).get(url, headers={"User-Agent": "CrowMediaPlayer (Home Assistant)"}) as r:
                return None if r.status < 500 else f"answered {r.status}"
    except Exception as err:  # noqa: BLE001
        return str(err) or err.__class__.__name__


async def async_check(m: "CrowMedia") -> dict:
    hass = m.hass
    comps = hass.config.components
    out: list[dict] = []

    def add(cid: str, name: str, level: str, detail: str) -> None:
        out.append({"id": cid, "name": name, "level": level, "detail": detail})

    # the speakers the cards use
    gone = [e for e in m.speakers() if not hass.states.get(e)]
    down = [e for e in m.speakers() if (s := hass.states.get(e)) and s.state == "unavailable"]
    if gone:
        add("speakers", "Speakers", "error", "Not in Home Assistant any more: " + ", ".join(gone))
    elif down:
        add("speakers", "Speakers", "warning", "Unavailable right now: " + ", ".join(down))
    else:
        add("speakers", "Speakers", "ok", f"{len(m.speakers())} answering")
    # Music Assistant (queue, favourites, Made for You, Radio Mode)
    if "music_assistant" in comps:
        add("music_assistant", "Music Assistant", "ok", "Loaded")
    else:
        add("music_assistant", "Music Assistant", "info", "Not installed: the queue, favourites and mixes need it")
    # synced lyrics
    err = await _reach(m, "https://lrclib.net/api/search?q=test")
    add("lyrics", "Lyrics", "warning" if err else "ok", f"LRCLIB can't be reached ({err})" if err else "LRCLIB answering")
    # artwork and song details
    err = await _reach(m, "https://itunes.apple.com/search?term=test&limit=1")
    add("artwork", "Artwork", "warning" if err else "ok", f"The iTunes Store can't be reached ({err})" if err else "The iTunes Store answering")
    # the AI (only matters when it's switched on in a card)
    if "ai_task" in comps and any(True for _ in hass.states.async_all("ai_task")):
        add("ai", "AI Task", "ok", "An AI Task entity is set up")
    else:
        add("ai", "AI Task", "info", "No AI Task entity: the AI features stay off")
    # the nightly backup
    s = m.house.get("settings") or {}
    if s.get("backup_error"):
        add("backups", "Backups", "error", "The last backup didn't work: " + str(s["backup_error"]))
    elif s.get("backups", True) is False:
        add("backups", "Backups", "info", "Switched off")
    else:
        add("backups", "Backups", "ok", "Last made " + (s.get("backup_last") or "not yet"))
    result = {"checked": dt_util.now().isoformat(), "checks": out,
              "problem": any(c["level"] == "error" for c in out)}
    m.health = result
    async_dispatcher_send(hass, SIGNAL_HEALTH)
    return result


def start(m: "CrowMedia"):
    """Checks every six hours (the first a minute after starting). Returns how to stop them."""
    @callback
    def run(_now=None) -> None:
        m.hass.async_create_task(_safe(m))

    stops = [async_track_time_interval(m.hass, run, EVERY), async_call_later(m.hass, 60, run)]

    def stop() -> None:
        for s in stops:
            s()
    return stop


async def _safe(m: "CrowMedia") -> None:
    try:
        await async_check(m)
    except Exception as err:  # noqa: BLE001
        _LOGGER.debug("Crow Media Player: health check failed: %s", err)
