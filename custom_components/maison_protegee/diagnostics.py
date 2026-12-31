"""Privacy-preserving, cache-only diagnostics for hub battery telemetry."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict:
    """Return only the hub battery field status and cached coordinator health.

    No network requests, alarm commands, raw payloads or account identifiers.
    """
    runtime = hass.data.get(DOMAIN, {}).get(entry.entry_id)
    if not runtime:
        return {"hub_battery_telemetry": "runtime_missing"}
    api = runtime["api"]
    coordinator = runtime["equipment_coordinator"]
    result = {"equipment_update_success": coordinator.last_update_success}
    if not coordinator.last_update_success:
        return {**result, "hub_battery_telemetry": "coordinator_update_failed"}
    if not coordinator.data:
        return {**result, "hub_battery_telemetry": "snapshot_missing"}
    hub_id = api.hub_identifier
    if not hub_id:
        return {**result, "hub_battery_telemetry": "hub_identifier_missing"}
    for device in coordinator.data.devices:
        if device.device_id == hub_id:
            return {
                **result,
                "hub_battery_telemetry": device.battery_telemetry,
                "hub_battery_percent": device.battery,
            }
    return {**result, "hub_battery_telemetry": "hub_not_in_snapshot"}
