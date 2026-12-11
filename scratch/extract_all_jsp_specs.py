# -*- coding: utf-8 -*-
"""Trích xuất và kiểm toán chính xác 100% dữ liệu từ các tệp JSP của hệ thống."""
import re
from pathlib import Path

jsp_files = {
    "home": Path("src/main/webapp/views/client/home_v2.jsp"),
    "login": Path("src/main/webapp/views/client/login_v2.jsp"),
    "register": Path("src/main/webapp/views/client/register_v2.jsp"),
    "detail": Path("src/main/webapp/views/client/product_detail_v2.jsp"),
    "cart": Path("src/main/webapp/views/client/cart_v2.jsp"),
    "checkout": Path("src/main/webapp/views/client/checkout_v2.jsp"),
    "manage_product": Path("src/main/webapp/views/admin/manage_product_v2.jsp"),
    "product_form": Path("src/main/webapp/views/admin/product_form_v2.jsp"),
    "manage_order": Path("src/main/webapp/views/admin/manage_order_v2.jsp"),
    "manage_category": Path("src/main/webapp/views/admin/manage_category_v2.jsp"),
    "compare": Path("src/main/webapp/views/client/compare_v2.jsp"),
    "product_list": Path("src/main/webapp/views/client/product_list_v2.jsp"),
    "workbench": Path("src/main/webapp/views/technician/workbench_v2.jsp"),
    "dashboard": Path("src/main/webapp/views/admin/dashboard_v2.jsp"),
}

print("=== KIỂM TRA SỰ TỒN TẠI CỦA 14 FILE JSP ===")
for k, p in jsp_files.items():
    print(f"{k:15}: {'EXISTS' if p.exists() else 'MISSING'} ({p})")
