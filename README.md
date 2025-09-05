Submission: Support Emails Auto-Triage (Rule-based Baseline)
=============================================================
How to run:
1) Ensure Python 3 with pandas and matplotlib installed.
2) Place your dataset CSV at: ./Sample_Support_Emails_Dataset.csv
3) Run:  python main.py
4) Outputs will be created in the current directory:
   - Predictions.csv
   - category_distribution.png
   - Brief_Report.txt

Files in this submission:
- main.py : end-to-end pipeline (load -> preprocess -> categorize -> urgency -> outputs)
- README_Submission.txt : this file
- Brief_Report.txt : executive summary
- (Optional) Predictions.csv : example output generated from sample dataset

Notes:
- Categories: ACCOUNT_ACCESS, BILLING_PAYMENTS, TECHNICAL_API, GENERAL_QUERY
- Routing: Support-Account, Support-Billing, Support-Tech, Support-General
- Urgency levels: HIGH / MEDIUM / LOW via keyword scoring
- This baseline is intentionally simple and deterministic for transparency.
