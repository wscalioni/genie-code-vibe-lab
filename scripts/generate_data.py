"""Generate the synthetic logistics dataset for the vibe coding lab.

Produces five CSVs in ../data/:
  carriers.csv       — 12 rows  (dimension)
  ports.csv          — 30 rows  (dimension)
  lanes.csv          — 30 rows  (dimension)
  containers.csv     — 2,000 rows (dimension)
  shipments_raw.csv  — 50,000 rows (fact, with intentional DQ issues)

Stdlib only. Run with: python scripts/generate_data.py
"""

import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

random.seed(42)

OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)

# --- Dimensions ----------------------------------------------------------

CARRIERS = [
    ("CAR001", "Maersk Line", "Denmark", 4_300_000),
    ("CAR002", "MSC", "Switzerland", 6_100_000),
    ("CAR003", "CMA CGM", "France", 3_800_000),
    ("CAR004", "Hapag-Lloyd", "Germany", 2_100_000),
    ("CAR005", "COSCO Shipping", "China", 3_100_000),
    ("CAR006", "Evergreen Marine", "Taiwan", 1_700_000),
    ("CAR007", "ONE", "Singapore", 1_900_000),
    ("CAR008", "Yang Ming", "Taiwan", 720_000),
    ("CAR009", "HMM", "South Korea", 820_000),
    ("CAR010", "ZIM", "Israel", 600_000),
    ("CAR011", "OOCL", "Hong Kong", 800_000),
    ("CAR012", "Wan Hai Lines", "Taiwan", 470_000),
]

PORTS = [
    # (port_id, locode, name, country, region, max_vessel_teu)
    ("PRT001", "NZAKL", "Auckland", "New Zealand", "Oceania", 8_500),
    ("PRT002", "NZTRG", "Tauranga", "New Zealand", "Oceania", 11_000),
    ("PRT003", "NZLYT", "Lyttelton", "New Zealand", "Oceania", 6_500),
    ("PRT004", "NZNPL", "New Plymouth", "New Zealand", "Oceania", 4_500),
    ("PRT005", "AUSYD", "Sydney", "Australia", "Oceania", 14_000),
    ("PRT006", "AUMEL", "Melbourne", "Australia", "Oceania", 14_000),
    ("PRT007", "AUBNE", "Brisbane", "Australia", "Oceania", 14_000),
    ("PRT008", "SGSIN", "Singapore", "Singapore", "Asia", 24_000),
    ("PRT009", "CNSHA", "Shanghai", "China", "Asia", 24_000),
    ("PRT010", "HKHKG", "Hong Kong", "Hong Kong", "Asia", 24_000),
    ("PRT011", "JPYOK", "Yokohama", "Japan", "Asia", 14_000),
    ("PRT012", "JPTYO", "Tokyo", "Japan", "Asia", 14_000),
    ("PRT013", "KRPUS", "Busan", "South Korea", "Asia", 24_000),
    ("PRT014", "MYPKG", "Port Klang", "Malaysia", "Asia", 18_000),
    ("PRT015", "AEJEA", "Jebel Ali", "United Arab Emirates", "Middle East", 18_000),
    ("PRT016", "SAJUB", "Jubail", "Saudi Arabia", "Middle East", 14_000),
    ("PRT017", "NLRTM", "Rotterdam", "Netherlands", "Europe", 24_000),
    ("PRT018", "DEHAM", "Hamburg", "Germany", "Europe", 19_000),
    ("PRT019", "BEANR", "Antwerp", "Belgium", "Europe", 24_000),
    ("PRT020", "GBFXT", "Felixstowe", "United Kingdom", "Europe", 18_000),
    ("PRT021", "ESVLC", "Valencia", "Spain", "Europe", 18_000),
    ("PRT022", "ITGOA", "Genoa", "Italy", "Europe", 14_000),
    ("PRT023", "USLAX", "Los Angeles", "United States", "Americas", 19_000),
    ("PRT024", "USLGB", "Long Beach", "United States", "Americas", 19_000),
    ("PRT025", "USNYC", "New York", "United States", "Americas", 18_000),
    ("PRT026", "USSAV", "Savannah", "United States", "Americas", 16_000),
    ("PRT027", "USOAK", "Oakland", "United States", "Americas", 14_000),
    ("PRT028", "MXLZC", "Lazaro Cardenas", "Mexico", "Americas", 14_000),
    ("PRT029", "BRSSZ", "Santos", "Brazil", "Americas", 14_000),
    ("PRT030", "CLSAI", "San Antonio", "Chile", "Americas", 14_000),
]

# Trade lanes — directed origin_region -> destination_region with typical transit
LANE_DEFS = [
    ("Oceania", "Asia", 11),
    ("Asia", "Oceania", 12),
    ("Oceania", "Europe", 32),
    ("Europe", "Oceania", 33),
    ("Oceania", "Americas", 22),
    ("Americas", "Oceania", 23),
    ("Asia", "Europe", 28),
    ("Europe", "Asia", 29),
    ("Asia", "Americas", 18),
    ("Americas", "Asia", 19),
    ("Asia", "Middle East", 14),
    ("Middle East", "Asia", 15),
    ("Europe", "Americas", 12),
    ("Americas", "Europe", 13),
    ("Oceania", "Middle East", 25),
]

LANES = []
for i, (origin, dest, days) in enumerate(LANE_DEFS, start=1):
    LANES.append((f"LAN{i:03d}", f"{origin} - {dest}", origin, dest, days))
    # Add a "premium" express version on busy lanes
    if origin in ("Oceania", "Asia") and i <= 10:
        LANES.append(
            (f"LAN{i+100:03d}", f"{origin} - {dest} Express", origin, dest, max(days - 3, 5))
        )

CONTAINER_SIZES = [
    ("20FT", 0.50),
    ("40FT", 0.30),
    ("40HC", 0.15),
    ("45FT", 0.05),
]

CARGO_TYPES = [
    ("general", 0.55),
    ("refrigerated", 0.25),
    ("hazardous", 0.05),
    ("oversized", 0.05),
    ("dry_bulk", 0.10),
]

STATUSES = [
    ("delivered", 0.78),
    ("in_transit", 0.13),
    ("delayed", 0.05),
    ("booked", 0.03),
    ("cancelled", 0.01),
]


def weighted_choice(items):
    values, weights = zip(*items)
    return random.choices(values, weights=weights, k=1)[0]


# --- Containers ----------------------------------------------------------

def write_carriers():
    path = OUT / "carriers.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["carrier_id", "carrier_name", "country_hq", "fleet_size_teu"])
        for row in CARRIERS:
            w.writerow(row)
    return path


def write_ports():
    path = OUT / "ports.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["port_id", "port_code", "port_name", "country", "region", "max_vessel_teu"])
        for row in PORTS:
            w.writerow(row)
    return path


def write_lanes():
    path = OUT / "lanes.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lane_id", "lane_name", "origin_region", "destination_region", "typical_transit_days"])
        for row in LANES:
            w.writerow(row)
    return path


def write_containers(n=2000):
    path = OUT / "containers.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["container_id", "size_type", "owner_carrier_id", "year_manufactured"])
        for i in range(1, n + 1):
            cid = f"CNT{i:06d}"
            size = weighted_choice(CONTAINER_SIZES)
            owner = random.choice(CARRIERS)[0]
            year = random.randint(2008, 2024)
            w.writerow([cid, size, owner, year])
    return path


# --- Shipments (fact, with intentional DQ issues) -----------------------

def write_shipments(n=50_000):
    path = OUT / "shipments_raw.csv"
    port_lookup = {p[0]: p for p in PORTS}
    ports_by_region = {}
    for p in PORTS:
        ports_by_region.setdefault(p[4], []).append(p[0])
    container_ids = [f"CNT{i:06d}" for i in range(1, 2001)]
    carrier_ids = [c[0] for c in CARRIERS]

    start = date(2024, 1, 1)
    end = date(2026, 4, 30)
    span_days = (end - start).days

    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "shipment_id", "container_id", "carrier_id", "lane_id",
            "origin_port_id", "destination_port_id",
            "booking_date", "vessel_etd", "vessel_eta",
            "actual_departure", "actual_arrival",
            "transit_days_planned", "transit_days_actual",
            "container_size", "cargo_type", "cargo_weight_kg", "cargo_value_usd",
            "status", "last_updated",
        ])
        for i in range(1, n + 1):
            sid = f"SHP{i:08d}"
            lane = random.choice(LANES)
            origin_region, dest_region = lane[2], lane[3]
            origin_port = random.choice(ports_by_region[origin_region])
            dest_port = random.choice(ports_by_region[dest_region])
            carrier = random.choice(carrier_ids)
            container = random.choice(container_ids)

            booking = start + timedelta(days=random.randint(0, span_days - 60))
            etd = booking + timedelta(days=random.randint(3, 21))
            planned_transit = lane[4] + random.randint(-2, 2)
            eta = etd + timedelta(days=planned_transit)
            status = weighted_choice(STATUSES)

            actual_departure = ""
            actual_arrival = ""
            actual_transit = ""

            if status in ("in_transit", "delivered", "delayed"):
                # vessels usually leave within +/- 2 days of ETD
                actual_departure_d = etd + timedelta(days=random.randint(-2, 4))
                actual_departure = actual_departure_d.isoformat()

            if status in ("delivered", "delayed"):
                drift = random.randint(-2, 4) if status == "delivered" else random.randint(3, 14)
                actual_arrival_d = eta + timedelta(days=drift)
                actual_arrival = actual_arrival_d.isoformat()
                actual_transit = (actual_arrival_d - actual_departure_d).days

            size = weighted_choice(CONTAINER_SIZES)
            cargo = weighted_choice(CARGO_TYPES)
            base_weight = {"20FT": 18_000, "40FT": 26_000, "40HC": 28_000, "45FT": 30_000}[size]
            weight = round(base_weight * random.uniform(0.4, 1.0), 1)
            value_usd = round(random.lognormvariate(mu=10.5, sigma=1.0), 2)
            last_updated = datetime.combine(
                booking + timedelta(days=random.randint(0, 60)),
                datetime.min.time(),
            ).replace(hour=random.randint(0, 23), minute=random.randint(0, 59))

            row = [
                sid, container, carrier, lane[0],
                origin_port, dest_port,
                booking.isoformat(), etd.isoformat(), eta.isoformat(),
                actual_departure, actual_arrival,
                planned_transit, actual_transit,
                size, cargo, weight, value_usd,
                status, last_updated.isoformat(),
            ]

            # --- Intentional DQ issues so attendees can write expectations -----
            # Tunable: ~1.5% rows have at least one issue.
            roll = random.random()
            if roll < 0.005:
                row[1] = ""  # null container_id
            elif roll < 0.009:
                row[12] = -1  # negative actual_transit
            elif roll < 0.012:
                row[15] = ""  # missing weight
            elif roll < 0.015:
                row[4] = row[5]  # origin == destination

            w.writerow(row)
    return path


def main():
    paths = [
        write_carriers(),
        write_ports(),
        write_lanes(),
        write_containers(),
        write_shipments(),
    ]
    for p in paths:
        size_kb = p.stat().st_size / 1024
        with p.open() as f:
            rows = sum(1 for _ in f) - 1
        print(f"  wrote {p.name:24s}  {rows:>7,} rows  {size_kb:>8.1f} KB")


if __name__ == "__main__":
    main()
