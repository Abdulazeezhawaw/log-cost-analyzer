import csv
import sys

def parse_log(filepath):
    entries = []
    malformed_count = 0
    try:
        with open(filepath, "r") as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue
                try:
                    date, time, level, service, message = clean_line.split(" ", 4)
                    entries.append({
                        "date": date,
                        "time": time,
                        "level": level,
                        "service": service,
                        "message": message
                    })
                except ValueError:
                    malformed_count += 1
    except FileNotFoundError:
        print(f"Error: Log file '{filepath}' not found.")
        sys.exit(1)

    return entries, malformed_count

def parse_billing(filepath):
    records = []
    try:
        with open(filepath, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                records.append({
                    "team": row["team"],
                    "service": row["service"],
                    "month": row["month"],
                    "cost": float(row["cost"]),
                    "budget": float(row["budget"])
                })
    except FileNotFoundError:
        print(f"Error: Billing file '{filepath}' not found.")
        sys.exit(1)

    return records
