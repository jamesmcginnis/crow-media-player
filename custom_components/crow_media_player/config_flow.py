"""Config flow for Crow Media Player: one step to add it, and Configure for the household's choices."""
from __future__ import annotations

import re

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector
from homeassistant.util import dt as dt_util

from .const import DOMAIN, NAME
from .mixes import DAYS, DEFAULT_KINDS, KINDS, OLD_KINDS

OPT_SPEAKERS = "speakers"
OPT_TMDB = "tmdb_key"
OPT_DISCOGS = "discogs_token"
OPT_NOTIFY = "notify"
OPT_NOTIFY_PODCASTS = "notify_podcasts"
OPT_NOTIFY_RELEASES = "notify_releases"
OPT_MIXES = "mixes"
OPT_MIX_KINDS = "mix_kinds"
OPT_MIX_DAY = "mix_day"
OPT_MIX_AGENT = "mix_agent"
OPT_NOTIFY_MIXES = "notify_mixes"


class CrowMediaPlayerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Adding it takes one step - the card's editor and Configure do the rest."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if user_input is not None:
            return self.async_create_entry(title=NAME, data={})
        return self.async_show_form(step_id="user")

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return CrowMediaPlayerOptionsFlow()


class CrowMediaPlayerOptionsFlow(config_entries.OptionsFlow):
    """The household's choices: which speakers are recorded, keys for outside services, notifications."""

    @staticmethod
    def _mix_kinds(o) -> list[str]:
        """The mixes made now: those chosen, plus any added since Configure was last saved."""
        k = o.get(OPT_MIX_KINDS)
        if not isinstance(k, list):
            return list(DEFAULT_KINDS)
        seen = o.get("mix_kinds_seen") if isinstance(o.get("mix_kinds_seen"), list) else OLD_KINDS
        return [x for x in KINDS if x in k or (x in DEFAULT_KINDS and x not in seen)]

    async def async_step_init(self, user_input=None):
        """Configure opens on a menu: the household's choices, the backups, and Health & Assist."""
        return self.async_show_menu(step_id="init", menu_options=["settings", "backups", "house"])

    def _m(self):
        return self.hass.data.get(DOMAIN)

    def _house(self) -> dict:
        m = self._m()
        return m.house.setdefault("settings", {}) if m else {}

    def _keep_options(self):
        """Backups and Health & Assist live in the integration's own store, so the entry's options stay as they were."""
        return self.async_create_entry(data=dict(self.config_entry.options))

    async def async_step_backups(self, user_input=None):
        from . import backup  # noqa: PLC0415
        m = self._m()
        if not m:
            return self.async_abort(reason="not_loaded")
        files = await backup.async_list(m)
        if user_input is not None:
            s = self._house()
            s["backups"] = bool(user_input.get("backups", True))
            try:
                s["backups_keep"] = int(user_input.get("backups_keep") or 7)
            except (TypeError, ValueError):
                s["backups_keep"] = 7
            m.save_house()
            act = user_input.get("action") or "none"
            if act == "now":
                try:
                    await backup.async_backup(m, "manual")
                except OSError as err:
                    return self.async_abort(reason="backup_failed", description_placeholders={"error": str(err)})
                return self.async_abort(reason="backed_up")
            if act.startswith("restore:"):
                try:
                    await backup.async_restore(m, act.split(":", 1)[1])
                except ValueError as err:
                    return self.async_abort(reason="restore_failed", description_placeholders={"error": str(err)})
                return self.async_abort(reason="restored")
            return self._keep_options()
        s = self._house()
        made = {}
        for f in files:
            try:
                when = dt_util.as_local(dt_util.parse_datetime(f["made"])).strftime("%a %-d %b, %H:%M")
            except (TypeError, ValueError):
                when = f["file"]
            why = re.match(r"crow-media-[\d-]+?-\d{6}-(.+)\.json$", f["file"])
            why = {"manual": "made by hand", "before-restore": "from before a restore"}.get(why.group(1) if why else "", "")
            made["restore:" + f["file"]] = f"Restore the backup from {when}" + (f" ({why})" if why else "")
        actions = [selector.SelectOptionDict(value="none", label="Nothing, just save"),
                   selector.SelectOptionDict(value="now", label="Back up now")]
        actions += [selector.SelectOptionDict(value=k, label=v) for k, v in made.items()]
        last = s.get("backup_last")
        try:
            last = dt_util.as_local(dt_util.parse_datetime(last)).strftime("%a %-d %b, %H:%M") if last else "not yet"
        except (TypeError, ValueError):
            last = str(last)
        schema = vol.Schema({
            vol.Optional("backups", default=s.get("backups", True) is not False): selector.BooleanSelector(),
            vol.Optional("backups_keep", default=str(s.get("backups_keep") or 7)): selector.SelectSelector(selector.SelectSelectorConfig(
                options=["3", "7", "14", "30"], translation_key="backups_keep", mode=selector.SelectSelectorMode.DROPDOWN)),
            vol.Optional("action", default="none"): selector.SelectSelector(selector.SelectSelectorConfig(
                options=actions, mode=selector.SelectSelectorMode.DROPDOWN)),
        })
        return self.async_show_form(step_id="backups", data_schema=schema,
                                    description_placeholders={"last": last, "count": str(len(files)),
                                                              "folder": "/config/crow_media_player/backups"})

    async def async_step_house(self, user_input=None):
        from . import health  # noqa: PLC0415
        m = self._m()
        if not m:
            return self.async_abort(reason="not_loaded")
        if user_input is not None:
            self._house()["assist"] = bool(user_input.get("assist", True))
            m.save_house()
            if user_input.get("check_now"):
                await health.async_check(m)
                return await self.async_step_house()
            return self._keep_options()
        res = getattr(m, "health", None) or await health.async_check(m)
        dot = {"ok": "🟢", "warning": "🟠", "error": "🔴", "info": "⚪"}
        lines = "\n".join(f"- {dot.get(c['level'], '⚪')} **{c['name']}**: {c['detail']}" for c in res.get("checks", []))
        try:
            when = dt_util.as_local(dt_util.parse_datetime(res.get("checked"))).strftime("%a %-d %b, %H:%M")
        except (TypeError, ValueError):
            when = ""
        schema = vol.Schema({
            vol.Optional("assist", default=self._house().get("assist", True) is not False): selector.BooleanSelector(),
            vol.Optional("check_now", default=False): selector.BooleanSelector(),
        })
        return self.async_show_form(step_id="house", data_schema=schema,
                                    description_placeholders={"checks": lines or "- Not checked yet", "when": when})

    async def async_step_settings(self, user_input=None):
        if user_input is not None:
            data = {k: v for k, v in user_input.items() if v not in (None, "")}
            # every mix there is now has been offered: one added in a later version is switched on for them then
            data["mix_kinds_seen"] = list(KINDS)
            return self.async_create_entry(data=data)
        o = self.config_entry.options
        notify_services = sorted(f"notify.{s}" for s in self.hass.services.async_services().get("notify", {})
                                 if s not in ("send_message", "persistent_notification"))
        schema = vol.Schema({
            vol.Optional(OPT_SPEAKERS, description={"suggested_value": o.get(OPT_SPEAKERS, [])}):
                selector.EntitySelector(selector.EntitySelectorConfig(domain="media_player", multiple=True)),
            vol.Optional(OPT_TMDB, description={"suggested_value": o.get(OPT_TMDB, "")}):
                selector.TextSelector(selector.TextSelectorConfig(type=selector.TextSelectorType.PASSWORD)),
            vol.Optional(OPT_DISCOGS, description={"suggested_value": o.get(OPT_DISCOGS, "")}):
                selector.TextSelector(selector.TextSelectorConfig(type=selector.TextSelectorType.PASSWORD)),
            vol.Optional(OPT_NOTIFY, description={"suggested_value": o.get(OPT_NOTIFY, [])}):
                selector.SelectSelector(selector.SelectSelectorConfig(options=notify_services, multiple=True, custom_value=True)),
            vol.Optional(OPT_NOTIFY_PODCASTS, default=o.get(OPT_NOTIFY_PODCASTS, False)): selector.BooleanSelector(),
            vol.Optional(OPT_NOTIFY_RELEASES, default=o.get(OPT_NOTIFY_RELEASES, False)): selector.BooleanSelector(),
            vol.Optional(OPT_MIXES, default=o.get(OPT_MIXES, True)): selector.BooleanSelector(),
            vol.Optional(OPT_MIX_KINDS, default=self._mix_kinds(o)): selector.SelectSelector(selector.SelectSelectorConfig(
                options=list(KINDS), multiple=True, translation_key="mix_kinds")),
            vol.Optional(OPT_MIX_DAY, default=o.get(OPT_MIX_DAY, "mon")): selector.SelectSelector(selector.SelectSelectorConfig(
                options=DAYS, translation_key="mix_day", mode=selector.SelectSelectorMode.DROPDOWN)),
            vol.Optional(OPT_MIX_AGENT, description={"suggested_value": o.get(OPT_MIX_AGENT)}): selector.ConversationAgentSelector(),
            vol.Optional(OPT_NOTIFY_MIXES, default=o.get(OPT_NOTIFY_MIXES, False)): selector.BooleanSelector(),
        })
        return self.async_show_form(step_id="settings", data_schema=schema)
