"""Simple test runner for Module 2"""
import sys
sys.path.insert(0, '.')

from tests.test_module2 import (
    test_the_handbook_splits_into_its_12_rules,
    test_each_rule_has_its_id_title_and_text,
    test_the_closest_rule_comes_first,
    test_passages_are_best_first_with_all_their_fields,
    test_only_rule_ids_the_search_found_are_kept,
    test_a_made_up_rule_is_never_shown_as_a_source
)

tests = [
    ("test_the_handbook_splits_into_its_12_rules", test_the_handbook_splits_into_its_12_rules),
    ("test_each_rule_has_its_id_title_and_text", test_each_rule_has_its_id_title_and_text),
    ("test_the_closest_rule_comes_first", test_the_closest_rule_comes_first),
    ("test_passages_are_best_first_with_all_their_fields", test_passages_are_best_first_with_all_their_fields),
    ("test_only_rule_ids_the_search_found_are_kept", test_only_rule_ids_the_search_found_are_kept),
    ("test_a_made_up_rule_is_never_shown_as_a_source", test_a_made_up_rule_is_never_shown_as_a_source),
]

passed = 0
failed = 0

for name, test_func in tests:
    try:
        test_func()
        print(f"PASS: {name}")
        passed += 1
    except Exception as e:
        print(f"FAIL: {name}")
        print(f"  Error: {e}")
        failed += 1

print(f"\n{'='*60}")
print(f"Results: {passed} passed, {failed} failed")
print(f"{'='*60}")

sys.exit(0 if failed == 0 else 1)
