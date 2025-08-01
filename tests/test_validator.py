from auditor.validator import validate_commissions
import pandas as pd

def test_validate_commissions():
    broker = pd.DataFrame({'invoice_id': [1], 'invoice_total': [1000], 'broker_rate': [0.05]})
    erp = pd.DataFrame({'invoice_id': [1], 'commission_paid': [40]})
    result = validate_commissions(broker, erp)
    assert not result.empty
