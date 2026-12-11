# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    context = browser.new_context(viewport={"width": 1366, "height": 850})
    page = context.new_page()
    
    # 1. Login as Admin
    page.goto("http://localhost:8080/badmintonshop.vn/login?returnUrl=%2Fbadmintonshop.vn%2Fadmin%2Fproducts", wait_until="domcontentloaded")
    page.fill("#email", "admin@badminton.com")
    page.fill("#password", "admin123")
    page.click("#submitBtn")
    page.wait_for_timeout(2000)
    print("Visited /admin/products to trigger sync! URL:", page.url)
    
    # 2. Check /home images
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="networkidle")
    page.wait_for_timeout(1000)
    
    imgs = page.eval_on_selector_all(".product-img-mk", """
        els => els.slice(0, 8).map(el => ({
            src: el.src,
            w: el.naturalWidth,
            h: el.naturalHeight,
            alt: el.alt
        }))
    """)
    print("Product images on Home:")
    for i in imgs:
        print(f"  {i['w']}x{i['h']} | src={i['src'][:60]} | alt={i['alt'][:30]}")
        
    browser.close()
