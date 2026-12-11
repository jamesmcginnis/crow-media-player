"""The Crow projects' shared web files: one address, the newest copy (the same file in every Crow project).

Every Crow integration carries the code its cards share (crow-shared.js beside this file: the Crow Apps sheet
on the Home button, and the messages and questions), and offers it here when it starts. Home Assistant then
serves one copy at /crow_shared/crow-shared.js: the newest any installed Crow integration has. Every Crow card
loads it from there, so a change to the shared code only needs shipping in one project; the others pick it
up after a restart. Each card also carries its own copy, so it still works if this address can't be reached
(and the newest of the copies loaded on a page is the one used).
"""
from __future__ import annotations

import re
from pathlib import Path

from aiohttp import web

from homeassistant.components.http import HomeAssistantView
from homeassistant.core import HomeAssistant

KEY = "crow_shared"
URL = "/crow_shared"
FILES = ("crow-shared.js",)
_VERSION = re.compile(r"CROW_SHARED_VERSION\s*=\s*(\d+)")


def _read(path: Path) -> int:
    try:
        m = _VERSION.search(path.read_text(encoding="utf-8")[:4000])
    except OSError:
        return 0
    return int(m.group(1)) if m else 0


class CrowSharedView(HomeAssistantView):
    """The shared files, from whichever Crow integration has the newest."""

    url = URL + "/{name}"
    name = "crow_shared:file"
    requires_auth = False

    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass

    async def get(self, request: web.Request, name: str) -> web.StreamResponse:
        if name not in FILES:
            raise web.HTTPNotFound()
        offers = (self.hass.data.get(KEY) or {}).get("offers") or {}
        best = max(offers.values(), key=lambda o: o["version"], default=None)
        if not best:
            raise web.HTTPNotFound()
        path = Path(best["dir"]) / name
        if not path.is_file():
            raise web.HTTPNotFound()
        # checked with Home Assistant each time (a newer copy can arrive with any Crow project's update)
        return web.FileResponse(path, headers={"Cache-Control": "no-cache"})


async def async_offer(hass: HomeAssistant, domain: str) -> None:
    """This integration's copy of the shared files, for the one address (served once, by whoever comes first)."""
    here = Path(__file__).parent
    version = await hass.async_add_executor_job(_read, here / FILES[0])
    reg = hass.data.setdefault(KEY, {"offers": {}, "view": False})
    reg["offers"][domain] = {"version": version, "dir": str(here)}
    if not reg["view"]:
        hass.http.register_view(CrowSharedView(hass))
        reg["view"] = True
