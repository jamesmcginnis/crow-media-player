"""Event entities for automations.

One for each speaker (event.crow_media_<speaker>): started, paused, stopped, song played (once it has played long
enough to count, as for Listening Recap), sleep timer ended and alarm. And one for the household
(event.crow_media_household): a favourite added and a backup made.
"""
from __future__ import annotations

from homeassistant.components.event import EventEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EVENT_STATE_CHANGED
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .entity import HouseEntity, SpeakerEntity, setup_speakers
from .manager import CrowMedia

SPEAKER_EVENTS = ["started", "paused", "stopped", "song_played", "sleep_timer_ended", "alarm"]
HOUSE_EVENTS = ["favourite_added", "backup_made"]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, add: AddEntitiesCallback) -> None:
    m: CrowMedia = hass.data[DOMAIN]
    add([HouseEvent(m)])
    setup_speakers(hass, entry, add, lambda m, eid: [SpeakerEvent(m, eid)])


class SpeakerEvent(SpeakerEntity, EventEntity):
    _attr_icon = "mdi:speaker-message"
    _attr_event_types = SPEAKER_EVENTS

    def __init__(self, m: CrowMedia, eid: str) -> None:
        super().__init__(m, eid, "speaker_event")
        self._attr_suggested_object_id = "crow_media_" + eid.split(".", 1)[1]

    def _fire(self, kind: str, data: dict) -> None:
        self._trigger_event(kind, {"speaker": self.eid, **data})
        self.async_write_ha_state()

    async def async_added_to_hass(self) -> None:
        # (not the speaker's own updates: this entity changes only when something happens)
        @callback
        def state(event: Event) -> None:
            if event.data.get("entity_id") != self.eid:
                return
            old, new = event.data.get("old_state"), event.data.get("new_state")
            if not new or not old or old.state == new.state:
                return
            a = new.attributes
            what = {"title": a.get("media_title"), "artist": a.get("media_artist"), "album": a.get("media_album_name")}
            if new.state == "playing":
                self._fire("started", what)
            elif new.state == "paused" and old.state == "playing":
                self._fire("paused", what)
            elif new.state in ("idle", "off", "standby") and old.state in ("playing", "paused"):
                self._fire("stopped", {})

        @callback
        def played(event: Event) -> None:
            if event.data.get("entity_id") == self.eid:
                self._fire("song_played", {k: v for k, v in event.data.items() if k != "entity_id"})

        @callback
        def slept(event: Event) -> None:
            if event.data.get("entity_id") == self.eid:
                self._fire("sleep_timer_ended", {})

        @callback
        def alarm(event: Event) -> None:
            if event.data.get("entity_id") == self.eid:
                self._fire("alarm", {"alarm_id": event.data.get("alarm_id"), "title": event.data.get("title")})

        bus = self.hass.bus
        self.async_on_remove(bus.async_listen(EVENT_STATE_CHANGED, state))
        self.async_on_remove(bus.async_listen(f"{DOMAIN}_track_played", played))
        self.async_on_remove(bus.async_listen(f"{DOMAIN}_sleep_timer_ended", slept))
        self.async_on_remove(bus.async_listen(f"{DOMAIN}_alarm", alarm))


class HouseEvent(HouseEntity, EventEntity):
    _attr_icon = "mdi:home-sound-out"
    _attr_event_types = HOUSE_EVENTS

    def __init__(self, m: CrowMedia) -> None:
        super().__init__(m, "household_event")
        self._attr_suggested_object_id = "crow_media_household"

    async def async_added_to_hass(self) -> None:
        @callback
        def fav(event: Event) -> None:
            self._trigger_event("favourite_added", dict(event.data))
            self.async_write_ha_state()

        @callback
        def backup(event: Event) -> None:
            self._trigger_event("backup_made", dict(event.data))
            self.async_write_ha_state()

        self.async_on_remove(self.hass.bus.async_listen(f"{DOMAIN}_favourite_added", fav))
        self.async_on_remove(self.hass.bus.async_listen(f"{DOMAIN}_backup_made", backup))
