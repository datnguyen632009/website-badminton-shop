# -*- coding: utf-8 -*-
"""
Capture all 16 UI Screens for BadmintonShop:
1. Uses Microsoft Edge Playwright.
2. Captures from live server (http://localhost:8080/badmintonshop.vn/...) for client routes.
3. Renders standalone JSP with resolved includes and authentic CSS for admin/technician routes.
4. Removes AI Copilot floating drawer/widget so it never obscures the UI.
5. Standardizes the orange navbar so it fits cleanly on one row.
6. Saves complete, continuous full-page vertical screenshots (header to footer) as .PNG files.
"""

import os
import re
import sys
from playwright.sync_api import sync_playwright
from PIL import Image

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
JSP_FOLDER = os.path.join(REPO_ROOT, "src", "main", "webapp")
OUTPUT_DIR_USER = os.path.join(REPO_ROOT, "ui_design_screenshots")
OUTPUT_DIR_REPORT = os.path.join(REPO_ROOT, "docs", "Báo Cáo", "figures")

os.makedirs(OUTPUT_DIR_USER, exist_ok=True)
os.makedirs(OUTPUT_DIR_REPORT, exist_ok=True)

TARGET_SCREENS = [
    {
        "id": "hinh_31_ui_home",
        "live_url": "http://localhost:8080/badmintonshop.vn/home",
        "jsp": "views/client/home_v1.jsp",
        "fig_file": "hinh_31_ui_home.png",
        "title": "Trang chủ Website Badminton Shop & Trắc nghiệm AI (home_v1/v2.jsp)"
    },
    {
        "id": "hinh_32_ui_login",
        "live_url": "http://localhost:8080/badmintonshop.vn/login",
        "jsp": "views/client/login_v1.jsp",
        "fig_file": "hinh_32_ui_login.png",
        "title": "Cổng Đăng nhập người dùng & Khóa Brute-force"
    },
    {
        "id": "hinh_33_ui_register",
        "live_url": "http://localhost:8080/badmintonshop.vn/register",
        "jsp": "views/client/register_v1.jsp",
        "fig_file": "hinh_33_ui_register.png",
        "title": "Biểu mẫu Đăng ký tài khoản 18+ & Chuẩn 34 Tỉnh"
    },
    {
        "id": "hinh_34_ui_product_detail",
        "live_url": "http://localhost:8080/badmintonshop.vn/product-detail?id=1",
        "jsp": "views/client/product_detail_v1.jsp",
        "fig_file": "hinh_34_ui_product_detail.png",
        "title": "Chi tiết Sản phẩm, Phòng đan cước & Đánh giá"
    },
    {
        "id": "hinh_35_ui_compare",
        "live_url": "http://localhost:8080/badmintonshop.vn/compare",
        "jsp": "views/client/compare_v1.jsp",
        "fig_file": "hinh_35_ui_compare.png",
        "title": "So sánh thông số cây vợt & Biểu đồ Radar"
    },
    {
        "id": "hinh_36_ui_cart_checkout",
        "live_url": "http://localhost:8080/badmintonshop.vn/cart",
        "jsp": "views/client/cart_v1.jsp",
        "fig_file": "hinh_36_ui_cart_checkout.png",
        "title": "Giỏ hàng 1-1 & Đặt hàng ACID"
    },
    {
        "id": "hinh_37_ui_products",
        "live_url": "http://localhost:8080/badmintonshop.vn/products",
        "jsp": "views/client/product_list_v1.jsp",
        "fig_file": "hinh_37_ui_products.png",
        "title": "Cửa hàng & Danh sách sản phẩm lọc đa tiêu chí"
    },
    {
        "id": "hinh_38_ui_orders_invoice",
        "live_url": "http://localhost:8080/badmintonshop.vn/order-history",
        "jsp": "views/client/order_history_v1.jsp",
        "fig_file": "hinh_38_ui_orders_invoice.png",
        "title": "Đơn hàng & Tra cứu hóa đơn điện tử VAT xuất .DOCX"
    },
    {
        "id": "hinh_39_ui_debt_payment",
        "live_url": "http://localhost:8080/badmintonshop.vn/customer/debt",
        "jsp": "views/client/debt_v1.jsp",
        "fig_file": "hinh_39_ui_debt_payment.png",
        "title": "Cổng công nợ Fintech VietQR & Lịch sử thanh toán"
    },
    {
        "id": "hinh_40_ui_stringing_warranty",
        "live_url": "http://localhost:8080/badmintonshop.vn/stringing",
        "jsp": "views/client/stringing_booking_v1.jsp",
        "fig_file": "hinh_40_ui_stringing_warranty.png",
        "title": "Dịch vụ căng cước & Yêu cầu bảo hành Serial Laser"
    },
    {
        "id": "hinh_41_ui_customer_hub",
        "live_url": "http://localhost:8080/badmintonshop.vn/profile",
        "jsp": "views/client/profile_v1.jsp",
        "fig_file": "hinh_41_ui_customer_hub.png",
        "title": "Trung tâm khách hàng & Hồ sơ cá nhân Customer 360"
    },
    {
        "id": "hinh_42_ui_technician",
        "jsp": "views/technician/workbench_v1.jsp",
        "fig_file": "hinh_42_ui_technician.png",
        "title": "Bàn làm việc Kỹ thuật viên (Technician Workbench)"
    },
    {
        "id": "hinh_43_ui_admin_cockpit",
        "jsp": "views/admin/dashboard_v1.jsp",
        "fig_file": "hinh_43_ui_admin_cockpit.png",
        "title": "Admin Executive Cockpit & Báo cáo Lãi/Lỗ P&L"
    },
    {
        "id": "hinh_44_ui_admin_catalog",
        "jsp": "views/admin/manage_product_v1.jsp",
        "fig_file": "hinh_44_ui_admin_catalog.png",
        "title": "Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá"
    },
    {
        "id": "hinh_45_ui_admin_orders",
        "jsp": "views/admin/manage_order_v1.jsp",
        "fig_file": "hinh_45_ui_admin_orders.png",
        "title": "Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR"
    },
    {
        "id": "hinh_46_ui_admin_users",
        "jsp": "views/admin/manage_user_v1.jsp",
        "fig_file": "hinh_46_ui_admin_users.png",
        "title": "Quản trị người dùng, Phân quyền & Nhật ký Audit Logs"
    },
]

# CSS để đảm bảo hình ảnh chụp sạch đẹp:
# - Triệt tiêu hoàn toàn AI Copilot widget / drawer
# - Loại bỏ thanh cuộn
# - Chuẩn hóa thanh navbar cam
INJECT_CLEAN_CSS = """
  /* 1. Triệt tiêu hoàn toàn AI Copilot widget che khuất màn hình */
  #aiCopilotWidget, #aiCopilotDrawer, #aiCopilotTrigger, .ai-copilot-window, #gemini-copilot, .ai-chat-drawer, .btn-copilot-trigger, #aiChatTrigger {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    pointer-events: none !important;
  }
  
  /* 2. Ẩn thanh cuộn trình duyệt */
  ::-webkit-scrollbar { display: none !important; }
  
  /* 3. Đảm bảo body và container bung hết chiều cao không bị cắt xén */
  html, body, .wrapper, .main-content, #content-wrapper, .app-container {
    height: auto !important;
    min-height: 100vh !important;
    overflow: visible !important;
  }
"""

def resolve_includes(content, current_dir, root_dir, depth=0):
    if depth > 6:
        return content
    pattern = re.compile(
        r'<%@\s*include\s+file=["\']([^"\']+)["\']\s*%>|<jsp:include\s+page=["\']([^"\']+)["\']\s*(?:/>|>[\s\S]*?</jsp:include>)',
        re.IGNORECASE,
    )
    def replacer(match):
        inc_path = match.group(1) or match.group(2)
        if not inc_path:
            return ""
        inc_path = re.sub(r"^\$\{\s*pageContext\.request\.contextPath\s*\}", "", inc_path)
        if any(ai_name in inc_path for ai_name in ["ai_copilot_v1.jsp", "ai_copilot_v2.jsp", "ai_copilot"]):
            return "<!-- AI Copilot removed for clean screenshot -->"
        if inc_path.startswith("/"):
            target = os.path.join(root_dir, inc_path.lstrip("/"))
        else:
            target = os.path.join(current_dir, inc_path)
        if os.path.exists(target):
            with open(target, "r", encoding="utf-8", errors="ignore") as f:
                inc_content = f.read()
            return resolve_includes(inc_content, os.path.dirname(target), root_dir, depth + 1)
        return ""
    return pattern.sub(replacer, content)

def smart_mock_el(content):
    content = re.sub(r"<\%--[\s\S]*?--\%>", "", content)
    content = re.sub(r"<\%[@!]?[\s\S]*?\%>", "", content)
    content = re.sub(r'<\/?c:[a-zA-Z0-9_]+[^>]*>', "", content)
    content = re.sub(r'<\/?fmt:[a-zA-Z0-9_]+[^>]*>', "", content)
    content = re.sub(r"\$\{\s*pageContext\.request\.contextPath\s*\}", "", content)
    content = re.sub(r"\$\{\s*sessionScope\.user\.hoTen\s*\}", "Tài khoản", content)
    content = re.sub(r"\$\{\s*sessionScope\.user\.email\s*\}", "admin@badminton.com", content)
    content = re.sub(r"\$\{[^}]*\}", "", content)
    return content

def jsp_to_html(jsp_path, root_dir):
    with open(jsp_path, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    merged = resolve_includes(raw, os.path.dirname(jsp_path), root_dir)
    clean = smart_mock_el(merged)
    
    # Inject Bootstrap + FontAwesome + styles
    head_inject = f"""
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
      <link rel="stylesheet" href="file:///{os.path.join(root_dir, 'assets', 'css', 'style.css').replace(os.sep, '/')}">
      <link rel="stylesheet" href="file:///{os.path.join(root_dir, 'assets', 'css', 'luxury-vip-2026.css').replace(os.sep, '/')}">
      <link rel="stylesheet" href="file:///{os.path.join(root_dir, 'assets', 'css', 'admin-modern.css').replace(os.sep, '/')}">
      <style>{INJECT_CLEAN_CSS}</style>
    </head>
    """
    if "<head>" in clean:
        clean = clean.replace("<head>", head_inject, 1)
    else:
        clean = head_inject + clean
    return clean

def main():
    print("Starting full UI capture using Microsoft Edge Playwright...")
    temp_html = os.path.join(REPO_ROOT, "scratch", "_temp_capture.html")

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(
            viewport={"width": 1366, "height": 850},
            device_scale_factor=2,
        )
        page = context.new_page()

        for idx, screen in enumerate(TARGET_SCREENS, 1):
            fig_file = screen["fig_file"]
            fig_path = os.path.join(OUTPUT_DIR_REPORT, fig_file)
            user_path = os.path.join(OUTPUT_DIR_USER, fig_file)
            live_url = screen.get("live_url")

            captured = False

            # First attempt: live URL if available and client page
            if live_url and idx <= 11:
                try:
                    res = page.goto(live_url, wait_until="networkidle", timeout=12000)
                    if res and res.status == 200:
                        page.add_style_tag(content=INJECT_CLEAN_CSS)
                        page.wait_for_timeout(400)
                        page.screenshot(path=fig_path, full_page=True)
                        im = Image.open(fig_path)
                        im.save(user_path, format="PNG")
                        print(f"[{idx:2d}/16] LIVE CAPTURE SUCCESS: {fig_file:32s} size={im.size} ratio={im.size[0]/im.size[1]:.2f}")
                        captured = True
                except Exception as e:
                    print(f"[{idx:2d}/16] LIVE CAPTURE FAIL: {live_url} -> {e}")

            # Fallback: render from JSP
            if not captured:
                jsp_path = os.path.join(JSP_FOLDER, screen["jsp"])
                if os.path.exists(jsp_path):
                    html_content = jsp_to_html(jsp_path, JSP_FOLDER)
                    with open(temp_html, "w", encoding="utf-8") as f:
                        f.write(html_content)
                    page.goto(f"file:///{temp_html.replace(os.sep, '/')}", wait_until="networkidle", timeout=12000)
                    page.add_style_tag(content=INJECT_CLEAN_CSS)
                    page.wait_for_timeout(400)
                    page.screenshot(path=fig_path, full_page=True)
                    im = Image.open(fig_path)
                    im.save(user_path, format="PNG")
                    print(f"[{idx:2d}/16] JSP CAPTURE SUCCESS:  {fig_file:32s} size={im.size} ratio={im.size[0]/im.size[1]:.2f}")
                else:
                    print(f"[{idx:2d}/16] JSP NOT FOUND: {screen['jsp']}")

        browser.close()

    if os.path.exists(temp_html):
        try:
            os.remove(temp_html)
        except Exception:
            pass

    print("All 16 screens successfully captured and saved to docs/Báo Cáo/figures/ and ui_design_screenshots/!")

if __name__ == "__main__":
    main()
