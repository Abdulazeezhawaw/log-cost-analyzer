import csv
import json
from tabulate import tabulate

def summarize_logs(entries):
    counts = {}
    for entry in entries:
        service = entry["service"]
        level = entry["level"]
        if service not in counts:
            counts[service] = {"ERROR": 0, "WARNING": 0}
        if level in ("ERROR", "WARNING"):
            counts[service][level] += 1
    return [[s, st["ERROR"], st["WARNING"]] for s, st in counts.items()]

def summarize_billing(records):
    teams = {}
    for row in records:
        t = row["team"]
        if t not in teams:
            teams[t] = {"cost": 0.0, "budget": 0.0}
        teams[t]["cost"] += row["cost"]
        teams[t]["budget"] += row["budget"]
    rows = []
    for t, tot in teams.items():
        over = "Yes" if tot["cost"] > tot["budget"] else "No"
        rows.append([t, f"{tot['cost']:.2f}", f"{tot['budget']:.2f}", over])
    return rows

def find_busiest_minute(entries):
    minute_counts = {}
    for entry in entries:
        m = f"{entry['date']} {entry['time'][:5]}"
        minute_counts[m] = minute_counts.get(m, 0) + 1
    if not minute_counts:
        return None, 0
    busiest = max(minute_counts, key=minute_counts.get)
    return busiest, minute_counts[busiest]

def print_and_save_reports(log_rows, billing_rows, malformed_count, busiest_info):
    print("\n--- Service Log Summary ---")
    print(tabulate(log_rows, headers=["Service", "ERROR", "WARNING"], tablefmt="grid"))
    print("\n--- Team Billing Summary ---")
    print(tabulate(billing_rows, headers=["Team", "Total cost", "Total budget", "Over budget?"], tablefmt="grid"))
    print(f"\nMalformed log lines skipped: {malformed_count}.")
    if busiest_info[0]:
        print(f"Busiest minute: {busiest_info[0]} ({busiest_info[1]} events)")

    report_data = {
        "service_summary": [{"service": r[0], "ERROR": r[1], "WARNING": r[2]} for r in log_rows],
        "billing_summary": [
            {"team": r[0], "total_cost": float(r[1]), "total_budget": float(r[2]), "over_budget": r[3]}
            for r in billing_rows
        ],
        "malformed_log_lines_skipped": malformed_count,
        "busiest_minute": {"minute": busiest_info[0], "events": busiest_info[1]}
    }
    with open("report.json", "w") as f:
        json.dump(report_data, f, indent=2)
    with open("report.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Team", "Total cost", "Total budget", "Over budget?"])
        w.writerows(billing_rows)
