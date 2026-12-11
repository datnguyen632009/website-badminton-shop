# -*- coding: utf-8 -*-
import os
import re
from playwright.sync_api import sync_playwright
from PIL import Image

REPO_ROOT = os.path.abspath(r"d:\website badminton")
JSP_FOLDER = os.path.join(REPO_ROOT, "src", "main", "webapp")

# Import the helper functions from capture_full_ui_playwright
sys_path = os.path.join(REPO_ROOT, "scratch")
import sys
sys.path.insert(0, sys_path)
from capture_full_ui_playwright import jsp_to_design_html

jsp_path = os.path.join(JSP_FOLDER, "views", "admin", "manage_user_v1.jsp")
html_ui = jsp_to_design_html(jsp_path, JSP_FOLDER)

# Ensure session user is mocked so the admin profile card and logout are rendered
html_ui = html_ui.replace("${sessionScope.user.hoTen}", "Quản Trị Viên (Admin Master)")
html_ui = html_ui.replace("${sessionScope.user.vaiTro}", "Admin Master")

# Extra CSS to guarantee 100% full height sidebar without any white gap and beautiful styling
extra_css = """
<style>
.admin-shell {
    background: #0b1329 !important;
    display: flex !important;
    flex-direction: row !important;
    align-items: stretch !important;
    min-height: 100vh !important;
    width: 100% !important;
}
.admin-sidebar {
    width: 260px !important;
    min-width: 260px !important;
    max-width: 260px !important;
    flex: 0 0 260px !important;
    position: relative !important;
    top: 0 !important;
    left: 0 !important;
    bottom: auto !important;
    min-height: 100% !important;
    height: auto !important;
    max-height: none !important;
    background: linear-gradient(180deg, #0b1329 0%, #0f172a 60%, #090e1a 100%) !important;
    overflow: visible !important;
    display: flex !important;
    flex-direction: column !important;
}
.admin-sidebar .sidebar-menu-nav {
    overflow: visible !important;
    height: auto !important;
    max-height: none !important;
    flex: 1 0 auto !important;
}
.admin-sidebar .sidebar-bottom {
    margin-top: auto !important;
}
.admin-main-wrap {
    flex: 1 1 calc(100% - 260px) !important;
    min-width: 0 !important;
    width: calc(100% - 260px) !important;
    max-width: calc(100% - 260px) !important;
    margin-left: 0 !important;
    background: #f8fafc !important;
}
</style>
"""

if "</head>" in html_ui:
    html_ui = html_ui.replace("</head>", f"{extra_css}\n</head>")
else:
    html_ui = extra_css + html_ui

temp_html = os.path.join(REPO_ROOT, "scratch", "_test_admin_user.html")
with open(temp_html, "w", encoding="utf-8") as f:
    f.write(html_ui)

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1.5)
    page = context.new_page()
    page.goto(f"file:///{temp_html.replace(os.sep, '/')}", wait_until="domcontentloaded")
    page.wait_for_timeout(1000)
    
    test_out = os.path.join(REPO_ROOT, "scratch", "_test_captured_user.png")
    page.screenshot(path=test_out, full_page=True)
    browser.close()

im = Image.open(test_out)
print("Captured size:", im.size)
w, h = im.size
white_count = 0
for y_pct in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.98]:
    y = int(h * y_pct)
    pixel = im.getpixel((100, y))[:3]
    print(f"Y={y} ({int(y_pct*100)}%): rgb={pixel}")
    if pixel[0] > 200 and pixel[1] > 200 and pixel[2] > 200:
        white_count += 1

print(f"White count in left column: {white_count} (out of 10)")
