"""Crow Media Player's own backups: each person's pins, playlists, settings and listening history, and the
household's (alarms, sleep timers, resume points, Play Time), each night just after midnight.

Kept in /config/crow_media_player/backups (the last 7 to start with), so they're in Home Assistant's own backups
too. The cache of answers from outside services and the AI isn't in them: it fills itself again.
"""
from __future__ import annotations

import json
import logging
import re
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING

from homeassistant.core import callback
from homeassistant.helpers.event import async_track_time_change
from homeassistant.util import dt as dt_util

from .const import DOMAIN

if TYPE_CHECKING:
    from .manager import CrowMedia

_LOGGER = logging.getLogger(__name__)
_NAME = re.compile(r"^crow-media-[\w\-]+\.json$")
KEEP_CHOICES = (3, 7, 14, 30)


def folder(m: "CrowMedia") -> Path:
    return Path(m.hass.config.path(DOMAIN, "backups"))


def settings(m: "CrowMedia") -> dict:
    return m.house.setdefault("settings", {})


def keep(m: "CrowMedia") -> int:
    k = int(settings(m).get("backups_keep") or 7)
    return k if k in KEEP_CHOICES else 7


async def async_backup(m: "CrowMedia", why: str = "nightly") -> str:
    payload = {"version": 1, "made": dt_util.now().isoformat(), "why": why,
               "users": m.users, "house": {k: v for k, v in m.house.items()}}
    text = json.dumps(payload, ensure_ascii=False, default=str)
    n = keep(m)

    def write() -> str:
        d = folder(m)
        d.mkdir(parents=True, exist_ok=True)
        name = f"crow-media-{datetime.now().strftime('%Y-%m-%d-%H%M%S')}-{why}.json"
        (d / name).write_text(text, encoding="utf-8")
        files = sorted((f for f in d.iterdir() if _NAME.match(f.name)), key=lambda f: f.stat().st_mtime, reverse=True)
        for f in files[n:]:
            f.unlink(missing_ok=True)
        return name

    name = await m.hass.async_add_executor_job(write)
    settings(m)["backup_last"] = dt_util.now().isoformat()
    m.save_house()
    m.hass.bus.async_fire(f"{DOMAIN}_backup_made", {"file": name, "why": why})
    return name


async def async_list(m: "CrowMedia") -> list[dict]:
    def read() -> list[dict]:
        d = folder(m)
        if not d.is_dir():
            return []
        out = []
        for f in sorted((f for f in d.iterdir() if _NAME.match(f.name)), key=lambda f: f.stat().st_mtime, reverse=True):
            st = f.stat()
            out.append({"file": f.name, "size": st.st_size,
                        "made": dt_util.utc_from_timestamp(st.st_mtime).isoformat()})
        return out
    return await m.hass.async_add_executor_job(read)


async def async_restore(m: "CrowMedia", name: str) -> None:
    if not _NAME.match(name or ""):
        raise ValueError("That isn't a Crow Media Player backup")

    def read() -> dict:
        return json.loads((folder(m) / name).read_text(encoding="utf-8"))

    try:
        data = await m.hass.async_add_executor_job(read)
    except (OSError, ValueError) as err:
        raise ValueError("That backup couldn't be read") from err
    if not isinstance(data, dict) or not isinstance(data.get("users"), dict) or not isinstance(data.get("house"), dict):
        raise ValueError("That backup is empty or damaged")
    # a copy of how things are now first, so a restore can be undone
    await async_backup(m, "before-restore")
    keep_settings = dict(settings(m))
    m.users = data["users"]
    m.house = data["house"]
    m.house["settings"] = {**(m.house.get("settings") or {}), **keep_settings}
    for k, v in (("log", {}), ("sleep", {}), ("alarms", []), ("speakers", []), ("podcasts", {}), ("releases", {}),
                 ("muted", {}), ("resume", {})):
        m.house.setdefault(k, v)
    m._stats = None  # noqa: SLF001 - worked out again from the restored history
    m.save_users()
    m.save_house()
    m.changed()
    m.push_state()


def start(m: "CrowMedia"):
    """The nightly backup, just after midnight. Returns how to stop it."""
    @callback
    def nightly(_now=None) -> None:
        if settings(m).get("backups", True) is False:
            return
        m.hass.async_create_task(_safe(m))

    return async_track_time_change(m.hass, nightly, hour=0, minute=5, second=30)


async def _safe(m: "CrowMedia") -> None:
    try:
        await async_backup(m)
    except Exception as err:  # noqa: BLE001 - a failed backup is reported by Health & Support, not raised
        settings(m)["backup_error"] = str(err)
        _LOGGER.warning("Crow Media Player: the nightly backup didn't work: %s", err)
