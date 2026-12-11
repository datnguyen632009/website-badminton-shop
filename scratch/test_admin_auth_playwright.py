# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    context = browser.new_context(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    page = context.new_page()
    
    print("1. Navigating to login...")
    page.goto("http://localhost:8080/badmintonshop.vn/login")
    page.wait_for_timeout(400)
    
    print("2. Clicking demo Admin chip...")
    page.click('.demo-chip-v1:has-text("Admin")')
    page.wait_for_timeout(300)
    
    print("3. Submitting login form...")
    page.click('button[type="submit"]')
    page.wait_for_load_state("networkidle")
    print("Current URL after login:", page.url)
    
    # 4. Visit technician
    res_tech = page.goto("http://localhost:8080/badmintonshop.vn/technician")
    page.wait_for_load_state("networkidle")
    print(f"4. Technician -> URL={page.url}, title={page.title()}, status={res_tech.status}")
    
    # 5. Visit admin dashboard
    res_dash = page.goto("http://localhost:8080/badmintonshop.vn/admin/dashboard")
    page.wait_for_load_state("networkidle")
    print(f"5. Admin Dashboard -> URL={page.url}, title={page.title()}, status={res_dash.status}")
    
    # 6. Visit admin product
    res_prod = page.goto("http://localhost:8080/badmintonshop.vn/admin/product")
    page.wait_for_load_state("networkidle")
    print(f"6. Admin Product -> URL={page.url}, title={page.title()}, status={res_prod.status}")
    
    # 7. Visit admin order
    res_ord = page.goto("http://localhost:8080/badmintonshop.vn/admin/order")
    page.wait_for_load_state("networkidle")
    print(f"7. Admin Order -> URL={page.url}, title={page.title()}, status={res_ord.status}")
    
    # 8. Visit admin user
    res_user = page.goto("http://localhost:8080/badmintonshop.vn/admin/user")
    page.wait_for_load_state("networkidle")
    print(f"8. Admin User -> URL={page.url}, title={page.title()}, status={res_user.status}")
    
    browser.close()
    print("Test finished successfully!")
