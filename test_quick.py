import sys
sys.path.insert(0, '.')
from claim_rules import decide_claim
from datetime import date

RULES = {'meal_limit': {'1': 1500.0, '2': 2000.0, '3': 2500.0}, 'max_age_days': 30}
TODAY = date(2026, 12, 9)

claim = {'employee_id': 'E012', 'grade': '3', 'vendor': 'Cafe Aroma', 'expense_date': '2026-12-07', 'amount': 1200}
result = decide_claim(claim, RULES, [], TODAY)
print('Test 1 - Basic approval:', result['decision'], '==', 'approved', ':', result['decision'] == 'approved')
print('Test 1 - Decided by:', result['decided_by'], '==', 'AUTO-001', ':', result['decided_by'] == 'AUTO-001')
print('Test 1 - Checks count:', len(result['checks']), '==', 3, ':', len(result['checks']) == 3)
print('All checks passed:', all(c['passed'] for c in result['checks']))
