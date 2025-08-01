from auditor.loader import load_csv
from auditor.validator import validate_commissions
from auditor.reporter import export_discrepancies

def main():
    broker_df = load_csv('data/broker_report.csv')
    erp_df = load_csv('data/erp_commissions.csv')

    discrepancies = validate_commissions(broker_df, erp_df)
    export_discrepancies(discrepancies, 'outputs/discrepancies.csv')
    print("Discrepancy report generated: outputs/discrepancies.csv")

if __name__ == '__main__':
    main()
