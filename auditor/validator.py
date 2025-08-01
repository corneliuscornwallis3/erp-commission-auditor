import pandas as pd

def validate_commissions(broker_df, erp_df):
    merged = pd.merge(broker_df, erp_df, on='invoice_id', how='outer', suffixes=('_broker', '_erp'))
    merged['expected_payout'] = merged['invoice_total'] * merged['broker_rate']
    merged['discrepancy'] = (merged['expected_payout'] - merged['commission_paid']).round(2)
    return merged[merged['discrepancy'].abs() > 0.01]
