#!/usr/bin/env python
import build_index
from pathlib import Path

# Test split_into_rules
handbook_path = Path("handbook/finance-policy.md")
text = handbook_path.read_text(encoding="utf-8")
cleaned = build_index.clean_markdown(text)
rules = build_index.split_into_rules(cleaned)

print(f"Found {len(rules)} rules")
print(f"First rule: {rules[0]['rule_id']} - {rules[0]['title']}")
print(f"FIN-001 text contains 2,500: {'2,500' in rules[0]['text']}")
print(f"FIN-001 text contains FIN-003: {'FIN-003' in rules[0]['text']}")
