"""Where the Crow projects are: the first dashboard view with each one's card on it.

The same file is in every Crow project. The bottom bar's Home button fans out the other Crow projects when
it's held, and each needs a place to go. They're found here, by the integration, rather than by the card,
because Home Assistant only lets administrators list dashboards from a card, and Home has to work for
everyone at home.

Future Crow projects: each integration registers itself when it's set up (register(), below) with its name,
colour and icon, and any apps of its own (Crow Messenger's Messages, Email, Feed and the rest). Every
project's Home button then offers it straight away, without the other projects needing an update. The
projects known when this file was written are listed too, for an integration that hasn't registered (an
older version).
"""
from __future__ import annotations

import inspect
from typing import Any, Callable

from homeassistant.core import HomeAssistant

REGISTRY = "crow_projects"

# id: (integration, card), for projects that haven't registered themselves
PROJECTS = {
    "homescreen": ("crow_homescreen", "custom:crow-homescreen-card"),
    "messenger": ("crow_messenger", "custom:crow-messenger-card"),
    "notes": ("crow_notes", "custom:crow-notes-card"),
    "reminders": ("crow_reminders", "custom:crow-reminders-card"),
    "timetable": ("crow_timetable", "custom:crow-timetable-card"),
    "food": ("crow_food", "custom:crow-food-card"),
    "diabetes": ("crow_diabetes", "custom:crow-diabetes-card"),
}


def register(hass: HomeAssistant, pid: str, domain: str, card: str, *, name: str | None = None,
             colour: str | None = None, icon: str | None = None,
             apps: Callable[[HomeAssistant, Any], list[dict]] | None = None) -> None:
    """A Crow project's own details, for every project's Home button.

    icon: the inside of a 24×24 line icon (its <path> and <circle> elements). apps(hass, user, card): the
    project's own apps this person can use, as [{id, name, colour, icon}], where card is the project's card
    settings from the dashboard it's on (so an app switched off in its card editor isn't offered); each is
    opened with ?crow_app=<id> on the project's view. (apps(hass, user) is still called that way.)
    """
    hass.data.setdefault(REGISTRY, {})[pid] = {
        "domain": domain, "card": card, "name": name, "colour": colour, "icon": icon, "apps": apps,
    }


def _known(hass: HomeAssistant) -> dict[str, dict]:
    out = {pid: {"domain": dom, "card": card} for pid, (dom, card) in PROJECTS.items()}
    for pid, reg in (hass.data.get(REGISTRY) or {}).items():
        out[pid] = {**out.get(pid, {}), **{k: v for k, v in reg.items() if v is not None}}
    return out


def _cards(o, found: dict, depth: int = 0) -> None:
    """Every Crow card in o, with the settings of the first of each kind."""
    if depth > 14 or not isinstance(o, (dict, list)):
        return
    if isinstance(o, list):
        for x in o:
            _cards(x, found, depth + 1)
        return
    t = o.get("type")
    if isinstance(t, str) and t.startswith("custom:crow-"):
        found.setdefault(t, o)
    for v in o.values():
        if isinstance(v, (dict, list)):
            _cards(v, found, depth + 1)


async def async_where_all(hass: HomeAssistant, user: Any = None) -> dict:
    """{id: {installed, path, dashboard, view, name, colour, icon, apps}}, looking at the default dashboard first."""
    known = _known(hass)
    out = {pid: {"installed": p["domain"] in hass.config.components, "path": None} for pid, p in known.items()}
    for pid, p in known.items():
        for k in ("name", "colour", "icon"):
            if p.get(k):
                out[pid][k] = p[k]
    want = {p["card"]: pid for pid, p in known.items() if out[pid]["installed"]}
    cards: dict = {}
    if want:
        await _find(hass, want, out, cards)
    for pid, p in known.items():
        if out[pid]["installed"] and callable(p.get("apps")):
            try:
                try:
                    takes_card = len(inspect.signature(p["apps"]).parameters) >= 3
                except (TypeError, ValueError):
                    takes_card = False
                # (an older project's apps(hass, user) doesn't take the card's settings)
                got = p["apps"](hass, user, cards.get(pid) or {}) if takes_card else p["apps"](hass, user)
                out[pid]["apps"] = [a for a in (got or []) if isinstance(a, dict) and a.get("id")]
            except Exception:  # noqa: BLE001 - a project's apps never stop the others being found
                pass
    return out


async def _find(hass: HomeAssistant, want: dict, out: dict, cards: dict) -> None:
    """Where each project's card first is, looking at the default dashboard first, and its settings there."""
    try:
        from homeassistant.components.lovelace.const import LOVELACE_DATA
        dashboards = hass.data[LOVELACE_DATA].dashboards
    except (ImportError, KeyError, AttributeError):
        lov = hass.data.get("lovelace")
        dashboards = getattr(lov, "dashboards", None) or (lov or {}).get("dashboards") or {}
    for url_path, dash in sorted(dashboards.items(), key=lambda kv: (kv[0] is not None, kv[0] or "")):
        try:
            cfg = await dash.async_load(False)
        except Exception:  # noqa: BLE001 - a dashboard in auto mode, or one that can't be read
            continue
        if not isinstance(cfg, dict):
            continue
        meta = getattr(dash, "config", None) or {}
        title = (meta.get("title") if isinstance(meta, dict) else None) or ("Overview" if url_path is None else str(url_path).replace("-", " ").title())
        base = "/" + (url_path or "lovelace")
        for i, view in enumerate(cfg.get("views") or []):
            if not isinstance(view, dict):
                continue
            found: dict = {}
            _cards(view, found)
            for card, conf in found.items():
                pid = want.get(card)
                if pid and not out[pid]["path"]:
                    out[pid].update(path=f"{base}/{view.get('path') or i}", dashboard=title, view=view.get("title") or view.get("path") or f"View {i + 1}")
                    cards[pid] = conf
