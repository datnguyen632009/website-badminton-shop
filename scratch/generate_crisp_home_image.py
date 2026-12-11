# -*- coding: utf-8 -*-
import os
from playwright.sync_api import sync_playwright
from PIL import Image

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
    
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="domcontentloaded", timeout=20000)
    page.add_style_tag(content=CLEAN_CSS)
    # Wait for images to load
    page.wait_for_timeout(1000)
    
    # 1. Capture Header down through Hero Banner, AI Matchmaker, and Trending Rackets
    # Find bounding box of Trending + New Release products
    box_trending = page.locator("text='TRENDING SẢN PHẨM NỔI BẬT'").first.bounding_box()
    box_new = page.locator("text='NEW RELEASE SẢN PHẨM MỚI'").first.bounding_box()
    box_footer = page.locator("footer").first.bounding_box()
    
    print("Bounding boxes:", "Trending:", box_trending, "New:", box_new, "Footer:", box_footer)
    
    # Full page screenshot
    full_temp = os.path.join(REPO_ROOT, "scratch", "_full_home_temp.png")
    page.screenshot(path=full_temp, full_page=True)
    
    browser.close()

im = Image.open(full_temp)
w, h = im.size
print(f"Full home screenshot size: {w}x{h}")

# The user wants to see the product cards clearly and prominently on Home!
# Let's crop from y=0 down to the bottom of the NEW RELEASE products, then append the footer!
# At device_scale_factor=2:
scale = 2
if box_new and box_footer:
    # Top section: from 0 down to bottom of New Release section (around y = (box_new['y'] + 680) * scale)
    y_cut = int((box_new['y'] + 720) * scale)
    y_cut = min(y_cut, h)
    top_part = im.crop((0, 0, w, y_cut))
    
    # Footer section:
    footer_y = int(box_footer['y'] * scale)
    footer_part = im.crop((0, footer_y, w, h))
    
    # Stitch top_part + footer_part
    stitched_h = top_part.size[1] + footer_part.size[1]
    stitched = Image.new("RGB", (w, stitched_h), (255, 255, 255))
    stitched.paste(top_part, (0, 0))
    stitched.paste(footer_part, (0, top_part.size[1]))
    
    target_fig = os.path.join(FIG_DIR, "hinh_31_ui_home.png")
    target_ui = os.path.join(UI_DIR, "hinh_31_ui_home.png")
    stitched.save(target_fig, format="PNG")
    stitched.save(target_ui, format="PNG")
    print(f"SUCCESS: Saved hinh_31_ui_home.png with size {stitched.size} (aspect ratio {stitched.size[1]/stitched.size[0]:.2f})")
else:
    print("Could not find boxes, saving full")
    im.save(os.path.join(FIG_DIR, "hinh_31_ui_home.png"))
