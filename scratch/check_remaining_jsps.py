# -*- coding: utf-8 -*-
from pathlib import Path
import re

for name in ['product_list_v2.jsp', 'compare_v2.jsp', 'dashboard_v2.jsp']:
    folder = 'views/client' if name != 'dashboard_v2.jsp' else 'views/admin'
    p = Path('src/main/webapp') / folder / name
    txt = p.read_text(encoding='utf-8', errors='ignore')
    print(f"=== {name} ===")
    forms = re.findall(r'<form\b[^>]*>', txt, re.I)
    print("Forms:", forms[:2])
    inputs = re.findall(r'<input\b[^>]*>', txt, re.I)
    print("Inputs:", inputs[:5])
    ths = re.findall(r'<th\b[^>]*>(.*?)</th>', txt, re.I | re.S)
    clean_ths = [' '.join(re.sub(r'<[^>]+>', '', t).split()) for t in ths]
    print("THs:", clean_ths[:8])
