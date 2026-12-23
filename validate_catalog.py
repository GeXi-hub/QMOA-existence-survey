"""Structural checks only: CSV/JSON agreement, identifiers, fields and source URLs."""
from pathlib import Path
from urllib.parse import urlparse
import csv
import json

root = Path(__file__).resolve().parent
fields = {"id", "origin", "parties", "strength", "classification", "source",
          "statement", "url", "qualification"}
with (root / "catalog.json").open(encoding="utf-8") as f:
    data = json.load(f)
with (root / "catalog.csv").open(encoding="utf-8", newline="") as f:
    csv_data = list(csv.DictReader(f))
assert data == csv_data, "CSV and JSON differ"
assert len({row["id"] for row in data}) == len(data), "Duplicate ID"
for row in data:
    assert set(row) == fields and all(isinstance(v, str) and v.strip() for v in row.values()), row.get("id")
    assert urlparse(row["url"]).scheme in {"http", "https"} and urlparse(row["url"]).netloc, row["id"]
print(f"PASS: {len(data)} matching catalogue records, unique IDs and source URL syntax.")
