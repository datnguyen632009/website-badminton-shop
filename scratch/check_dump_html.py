# -*- coding: utf-8 -*-
import os, sys, re

REPO_ROOT = os.path.abspath(r"d:\website badminton")
sys.path.insert(0, os.path.join(REPO_ROOT, "scratch"))
from capture_clean_admin_screens import prepare_admin_html, ADMIN_TARGETS

for item in ADMIN_TARGETS:
    fid = item["id"]
    html = prepare_admin_html(item["jsp"], item["active_menu"])
    out_file = os.path.join(REPO_ROOT, "scratch", f"_dump_html_{fid}.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)
    
    # Check for anomalies: "Yonex Pro Series" occurrences, leaked "0}>", etc.
    y_count = html.count("Yonex Pro Series")
    zero_count = html.count('0}">')
    print(f"Hình {fid}: len={len(html)}, 'Yonex Pro Series'={y_count}, '0}}\">={zero_count}")
