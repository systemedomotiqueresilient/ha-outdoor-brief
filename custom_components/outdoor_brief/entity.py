"""Éléments communs aux entités d'Outdoor Brief : un appareil de service par port."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo

from .const import DOMAIN, VERSION


def device_info(entry: ConfigEntry) -> DeviceInfo:
    return DeviceInfo(
        identifiers={(DOMAIN, entry.entry_id)},
        name=f"Outdoor Brief {entry.title}",
        manufacturer="SDR",
        model="Outdoor Brief",
        entry_type=DeviceEntryType.SERVICE,
        sw_version=VERSION,
    )
