# -*- coding: utf-8 -*-
import re

with open(r"scratch\_dump_html_45.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

print("Lines with 0}\">:")
for idx, line in enumerate(lines):
    if '0}">' in line:
        print(f"Line {idx+1}: {line.strip()[:150]}")

print("\nLines with Yonex Pro Series in sidebar:")
in_sidebar = False
for idx, line in enumerate(lines):
    if 'admin-sidebar' in line:
        in_sidebar = True
    if 'admin-main-wrap' in line:
        in_sidebar = False
    if in_sidebar and 'Yonex Pro Series' in line:
        print(f"Sidebar Line {idx+1}: {line.strip()[:150]}")
