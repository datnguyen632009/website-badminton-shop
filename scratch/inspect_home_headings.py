# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850}, device_scale_factor=1)
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="domcontentloaded")
    page.wait_for_timeout(400)
    
    headings = page.eval_on_selector_all("h2, h3, h4", """
        els => els.map(el => ({
            tag: el.tagName,
            top: el.offsetTop,
            text: el.innerText.replace(/\\n/g, ' ')
        }))
    """)
    for h in headings:
        print(f"top={h['top']:5d} | <{h['tag']}> {h['text']}")
        
    browser.close()
