"""Combine all bundled, privacy-reviewed incident records into a single CSV."""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent
files = sorted((root / "data" / "incidents").glob("crime_2025_*.csv.gz"))
if len(files) != 12:
    raise ValueError("Expected 12 monthly incident files.")
data = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
assert len(data) == 53893 and data["Record_ID"].is_unique
out = root / "Baltimore_2025_Group_A_Crime_Cleaned_Portfolio.csv"
data.sort_values("Record_ID").to_csv(out, index=False)
print(f"Saved {len(data):,} individual records to {out.name}")
