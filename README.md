# ERP Commission Auditor

Automated tool to reconcile broker commission payouts post-ERP migration using Python.

## Features
- Load ERP and broker data
- Apply custom business logic to detect commission mismatches
- Export discrepancies to CSV
- (Optional) Visualize in Power BI

## Usage
```bash
python main.py
```

## Input Data
Place CSV files in the `data/` directory:
- `broker_report.csv`
- `erp_commissions.csv`

## Output
Check `outputs/discrepancies.csv` for flagged records.
