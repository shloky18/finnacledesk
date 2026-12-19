import sys
sys.path.insert(0, '.')
from tests.test_module4 import *

print('Running test_a_claim_that_passes_all_three_rules_is_approved...')
test_a_claim_that_passes_all_three_rules_is_approved()
print('PASS')

print('Running test_exactly_at_the_meal_limit_passes...')
test_exactly_at_the_meal_limit_passes()
print('PASS')

print('Running test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval...')
test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval()
print('PASS')

print('Running test_the_limit_depends_on_the_grade...')
test_the_limit_depends_on_the_grade()
print('PASS')

print('Running test_no_known_limit_for_the_grade_goes_to_the_manager...')
test_no_known_limit_for_the_grade_goes_to_the_manager()
print('PASS')

print('Running test_thirty_days_old_passes...')
test_thirty_days_old_passes()
print('PASS')

print('Running test_thirty_one_days_old_is_refused_by_fin_003...')
test_thirty_one_days_old_is_refused_by_fin_003()
print('PASS')

print('Running test_a_duplicate_is_refused_by_fin_008...')
test_a_duplicate_is_refused_by_fin_008()
print('PASS')

print('Running test_same_vendor_on_another_day_is_not_a_duplicate...')
test_same_vendor_on_another_day_is_not_a_duplicate()
print('PASS')

print('Running test_a_duplicate_wins_over_the_deadline...')
test_a_duplicate_wins_over_the_deadline()
print('PASS')

print('Running test_each_check_says_what_was_compared...')
test_each_check_says_what_was_compared()
print('PASS')

print('\n=== ALL 11 TESTS PASSED ===')
