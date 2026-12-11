# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    context = browser.new_context(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    page = context.new_page()
    
    print("Navigating with domcontentloaded...")
    page.goto("http://localhost:8080/badmintonshop.vn/login", wait_until="domcontentloaded", timeout=15000)
    page.fill("#email", "admin@badminton.com")
    page.fill("#password", "admin123")
    page.click("#submitBtn")
    page.wait_for_timeout(1000)
    print("URL after login:", page.url)
    
    routes = [
        ("3.12 Technician", "http://localhost:8080/badmintonshop.vn/technician"),
        ("3.13 Admin Cockpit", "http://localhost:8080/badmintonshop.vn/admin/dashboard"),
        ("3.14 Admin Products", "http://localhost:8080/badmintonshop.vn/admin/products"),
        ("3.15 Admin Orders", "http://localhost:8080/badmintonshop.vn/admin/orders"),
        ("3.16 Admin Users", "http://localhost:8080/badmintonshop.vn/admin/users"),
    ]
    
    for name, url in routes:
        try:
            res = page.goto(url, wait_until="domcontentloaded", timeout=15000)
            page.wait_for_timeout(400)
            print(f"[{name}] URL={page.url}, title={page.title()}, status={res.status if res else 'N/A'}")
        except Exception as e:
            print(f"[{name}] ERROR: {e}")
            
    browser.close()
