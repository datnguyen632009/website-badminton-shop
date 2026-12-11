# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="domcontentloaded")
    page.wait_for_timeout(500)
    
    loc1 = page.get_by_text("TRENDING SẢN PHẨM NỔI BẬT")
    print("Trending count:", loc1.count())
    if loc1.count() > 0:
        print("Trending box:", loc1.first.bounding_box())
        
    loc2 = page.get_by_text("NEW RELEASE SẢN PHẨM MỚI")
    print("New Release count:", loc2.count())
    if loc2.count() > 0:
        print("New Release box:", loc2.first.bounding_box())
        
    loc3 = page.locator("footer")
    print("Footer count:", loc3.count())
    if loc3.count() > 0:
        print("Footer box:", loc3.first.bounding_box())
        
    browser.close()
