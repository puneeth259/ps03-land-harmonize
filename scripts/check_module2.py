import csv, json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
checks = [
    ("ward boundary", "data/raw/cadastral/ward_boundary.geojson", "features"),
    ("cadastral parcels", "data/raw/cadastral/parcel_boundaries.geojson", "features"),
    ("OSM-style buildings", "data/raw/osm_buildings/buildings.geojson", "features"),
    ("Google-style buildings", "data/raw/google_open_buildings/buildings.geojson", "features"),
]
for label, rel, key in checks:
    obj = json.loads((root / rel).read_text(encoding="utf-8"))
    print(f"{label}: {len(obj[key])}")

for label, rel in [
    ("parcel attributes", "data/raw/cadastral/parcel_attributes.csv"),
    ("land register", "data/raw/land_register/sample_land_register.csv"),
]:
    with open(root / rel, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"{label}: {len(rows)} rows")

print("Raster files:")
for p in sorted((root / "data/raw/sentinel2").glob("*")):
    print(" -", p.name, f"({p.stat().st_size:,} bytes)")
print("\nCheck completed. These are synthetic test datasets, not real-world source data.")
