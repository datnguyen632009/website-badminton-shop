import os
from PIL import Image

def test_home_height():
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    from capture_full_ui_playwright import jsp_to_design_html, JSP_FOLDER
    from playwright.sync_api import sync_playwright

    jsp_path = os.path.join(JSP_FOLDER, "views/client/home_v1.jsp")
    html_ui = jsp_to_design_html(jsp_path, JSP_FOLDER)
    
    # Write to temp file
    temp_html = "scratch/_test_home.html"
    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html_ui)

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1.5)
        page = context.new_page()
        page.goto(f"file:///{os.path.abspath(temp_html).replace(os.sep, '/')}", wait_until="domcontentloaded")
        page.wait_for_timeout(500)
        out_png = "scratch/_test_home.png"
        page.screenshot(path=out_png, full_page=True)
        browser.close()

    with Image.open(out_png) as im:
        print(f"Captured test home: {im.size[0]}x{im.size[1]} (ratio={im.size[1]/im.size[0]:.2f})")

if __name__ == "__main__":
    test_home_height()
