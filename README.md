# Outdoor Brief

🇬🇧 **English** · 🇫🇷 [Français](README.fr.md)

<!-- ha-marketplace:exclude-start -->
[![Validate](https://github.com/systemedomotiqueresilient/ha-outdoor-brief/actions/workflows/validate.yml/badge.svg)](https://github.com/systemedomotiqueresilient/ha-outdoor-brief/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/systemedomotiqueresilient/ha-outdoor-brief)](https://github.com/systemedomotiqueresilient/ha-outdoor-brief/releases)
<!-- ha-marketplace:exclude-end -->

**The daily brief for what happens outdoors, in Home Assistant.**

Outdoor Brief gathers today's tides, coefficients, tidal range, the current tide twelfth and the next spring tide in one summary, shown by a Lovelace card and a live dashboard, and sent each morning to your phone with an image of the summary. It reads the tides from the Marées France integration and computes everything else locally; it never fetches tides from the Internet.

- Coastal profile today; garden profile and sun and moon ephemeris planned.
- Shore fishing windows and an estimated storm surge, as time markers and facts, not advice.
- Sea conditions from Open-Meteo only if you enable them: otherwise no Internet request at all.

**Status:** In the Home Assistant Marketplace catalog.

📖 **Integration page** (in French): <https://www.systemedomotiqueresilient.fr/integrations/outdoor-brief/>

<!-- ha-marketplace:exclude-start -->
## Installation

Requires Home Assistant **2026.3** or later, and the [Marées France](https://github.com/KipK/marees_france) integration with at least one port.

### Marketplace (Home Assistant 2026.11+)

*Settings → Marketplace* → search for **Outdoor Brief** → Install.

### HACS (Home Assistant before 2026.11)

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=systemedomotiqueresilient&repository=ha-outdoor-brief&category=integration)

### Manual

Copy `custom_components/outdoor_brief/` into `/config/custom_components/` and restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

## Configuration

*Settings → Devices & services → Add integration → Outdoor Brief*. Add one entry per port. Five screens, all available again later in the options:

- **Profile**: coastal (the only profile for now).
- **Port**: chosen among the Marées France ports.
- **Settings**:
  - spring tide threshold (default: 100; December 2026, for instance, peaks at 99);
  - admin phone (pre-filled from another SDR integration);
  - shore fishing threshold (default: coefficient 70) and daylight-only windows (default: on);
  - pressure sensor or weather entity for the storm surge (optional).
- **Notifications**: frequency (daily, remarkable days only, never), time (default: 07:00), smartwatch, grouping of several ports, short or detailed text, additional recipients, dashboard opened on tap.
- **Sea conditions** (Open-Meteo): disabled by default; a point just off the coast.

## Usage

### Lovelace card

The `outdoor-brief-card` card ships with the integration and loads by itself. Add it from *Add card* (search "Outdoor Brief"), or in YAML:

```yaml
type: custom:outdoor-brief-card
entity: sensor.outdoor_brief_my_port_daily_summary  # your "Daily summary" sensor
compact: false
```

It shows the tide trend and twelfth, a morning and afternoon table of high and low tides with coefficients, the next spring tide and the month's highest coefficient. `compact: true` keeps only the table and the next spring tide.

### Dedicated dashboard

The **Outdoor Brief** panel (`/outdoor-brief`, sidebar) shows the notification report live: same ports, same order, same content. Tapping the notification opens it, unless you set another path. The `custom:outdoor-brief-report-card` card shows the same report in your own dashboards. After an update, a banner offers a **Reload the page** button; the page never reloads by itself.

### Notifications

- **Daily brief**: every day, only on remarkable days (today's coefficient reaches the spring tide threshold, or a spring tide within 2 days), or never. Sent to the admin phone, with the summary image when the target is a `notify.mobile_app_*` service.
- **Spring tide alert**, 2 days before, with the high tide times of that day.
- **Smartwatch** (optional, independent of the phone): full notification (same text, no image, sent even without a phone) or a short notice sent only when the phone notification went through. With an Apple Watch, iPhone notifications already appear on the watch: leave this off. With Wear OS, choose the watch's own notify service.
- **Several ports**: one notification per port, or a single grouped notification (one line per port, stacked tables in the image), sent with the settings of the oldest grouped port.
- **Short or detailed text**: short by default when the image is attached; a recipient without the image always gets the detailed text.
- **Additional recipients**: other phones or channels (Telegram, Signal, ntfy, Gotify, e-mail…). Companion phones get the image; other channels get the title and the detailed text.
- **Open on tap**: a dashboard path; empty, the Outdoor Brief dashboard.

### Action

`outdoor_brief.send_summary` sends the brief right away, for one entry (`config_entry_id`) or for all of them, and returns the text sent. It raises an error if the chosen entry is not loaded.

### Events

`outdoor_brief_daily_summary` (the summary content plus `entry_id`) and `outdoor_brief_spring_tide_upcoming` (`date`, `coefficient`, `days_before`) are fired even when notifications are off, for your own automations.

## Entities

One service device per port, with:

- **Daily summary** (state: today's date): `schema_version`, `port`, `tides` (type, time, height, coefficient), `coefficients`, `tidal_range`, `tide_twelfth`, `next_tide`, `next_spring_tide`, `month_max`, and the `fishing`, `marine` and `surge` blocks (`null` when the data is not chosen).
- **Tidal range** (metres, current half-tide).
- **Tide twelfth** (1 to 6): `trend`, `range_share`, `started_at`, `ends_at`, `duration_minutes`.
- **Next spring tide** (date): `coefficient`, `threshold`, `upcoming`.
- **Next shore fishing window** (start time): `end`, `low_tide`, `height`, `coefficient`, `daylight`, `threshold`, `upcoming`. A window runs from 2 h before to 1 h after a low tide whose coefficient reaches the threshold; a low tide takes the highest coefficient of its neighbouring high tides.
- **Estimated storm surge** (cm, + surge, − drop), only with a pressure source: `pressure_hpa`, `reference_hpa`, `source`. Inverse barometer: about 1 cm of water per hPa below 1013.25 hPa.
- **Wave height, period and direction, swell height, period and direction, sea temperature**, only if Open-Meteo is enabled.
- **Admin phone** (diagnostic): the notify target, `notify_service` (common SDR convention).
- **Summary image**: the PNG attached to notifications.

## Where the data comes from

- **Tides**: the Marées France integration (SHOM data), through its actions `marees_france.get_tides_data` and `marees_france.get_coefficients_data`.
- **Sea conditions and pressure**, optional: [Open-Meteo](https://open-meteo.com) (free, no account, CC BY 4.0 data).
- **Daylight**: computed locally from your Home Assistant location.

## Data updates

Marées France is read every hour; the tidal range and the twelfth are recomputed every 5 minutes; Open-Meteo is read every hour. The storm surge follows the chosen pressure sensor as soon as it changes.

## Known limitations

- Tides are SHOM's predicted tides, for the ports covered by Marées France. Outdoor Brief predicts nothing by itself.
- The storm surge is a pressure-only estimate: wind and swell can change the real water level a lot.
- Wave models do not cover inland areas: pick a point at sea.
- Notifications go through the Home Assistant Companion app, so through Apple's or Google's push servers.
- If Marées France is unavailable, the tide entities become unavailable; if Open-Meteo is unavailable, only the sea entities do.

## About the garden profile

Outdoor Brief only provides measurable astronomical and weather data. Lunar gardening calendars (ascending or descending moon, root, leaf, flower and fruit days) rely on conventions that differ from one almanac to another; they are not included, so as not to impose one of them.

## For developers

Outdoor Brief is meant to be built upon, for example by a lunar gardening calendar.

- **Stable contract**: the `unique_id` of each entity (`<entry_id>_<key>`) and the attributes listed above. The summary carries a `schema_version` field.
- **Versioning**: semantic versioning. An attribute is renamed or removed only in a major version, after at least one version where it is flagged as deprecated.

A lunar gardening calendar built on top of Outdoor Brief can be listed here: open an issue.

## Admin phone

Outdoor Brief sends its notifications to the administrator's phone, a setting shared by the SDR integrations: it is pre-filled from another SDR integration if one already has it, and can be changed in the options. A phone set as a notify entity (`notify.iphone_…`) is sent to through the device's `notify.mobile_app_…` service, the only one that carries the image.

## Removal

1. *Settings → Devices & services → Outdoor Brief → ⋮ → Delete*, for each entry (one per port).
2. Uninstall it: *Settings → Marketplace → Outdoor Brief → ⋮ → Uninstall* (or HACS before 2026.11).
3. Nothing is left behind: deleting an entry also deletes its notification memory in `.storage`, and Outdoor Brief never writes to your configuration files. Only the Outdoor Brief cards you added to your own dashboards have to be removed by hand.

## Development

```bash
pip install -r requirements_test.txt
pytest --cov
ruff check custom_components/ tests/
python tools/iqs_check.py custom_components/outdoor_brief
```

## Contributing

Issues are welcome. Pull requests only after the maintainer's explicit approval in an issue: see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE). Tide data: SHOM, via Marées France. The Roboto font in `fonts/` is under the SIL Open Font License 1.1 (`fonts/OFL.txt`).
