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
    context = browser.new_context(viewport={"width": 1366, "height": 850}, device_scale_factor=2)
    page = context.new_page()
    
    # 1. Login as Admin
    print("1. Logging in as Admin...")
    page.goto("http://localhost:8080/badmintonshop.vn/login?returnUrl=%2Fbadmintonshop.vn%2Fadmin%2Fdashboard", wait_until="domcontentloaded")
    page.fill("#email", "admin@badminton.com")
    page.fill("#password", "admin123")
    page.click("#submitBtn")
    page.wait_for_timeout(1000)
    print("Logged in! URL:", page.url)
    
    admin_targets = [
        ("hinh_42_ui_technician.png", "http://localhost:8080/badmintonshop.vn/technician"),
        ("hinh_43_ui_admin_cockpit.png", "http://localhost:8080/badmintonshop.vn/admin/dashboard"),
        ("hinh_44_ui_admin_catalog.png", "http://localhost:8080/badmintonshop.vn/admin/products"),
        ("hinh_45_ui_admin_orders.png", "http://localhost:8080/badmintonshop.vn/admin/orders"),
        ("hinh_46_ui_admin_users.png", "http://localhost:8080/badmintonshop.vn/admin/users"),
    ]
    
    for filename, url in admin_targets:
        print(f"Capturing {filename} from {url}...")
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.add_style_tag(content=CLEAN_CSS)
            page.wait_for_timeout(1000)
            
            fig_path = os.path.join(FIG_DIR, filename)
            ui_path = os.path.join(UI_DIR, filename)
            page.screenshot(path=fig_path, full_page=True)
            
            im = Image.open(fig_path)
            im.save(ui_path, format="PNG")
            print(f" -> SUCCESS: {filename} size={im.size} ratio={im.size[1]/im.size[0]:.2f}")
        except Exception as e:
            print(f" -> ERROR: {filename} from {url}: {e}")
            
    browser.close()
    print("All live admin screens captured successfully!")
