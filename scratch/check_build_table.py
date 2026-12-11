with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'def build_ui_spec_table\(.*?\n(?=def )', text, re.DOTALL)
if m:
    print(m.group(0)[:1500])
else:
    print("build_ui_spec_table not found")
