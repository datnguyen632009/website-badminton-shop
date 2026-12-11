with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'def add_ch3_subblock\(.*?\n(?=def |\n\s+add_ch3_subblock|\n\s+p_ch4)', text, re.DOTALL)
if m:
    print(m.group(0)[:1500])
