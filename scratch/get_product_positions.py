from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850})
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="networkidle")
    
    # Get bounding boxes of product cards
    cards = page.query_selector_all(".product-title")
    print(f"Total .product-title elements: {len(cards)}")
    for i, c in enumerate(cards[:5]):
        box = c.bounding_box()
        text = c.inner_text().strip()
        print(f"  [{i}] '{text}': {box}")
        
    sec = page.query_selector("section.product-section, .products-grid, #featured-products")
    if sec:
        print("Product section box:", sec.bounding_box())
        
    # Check total scroll height
    h = page.evaluate("() => document.body.scrollHeight")
    print("Total scrollHeight:", h)
    browser.close()
