#!/usr/bin/env python3
"""
Fetch all B Corps globally with company name, industry, and location.
Data sourced from B Lab's certified B Corporation directory.
"""

import json
import csv
import urllib.request

DATA_URL = "https://raw.githubusercontent.com/PRANAVBHATIA1999/B-Corps-API/master/json_data.txt"
OUTPUT_FILE = "bcorps_global.csv"


def fetch_bcorps_data(url: str) -> dict:
    print(f"Fetching B Corps data from {url} ...")
    with urllib.request.urlopen(url) as response:
        raw = response.read().decode("utf-8")
    # The file may be wrapped in markdown code fences — strip them if present
    if raw.strip().startswith("```"):
        lines = raw.strip().splitlines()
        raw = "\n".join(lines[1:-1] if lines[-1].strip() == "```" else lines[1:])
    return json.loads(raw)


def parse_location(location_str: str) -> tuple[str, str, str]:
    """Split 'City, State/Region, Country' into three parts."""
    parts = [p.strip() for p in location_str.split(",")]
    if len(parts) >= 3:
        city = parts[0]
        region = ", ".join(parts[1:-1])
        country = parts[-1]
    elif len(parts) == 2:
        city, country = parts
        region = ""
    elif len(parts) == 1:
        city = parts[0]
        region = ""
        country = ""
    else:
        city = region = country = ""
    return city, region, country


def write_csv(data: dict, output_file: str) -> int:
    fieldnames = ["Company Name", "Industry", "City", "State/Region", "Country"]
    count = 0
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for company_name, details in data.items():
            industry = details.get("work", "").strip()
            location_raw = details.get("location", "")
            city, region, country = parse_location(location_raw)
            writer.writerow({
                "Company Name": company_name.strip(),
                "Industry": industry,
                "City": city,
                "State/Region": region,
                "Country": country,
            })
            count += 1
    return count


def main():
    data = fetch_bcorps_data(DATA_URL)
    count = write_csv(data, OUTPUT_FILE)
    print(f"Done. {count} B Corps written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
