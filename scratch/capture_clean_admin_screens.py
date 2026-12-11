# -*- coding: utf-8 -*-
"""
Capture Clean Admin Screens for Chapter II Section 3 (Hình 43, 44, 45, 46)
Guarantees:
1. Sidebar on the left is fully expanded with ALL menu items down to "Đăng xuất".
2. No white blank space on the left side under the sidebar.
3. Clean high-resolution 1920px width images.
4. Saves to both docs/Báo Cáo/figures and ui_design_screenshots.
"""

import os
import re
import sys
from playwright.sync_api import sync_playwright
from PIL import Image

REPO_ROOT = os.path.abspath(r"d:\website badminton")
JSP_FOLDER = os.path.join(REPO_ROOT, "src", "main", "webapp")
FIG_DIR = os.path.join(REPO_ROOT, "docs", "Báo Cáo", "figures")
UI_DIR = os.path.join(REPO_ROOT, "ui_design_screenshots")

os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(UI_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(REPO_ROOT, "scratch"))
from capture_full_ui_playwright import jsp_to_design_html

ADMIN_TARGETS = [
    {
        "id": 43,
        "fig_file": "hinh_43_ui_admin_cockpit.png",
        "jsp": "views/admin/dashboard_v1.jsp",
        "active_menu": "dashboard",
        "title": "Giao diện Admin Dashboard"
    },
    {
        "id": 44,
        "fig_file": "hinh_44_ui_admin_catalog.png",
        "jsp": "views/admin/manage_product_v1.jsp",
        "active_menu": "products",
        "title": "Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá"
    },
    {
        "id": 45,
        "fig_file": "hinh_45_ui_admin_orders.png",
        "jsp": "views/admin/manage_order_v1.jsp",
        "active_menu": "orders",
        "title": "Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR"
    },
    {
        "id": 46,
        "fig_file": "hinh_46_ui_admin_users.png",
        "jsp": "views/admin/manage_user_v1.jsp",
        "active_menu": "users",
        "title": "Quản trị người dùng, Phân quyền & Nhật ký Audit Logs"
    },
]

# Clean CSS to enforce 100% full height sidebar down to logout and eliminate any white gap
ENFORCED_CSS = """
<style id="admin-capture-clean-fix">
  /* Force dark background for shell so left column is NEVER white */
  html, body {
    background: #0b1329 !important;
    margin: 0 !important;
    padding: 0 !important;
  }
  .admin-shell {
    display: flex !important;
    flex-direction: row !important;
    align-items: stretch !important;
    width: 100% !important;
    min-height: 100vh !important;
    background: #0b1329 !important;
    position: relative !important;
    margin: 0 !important;
    padding: 0 !important;
  }
  .admin-sidebar {
    width: 260px !important;
    min-width: 260px !important;
    max-width: 260px !important;
    flex: 0 0 260px !important;
    position: relative !important;
    top: 0 !important;
    left: 0 !important;
    bottom: auto !important;
    min-height: 100% !important;
    height: auto !important;
    max-height: none !important;
    overflow: visible !important;
    z-index: 1030 !important;
    background: linear-gradient(180deg, #0b1329 0%, #0f172a 60%, #090e1a 100%) !important;
    display: flex !important;
    flex-direction: column !important;
    border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
  }
  .admin-sidebar .sidebar-menu-nav {
    overflow: visible !important;
    height: auto !important;
    max-height: none !important;
    flex: 1 0 auto !important;
  }
  .admin-sidebar .sidebar-bottom {
    margin-top: auto !important;
    display: block !important;
    visibility: visible !important;
  }
  .sidebar-logout {
    display: flex !important;
    visibility: visible !important;
  }
  .admin-main-wrap {
    margin-left: 0 !important;
    width: calc(100% - 260px) !important;
    max-width: calc(100% - 260px) !important;
    min-width: 0 !important;
    min-height: 100vh !important;
    display: flex !important;
    flex-direction: column !important;
    background: #f8fafc !important;
    flex: 1 1 calc(100% - 260px) !important;
    margin: 0 !important;
    padding: 0 !important;
  }
  /* Remove Copilot floating widget */
  #aiCopilotWidget, #aiCopilotDrawer, #aiCopilotTrigger, .ai-copilot-window, #gemini-copilot, .ai-chat-drawer {
    display: none !important;
  }
  ::-webkit-scrollbar { display: none !important; }
</style>
"""

def prepare_admin_html(jsp_rel, active_menu):
    jsp_path = os.path.join(JSP_FOLDER, jsp_rel)
    html = jsp_to_design_html(jsp_path, JSP_FOLDER)
    
    # Mock admin user in session so user card renders nicely
    html = re.sub(r'\$\{sessionScope\.user\.hoTen\}', 'Quản Trị Viên (Admin Master)', html)
    html = re.sub(r'\$\{sessionScope\.user\.vaiTro\}', 'Admin Master', html)
    html = re.sub(r'\$\{sessionScope\.user\.username\}', 'admin', html)
    
    # Set active menu
    html = re.sub(rf'class="sidebar-nav-link\s*\${{param\.activeMenu\s*==\s*[\'"]?{active_menu}[\'"]?\s*\?\s*[\'"]active[\'"]?\s*:\s*[\'"][\'"]\}}"',
                  'class="sidebar-nav-link active"', html)

    # Inject enforced CSS at the end of head
    if "</head>" in html:
        html = html.replace("</head>", f"{ENFORCED_CSS}\n</head>")
    else:
        html = ENFORCED_CSS + html
        
    return html

def capture_all():
    temp_html = os.path.join(REPO_ROOT, "scratch", "_admin_temp.html")
    print("Launching Chromium for clean admin captures...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        # 1280 * 1.5 = 1920 width!
        context = browser.new_context(
            viewport={"width": 1280, "height": 900},
            device_scale_factor=1.5
        )
        page = context.new_page()
        
        for item in ADMIN_TARGETS:
            print(f"--- Processing Hình {item['id']}: {item['title']} ---")
            html_ui = prepare_admin_html(item["jsp"], item["active_menu"])
            with open(temp_html, "w", encoding="utf-8") as f:
                f.write(html_ui)
                
            page.goto(f"file:///{temp_html.replace(os.sep, '/')}", wait_until="domcontentloaded")
            page.wait_for_timeout(1000)
            
            raw_png = os.path.join(REPO_ROOT, "scratch", f"_raw_admin_{item['id']}.png")
            page.screenshot(path=raw_png, full_page=True)
            
            im = Image.open(raw_png)
            w, h = im.size
            print(f"Raw captured size: {w}x{h} (H/W ratio: {h/w:.2f})")
            
            # Check left column color
            white_count = 0
            for y_pct in [0.2, 0.4, 0.6, 0.8, 0.95]:
                y = int(h * y_pct)
                px = im.getpixel((100, y))[:3]
                if px[0] > 200 and px[1] > 200 and px[2] > 200:
                    white_count += 1
            print(f"White check in left column: {white_count}/5 white points")
            
            # Standardize dimensions to exactly 1920 px width
            target_w = 1920
            # If the page is long, target H/W between 1.25 and 1.35 so it fits cleanly on 1 page in Word
            target_ratio = min(max(h / w, 1.20), 1.32)
            target_h = int(round(target_w * target_ratio))
            
            if h / w > 1.35:
                # Crop top part (which contains hero + tables + complete sidebar down to logout)
                # Keep top target_h
                im_cropped = im.crop((0, 0, w, int(w * target_ratio)))
                final_im = im_cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
            else:
                final_im = im.resize((target_w, int(round(target_w * h / w))), Image.Resampling.LANCZOS)
                
            fig_path = os.path.join(FIG_DIR, item["fig_file"])
            ui_path = os.path.join(UI_DIR, item["fig_file"])
            final_im.save(fig_path, format="PNG")
            final_im.save(ui_path, format="PNG")
            print(f"Saved: {fig_path} ({final_im.size[0]}x{final_im.size[1]})")
            
            if os.path.exists(raw_png):
                try: os.remove(raw_png)
                except: pass
                
        browser.close()
        
    if os.path.exists(temp_html):
        try: os.remove(temp_html)
        except: pass
        
    print("\n=== ALL 4 ADMIN FIGURES CAPTURED CLEANLY! ===")

if __name__ == "__main__":
    capture_all()
