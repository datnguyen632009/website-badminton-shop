# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    
    # Listen to failed requests
    failed_imgs = []
    page.on("requestfailed", lambda req: failed_imgs.append(req.url))
    
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="networkidle")
    page.wait_for_timeout(500)
    
    # Get all product images
    imgs = page.eval_on_selector_all("img", """
        els => els.map(el => ({
            src: el.src,
            naturalWidth: el.naturalWidth,
            naturalHeight: el.naturalHeight,
            complete: el.complete,
            alt: el.alt
        }))
    """)
    print(f"Total img tags on home: {len(imgs)}")
    loaded = [i for i in imgs if i['naturalWidth'] > 0]
    broken = [i for i in imgs if i['naturalWidth'] == 0]
    print(f"Loaded: {len(loaded)}, Broken: {len(broken)}")
    for b in broken[:5]:
        print(f"BROKEN IMG: src={b['src'][:80]} alt={b['alt']}")
    for l in loaded[:5]:
        print(f"OK IMG: {l['naturalWidth']}x{l['naturalHeight']} | src={l['src'][:70]}")
        
    browser.close()
