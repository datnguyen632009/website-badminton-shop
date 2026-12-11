# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    context = browser.new_context(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    page = context.new_page()
    
    # 1. Login as Admin
    print("Logging in as Admin...")
    page.goto("http://localhost:8080/badmintonshop.vn/login?returnUrl=%2Fbadmintonshop.vn%2Fadmin%2Fdashboard")
    page.wait_for_timeout(300)
    page.fill("#email", "admin@badminton.com")
    page.fill("#password", "admin123")
    with page.expect_navigation():
        page.click("#submitBtn")
    print("Logged in! URL:", page.url)
    
    admin_screens = [
        ("hinh_42_ui_technician", "http://localhost:8080/badmintonshop.vn/technician"),
        ("hinh_43_ui_admin_cockpit", "http://localhost:8080/badmintonshop.vn/admin/dashboard"),
        ("hinh_44_ui_admin_catalog", "http://localhost:8080/badmintonshop.vn/admin/product"),
        ("hinh_45_ui_admin_orders", "http://localhost:8080/badmintonshop.vn/admin/order"),
        ("hinh_46_ui_admin_users", "http://localhost:8080/badmintonshop.vn/admin/user"),
    ]
    
    for name, url in admin_screens:
        res = page.goto(url)
        page.wait_for_load_state("networkidle")
        print(f"[{name}] URL={page.url}, title={page.title()}, status={res.status}")
        
    browser.close()
