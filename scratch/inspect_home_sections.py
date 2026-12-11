# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
from PIL import Image
import os

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="networkidle")
    page.wait_for_timeout(500)
    
    # Check elements and heights
    sections = page.eval_on_selector_all("section, .container, header, footer", """
        elements => elements.map(el => ({
            tag: el.tagName,
            id: el.id,
            className: el.className,
            offsetTop: el.offsetTop,
            offsetHeight: el.offsetHeight,
            innerText: (el.innerText || '').substring(0, 60)
        }))
    """)
    for s in sections[:15]:
        print(f"{s['tag']:6s} id={s['id']:15s} top={s['offsetTop']:5d} h={s['offsetHeight']:5d} | {s['innerText'].replace(chr(10), ' ')}")
        
    browser.close()
