import sys
from parsers import parse_log, parse_billing
from report import summarize_logs, summarize_billing, find_busiest_minute, print_and_save_reports

if len(sys.argv) < 3:
    print("Usage: python main.py <app.log> <billing.csv>")
    sys.exit(1)

entries, malformed_count = parse_log(sys.argv[1])
billing_records = parse_billing(sys.argv[2])

log_rows = summarize_logs(entries)
billing_rows = summarize_billing(billing_records)
busiest_info = find_busiest_minute(entries)

print_and_save_reports(log_rows, billing_rows, malformed_count, busiest_info)
