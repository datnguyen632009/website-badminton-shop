# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    context = browser.new_context(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    page = context.new_page()
    
    # Listen to console
    page.on("console", lambda msg: print("PAGE LOG:", msg.text))
    
    print("Go to login with returnUrl...")
    page.goto("http://localhost:8080/badmintonshop.vn/login?returnUrl=%2Fbadmintonshop.vn%2Fadmin%2Fdashboard")
    page.wait_for_timeout(300)
    
    # Fill manually
    page.fill("#email", "admin@badminton.com")
    page.fill("#password", "admin123")
    print("Filled form. Clicking submit...")
    
    with page.expect_navigation():
        page.click("#submitBtn")
        
    print("URL after submit:", page.url)
    print("Page title after submit:", page.title())
    content = page.content()
    print("Contains 'Dashboard Quản Trị':", "Dashboard Quản Trị" in content or "Executive Cockpit" in content)
    print("Contains 'errorMessage':", "errorMessage" in content or "alert-danger" in content)
    if "alert-danger" in content or "errorMessage" in content:
        import re
        err = re.findall(r'<div[^>]*alert-danger[^>]*>(.*?)</div>', content, re.DOTALL)
        print("Error alerts:", err)
        
    browser.close()
