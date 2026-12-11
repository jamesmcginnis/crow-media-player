"""Where Crow Homescreen is: the dashboards and views with its card on them.

Found here, by the integration, rather than by the card: Home Assistant only lets administrators list dashboards
from a card, and the bottom bar's Home Screen button has to work for everyone at home.
"""
from __future__ import annotations

import logging

from homeassistant.core import HomeAssistant

_LOGGER = logging.getLogger(__name__)
CARD = "custom:crow-homescreen-card"
DOMAIN_HS = "crow_homescreen"


def installed(hass: HomeAssistant) -> bool:
    return DOMAIN_HS in hass.config.components


def _has_card(o, depth: int = 0) -> bool:
    if depth > 14 or not isinstance(o, (dict, list)):
        return False
    if isinstance(o, list):
        return any(_has_card(x, depth + 1) for x in o)
    if o.get("type") == CARD:
        return True
    return any(_has_card(v, depth + 1) for v in o.values() if isinstance(v, (dict, list)))


async def async_where(hass: HomeAssistant) -> list[dict]:
    """Every view with the Crow Homescreen card: [{path, dashboard, view}], the default dashboard first."""
    if not installed(hass):
        return []
    try:
        from homeassistant.components.lovelace.const import LOVELACE_DATA
        dashboards = hass.data[LOVELACE_DATA].dashboards
    except (ImportError, KeyError, AttributeError):
        lov = hass.data.get("lovelace")
        dashboards = getattr(lov, "dashboards", None) or (lov or {}).get("dashboards") or {}
    out: list[dict] = []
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
            if isinstance(view, dict) and _has_card(view):
                out.append({"path": f"{base}/{view.get('path') or i}", "dashboard": title, "view": view.get("title") or view.get("path") or f"View {i + 1}"})
    return out
