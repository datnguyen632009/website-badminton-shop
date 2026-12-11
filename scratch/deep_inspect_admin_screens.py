# -*- coding: utf-8 -*-
"""
Deep inspection of the 4 Admin Screens HTML and Visuals
"""
import os
import re

REPO_ROOT = r"d:\website badminton"
JSP_FOLDER = os.path.join(REPO_ROOT, "src", "main", "webapp")

# Import jsp_to_design_html
import sys
sys.path.insert(0, os.path.join(REPO_ROOT, "scratch"))
from capture_full_ui_playwright import jsp_to_design_html

targets = [
    (43, "views/admin/dashboard_v1.jsp", "dashboard"),
    (44, "views/admin/manage_product_v1.jsp", "products"),
    (45, "views/admin/manage_order_v1.jsp", "orders"),
    (46, "views/admin/manage_user_v1.jsp", "users"),
]

for num, jsp_rel, menu in targets:
    p = os.path.join(JSP_FOLDER, jsp_rel)
    html = jsp_to_design_html(p, JSP_FOLDER)
    
    print(f"\n==================== SCREEN {num} ({jsp_rel}) ====================")
    
    # 1. Check sidebar payments link
    payments_match = re.search(r'<a[^>]*payments[^>]*>([\s\S]*?)</a>', html)
    if payments_match:
        print("  [Sidebar Payments Link]:")
        clean_p = re.sub(r'\s+', ' ', payments_match.group(0))
        print("   ", clean_p)
        
    # 2. Check active link in sidebar
    active_matches = re.findall(r'<a[^>]*class="[^"]*active[^"]*"[^>]*>([\s\S]*?)</a>', html)
    print(f"  [Active links in sidebar count: {len(active_matches)}]")
    for a in active_matches:
        print("   ", re.sub(r'\s+', ' ', a)[:60])
        
    # 3. Check for any unexpected text
    if "Yonex Pro Series" in html:
        # count how many times it appears
        cnt = html.count("Yonex Pro Series")
        print(f"  [WARN: 'Yonex Pro Series' appears {cnt} times in HTML!]")
        
    # 4. Check main title
    title_match = re.search(r'<h[1-3][^>]*class="[^"]*hero-title[^"]*"[^>]*>([\s\S]*?)</h[1-3]>', html)
    if title_match:
        print("  [Hero Title]:", re.sub(r'<[^>]+>', ' ', title_match.group(1)).strip())
        
    # 5. Check tables or main content
    tables = re.findall(r'<table[^>]*>', html)
    print(f"  [Tables in page: {len(tables)}]")
