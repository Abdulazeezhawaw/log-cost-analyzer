# Log & Cost Analyzer

Analyzes application logs (app.log) and team cloud billing data (billing.csv) to summarize service errors/warnings, identify over-budget teams, and export reports to report.json and report.csv.

## Setup & How to Run
1. Create and activate a virtual environment:
   python3 -m venv .venv && source .venv/bin/activate
2. Install dependencies:
   pip install -r requirements.txt
3. Run the analyzer:
   python main.py app.log billing.csv
