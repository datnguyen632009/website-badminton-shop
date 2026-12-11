# -*- coding: utf-8 -*-
from playwright.sync_api import sync_playwright
from PIL import Image
import os

REPO_ROOT = os.path.abspath(r"d:\website badminton")
FIG_DIR = os.path.join(REPO_ROOT, "docs", "Báo Cáo", "figures")
UI_DIR = os.path.join(REPO_ROOT, "ui_design_screenshots")

CLEAN_CSS = """
  #aiCopilotWidget, #aiCopilotDrawer, #aiCopilotTrigger, .ai-copilot-window, #gemini-copilot, .ai-chat-drawer, .btn-copilot-trigger, #aiChatTrigger {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    pointer-events: none !important;
  }
  ::-webkit-scrollbar { display: none !important; }
"""

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="networkidle")
    page.add_style_tag(content=CLEAN_CSS)
    page.wait_for_timeout(1000)
    
    # Save full page
    full_path = os.path.join(REPO_ROOT, "scratch", "_home_full_with_imgs.png")
    page.screenshot(path=full_path, full_page=True)
    
    # Also find footer position in CSS px
    footer_box = page.locator("footer").first.bounding_box()
    trending_box = page.locator(".product-img-mk").first.bounding_box()
    
    browser.close()

im = Image.open(full_path)
w, h = im.size
print(f"Full home screenshot: {w}x{h}")
print(f"Trending first product box: {trending_box}")
print(f"Footer box: {footer_box}")

# The user wants to see the product cards clearly and prominently on Home!
# At 2x retina scale:
# Header -> Banner -> Category cards -> AI quiz -> Trending products (SP1, SP2, SP3, SP4, SP5) -> New release products
# Cut after new release products (around y = (trending_box['y'] + 1950) * 2 = ~4000 * 2 = 8000 px)
# and append footer (footer_box['y'] * 2 to end)
scale = 2
cut_products_end = int((trending_box['y'] + 1750) * scale)
cut_products_end = min(cut_products_end, h - 2000)

footer_y = int(footer_box['y'] * scale)

top_part = im.crop((0, 0, w, cut_products_end))
footer_part = im.crop((0, footer_y, w, h))

stitched_h = top_part.size[1] + footer_part.size[1]
stitched = Image.new("RGB", (w, stitched_h), (255, 255, 255))
stitched.paste(top_part, (0, 0))
stitched.paste(footer_part, (0, top_part.size[1]))

fig_target = os.path.join(FIG_DIR, "hinh_31_ui_home.png")
ui_target = os.path.join(UI_DIR, "hinh_31_ui_home.png")
stitched.save(fig_target, format="PNG")
stitched.save(ui_target, format="PNG")

print(f"SUCCESS: Created hinh_31_ui_home.png size={stitched.size} with REAL PRODUCTS and FOOTER!")
