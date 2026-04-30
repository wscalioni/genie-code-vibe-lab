# Data dictionary

All five CSVs are synthetic. Generator: `../scripts/generate_data.py`. Seed: `42`.

## `shipments_raw.csv` — fact table, 50,000 rows

| Column | Type | Notes |
|---|---|---|
| `shipment_id` | string | `SHP00000001` … `SHP00050000`. Surrogate key. |
| `container_id` | string | FK → `containers.container_id`. **Some rows null** (intentional DQ issue). |
| `carrier_id` | string | FK → `carriers.carrier_id`. |
| `lane_id` | string | FK → `lanes.lane_id`. |
| `origin_port_id` | string | FK → `ports.port_id`. |
| `destination_port_id` | string | FK → `ports.port_id`. **Some rows equal origin** (intentional DQ issue). |
| `booking_date` | date | When the shipment was booked. |
| `vessel_etd` | date | Estimated time of departure. |
| `vessel_eta` | date | Estimated time of arrival. |
| `actual_departure` | date \| null | Null when `status` is `booked` or `cancelled`. |
| `actual_arrival` | date \| null | Null until status is `delivered` or `delayed`. |
| `transit_days_planned` | int | `vessel_eta - vessel_etd`. |
| `transit_days_actual` | int \| null | `actual_arrival - actual_departure`. **Some rows -1** (intentional DQ issue). |
| `container_size` | string | `20FT`, `40FT`, `40HC`, `45FT`. |
| `cargo_type` | string | `general`, `refrigerated`, `hazardous`, `oversized`, `dry_bulk`. |
| `cargo_weight_kg` | float \| null | Some rows missing. |
| `cargo_value_usd` | float | Lognormal distribution. |
| `status` | string | `delivered` (78%), `in_transit` (13%), `delayed` (5%), `booked` (3%), `cancelled` (1%). |
| `last_updated` | timestamp | When the row was last touched. |

About 1.5% of rows have at least one DQ issue, distributed across:
- null `container_id`
- negative `transit_days_actual`
- missing `cargo_weight_kg`
- `origin_port_id == destination_port_id`

## `containers.csv` — 2,000 rows

| Column | Type | Notes |
|---|---|---|
| `container_id` | string | Primary key. |
| `size_type` | string | `20FT`, `40FT`, `40HC`, `45FT`. |
| `owner_carrier_id` | string | FK → `carriers.carrier_id`. |
| `year_manufactured` | int | 2008–2024. |

## `carriers.csv` — 12 rows

Public shipping lines (Maersk, MSC, CMA CGM, Hapag-Lloyd, COSCO, Evergreen, ONE, Yang Ming, HMM, ZIM, OOCL, Wan Hai). Fleet sizes are illustrative.

## `ports.csv` — 30 rows

UN/LOCODE-coded ports across Oceania, Asia, Middle East, Europe, Americas. Used to build trade lanes.

## `lanes.csv` — 21 rows

Directed origin region → destination region pairs with typical transit days. `LAN1xx` ids are "Express" variants with shorter transit.
