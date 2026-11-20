
import pandas as pd
import json
import re

# Load source CSV
df = pd.read_csv("india_pincode_directory.csv")

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# Clean PIN codes (preserve leading zeros)
df["pincode"] = (
    df["pincode"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.zfill(6)
)

# Keep valid Indian PIN codes
df = df[df["pincode"].str.fullmatch(r"[1-9]\d{5}")]

# Clean text columns
for col in ["officename", "district", "statename", "officetype"]:
    df[col] = df[col].fillna("").astype(str).str.strip()

# Remove duplicate rows
df = df.drop_duplicates()

# Prioritize Head Office, then Sub Office, then Branch Office
priority = {
    "HO": 1,
    "SO": 2,
    "BO": 3
}

df["priority"] = (
    df["officetype"].str.upper().map(priority).fillna(4)
)

df = df.sort_values("priority")

# Create one record per unique PIN code
pincode_db = {}

for _, row in df.iterrows():

    pin = row["pincode"]

    if pin not in pincode_db:
        # Remove post office suffix
        city = re.sub(
            r"\s+(H\.O|S\.O|B\.O|HO|SO|BO)$",
            "",
            row["officename"],
            flags=re.IGNORECASE
        ).strip()

        pincode_db[pin] = {
            "pincode": pin,
            "city": city,
            "state": row["statename"].title(),
            "district": row["district"].title()
        }

# Export complete database
with open("pincode_db.json", "w", encoding="utf-8") as file:
    json.dump(
        pincode_db,
        file,
        indent=4,
        ensure_ascii=False
    )

# Export Python dictionary
with open("data.py", "w", encoding="utf-8") as file:
    file.write("pincode_db = ")
    file.write(
        json.dumps(
            pincode_db,
            indent=4,
            ensure_ascii=False
        )
    )

# Summary
print("=" * 40)
print("PIN CODE DATABASE GENERATED")
print("=" * 40)
print("Total unique PIN codes:", len(pincode_db))
print("Total states:", len(set(
    item["state"] for item in pincode_db.values()
)))
print("JSON file: pincode_db.json")
print("Python file: pincode_db.py")
print("=" * 40)
