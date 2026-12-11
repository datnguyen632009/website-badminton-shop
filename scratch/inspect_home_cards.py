# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850}, device_scale_factor=1)
    
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="domcontentloaded")
    page.wait_for_timeout(400)
    
    cards = page.eval_on_selector_all(".card, .product-card, .col-md-3, .col-lg-3, [class*='product']", """
        els => els.slice(0, 10).map(el => ({
            tag: el.tagName,
            className: el.className,
            top: el.offsetTop,
            h: el.offsetHeight,
            text: (el.innerText || '').substring(0, 50).replace(/\\n/g, ' ')
        }))
    """)
    for c in cards:
        print(f"top={c['top']:5d} h={c['h']:5d} | {c['className'][:35]} | {c['text']}")
        
    browser.close()
