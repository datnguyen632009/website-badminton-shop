from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 900})
    page.goto("http://localhost:8080/badmintonshop.vn/login")
    page.fill("input[name='email']", "admin@badminton.com")
    page.fill("input[name='password']", "admin123")
    page.click("button[type='submit']")
    page.wait_for_load_state("networkidle")
    print("Post-login URL:", page.url)
    
    # Try accessing admin dashboard
    page.goto("http://localhost:8080/badmintonshop.vn/admin/dashboard")
    page.wait_for_load_state("networkidle")
    print("Admin dashboard URL:", page.url)
    page.screenshot(path="scratch/test_admin_dashboard.png", full_page=True)
    browser.close()
