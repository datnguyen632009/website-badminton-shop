# -*- coding: utf-8 -*-
from pathlib import Path
import re

txt = Path('src/main/webapp/views/admin/manage_category_v2.jsp').read_text(encoding='utf-8', errors='ignore')
print("=== MANAGE_CATEGORY_V2.JSP ===")
forms = re.findall(r'<form\b[^>]*>', txt, re.I)
print("Forms:", forms)
inputs = re.findall(r'<input\b[^>]*>', txt, re.I)
print("Inputs:", inputs[:8])
buttons = re.findall(r'<button\b[^>]*>(.*?)</button>', txt, re.I | re.S)
clean_btns = [' '.join(re.sub(r'<[^>]+>', '', b).split()) for b in buttons]
print("Buttons:", clean_btns[:8])
ths = re.findall(r'<th\b[^>]*>(.*?)</th>', txt, re.I | re.S)
clean_ths = [' '.join(re.sub(r'<[^>]+>', '', t).split()) for t in ths]
print("THs:", clean_ths)
