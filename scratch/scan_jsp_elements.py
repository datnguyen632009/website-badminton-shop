# -*- coding: utf-8 -*-
"""Quét chi tiết mã nguồn các file JSP cốt lõi để lấy chính xác các phần tử UI."""
import os
import re
from pathlib import Path

jsp_targets = [
    ("Trang chủ", Path("src/main/webapp/views/client/home_v2.jsp")),
    ("Đăng nhập", Path("src/main/webapp/views/client/login_v2.jsp")),
    ("Đăng ký", Path("src/main/webapp/views/client/register_v2.jsp")),
    ("Chi tiết sản phẩm & Đan cước", Path("src/main/webapp/views/client/product_detail_v2.jsp")),
    ("Giỏ hàng", Path("src/main/webapp/views/client/cart_v2.jsp")),
    ("Thanh toán", Path("src/main/webapp/views/client/checkout_v2.jsp")),
    ("Quản trị Sản phẩm", Path("src/main/webapp/views/admin/manage_product_v2.jsp")),
    ("Biểu mẫu Sản phẩm Admin", Path("src/main/webapp/views/admin/product_form_v2.jsp")),
    ("Quản trị Đơn hàng Admin", Path("src/main/webapp/views/admin/manage_order_v2.jsp")),
    ("Quản trị Danh mục Admin", Path("src/main/webapp/views/admin/manage_category_v2.jsp")),
    ("So sánh vợt", Path("src/main/webapp/views/client/compare_v2.jsp")),
    ("Cửa hàng / Bộ lọc", Path("src/main/webapp/views/client/product_list_v2.jsp")),
    ("Bàn làm việc Kỹ thuật viên", Path("src/main/webapp/views/technician/workbench_v2.jsp")),
    ("Admin Dashboard", Path("src/main/webapp/views/admin/dashboard_v2.jsp")),
]

print("=== BẮT ĐẦU QUÉT FILE JSP THỰC TẾ TRONG DỰ ÁN ===")
for name, p in jsp_targets:
    if not p.exists():
        print(f"[MISSING] {name}: {p}")
        continue
    content = p.read_text(encoding="utf-8", errors="ignore")
    print(f"\n--- {name} ({p.name}) - {len(content):,} ký tự ---")
    
    # 1. Quét forms
    forms = re.findall(r'<form\b[^>]*>', content, re.IGNORECASE)
    print(f"  * Forms ({len(forms)}):")
    for f in forms[:5]:
        print("    ", f.strip())
        
    # 2. Quét inputs
    inputs = re.findall(r'<input\b[^>]*>', content, re.IGNORECASE)
    print(f"  * Inputs ({len(inputs)}):")
    for inp in inputs[:10]:
        print("    ", inp.strip())
        
    # 3. Quét buttons
    buttons = re.findall(r'<button\b[^>]*>.*?</button>', content, re.IGNORECASE | re.DOTALL)
    print(f"  * Buttons ({len(buttons)}):")
    for btn in buttons[:8]:
        clean_btn = " ".join(btn.split())
        print("    ", clean_btn[:120])
        
    # 4. Quét selects
    selects = re.findall(r'<select\b[^>]*>', content, re.IGNORECASE)
    print(f"  * Selects ({len(selects)}):")
    for sel in selects[:5]:
        print("    ", sel.strip())

    # 5. Quét tables
    tables = re.findall(r'<table\b[^>]*>', content, re.IGNORECASE)
    ths = re.findall(r'<th\b[^>]*>(.*?)</th>', content, re.IGNORECASE | re.DOTALL)
    clean_ths = [" ".join(re.sub(r'<[^>]+>', '', t).split()) for t in ths]
    print(f"  * Tables ({len(tables)}), Table Headers: {clean_ths[:10]}")
