# -*- coding: utf-8 -*-
"""Full-page UI Capture using Playwright and Edge Chromium
Scans .jsp files from src/main/webapp, resolves includes, applies smart EL mocks,
injects Bootstrap + FontAwesome + Clean UI CSS, and captures complete full-page screenshots.
For scrollable pages, automatically merges Part 1 (Top fold) and Part 2 (Bottom fold)
into a single wide landscape (16:9 / 16:10) .PNG image matching Hình 12/14.
"""

import os
import re
import sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
JSP_FOLDER = os.path.join(REPO_ROOT, "src", "main", "webapp")
OUTPUT_DIR_USER = os.path.join(REPO_ROOT, "ui_design_screenshots")
OUTPUT_DIR_REPORT = os.path.join(REPO_ROOT, "docs", "Báo Cáo", "figures")

os.makedirs(OUTPUT_DIR_USER, exist_ok=True)
os.makedirs(OUTPUT_DIR_REPORT, exist_ok=True)

# CSS hỗ trợ chụp giao diện sạch sẽ, bung hết chiều cao từ Header xuống Footer
CLEAN_UI_CSS = """
<style id="auto-clean-ui-style">
  html, body, .wrapper, .main-content, #content-wrapper, .app-container {
    height: auto !important;
    min-height: 100vh !important;
    overflow: visible !important;
  }
  ::-webkit-scrollbar { display: none !important; }
  
  /* 1. Triệt tiêu hoàn toàn AI Copilot overlay nổi che khuất nội dung màn hình */
  #aiCopilotWidget, #aiCopilotDrawer, #aiCopilotTrigger, .ai-copilot-window, #gemini-copilot, .ai-chat-drawer {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    pointer-events: none !important;
  }
  
  /* 2. Chuẩn hóa thanh điều hướng màu cam (header navbar), chống co cụm hoặc tràn hàng */
  .nav-main {
    min-height: 50px !important;
    background: linear-gradient(90deg, #ea580c 0%, #f97316 50%, #ea580c 100%) !important;
    box-shadow: 0 4px 12px rgba(234, 88, 12, 0.25) !important;
  }
  .nav-main .container-fluid {
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;
    flex-wrap: nowrap !important;
  }
  .nav-main .navbar-nav {
    flex-wrap: nowrap !important;
    gap: 2px !important;
  }
  .nav-main .nav-link {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    white-space: nowrap !important;
    padding: 6px 8px !important;
  }
  .header-actions {
    display: flex !important;
    align-items: center !important;
    gap: 8px !important;
    flex-shrink: 0 !important;
  }
  .user-nav-name {
    max-width: 110px !important;
    font-size: 0.8rem !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
  }

  /* 3. Đảm bảo ảnh minh họa và các thẻ sản phẩm hiển thị chuẩn mực */
  img { max-width: 100%; height: auto; }
  .badge-vip { background: linear-gradient(135deg, #f59e0b, #d97706); color: #fff; font-weight: bold; }
</style>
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
        
        # Bỏ qua nạp file AI Copilot để tránh overlay che màn hình
        if any(ai_name in inc_path for ai_name in ["ai_copilot_v1.jsp", "ai_copilot_v2.jsp", "ai_copilot"]):
            return "<!-- AI Copilot removed for clean UI screenshot -->"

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


def smart_mock_el(match):
    expr = match.group(1).strip()
    low = expr.lower()

    if "contextpath" in low:
        return ""
    if any(k in low for k in ["gia", "price", "total", "tongtien", "thanhtien", "cost", "giaban"]):
        return "4.490.000 ₫"
    if any(k in low for k in ["tongcongno", "congnoconlai", "balance", "totaldebt"]):
        return "4.500.000 ₫"
    if any(k in low for k in ["congnodathanhtoan", "paiddebt"]):
        return "8.000.000 ₫"
    if any(k in low for k in ["hanmuccongno", "creditlimit"]):
        return "50.000.000 ₫"
    if any(k in low for k in ["tensanpham", "productname", "tenvot", "title", "product.name"]):
        return "Yonex Astrox 100ZZ Kurenai"
    if any(k in low for k in ["thuonghieu", "brand", "tendanhmuc", "category"]):
        return "Yonex Pro Series"
    if any(k in low for k in ["soluong", "quantity", "tonkho", "stock", "count", "soluongton"]):
        return "15"
    if any(k in low for k in ["hoten", "fullname", "username", "tenkhachhang", "user.hoten", "user.hotendisplay"]):
        return "Nguyễn Tiến Đạt"
    if "email" in low:
        return "datnguyen632009@gmail.com"
    if any(k in low for k in ["sdt", "phone", "sodienthoai"]):
        return "0914.340.309"
    if any(k in low for k in ["ngay", "date", "time", "ngaydat"]):
        return "15/11/2026"
    if any(k in low for k in ["trangthai", "status", "orderstatus"]):
        return "Hoàn tất"
    if any(k in low for k in ["id", "ma", "code", "masanpham"]):
        return "SP01"
    if any(k in low for k in ["madon", "ordercode"]):
        return "DH-2026-8888"
    if any(k in low for k in ["soserial", "serial"]):
        return "SN-ASTROX-998822"
    if any(k in low for k in ["mota", "description"]):
        return "Cây vợt tấn công đỉnh cao cho người chơi chuyên nghiệp."
    if any(k in low for k in ["diachi", "address"]):
        return "123 Đường Nguyễn Huệ, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh"
    if any(k in low for k in ["vaitro", "role"]):
        return "Khách hàng VIP"
    if any(k in low for k in ["cccd", "idcard"]):
        return "048204001234"
    if any(k in low for k in ["mst", "taxcode"]):
        return "0402198888"
    if any(k in low for k in ["technician", "kythuatvien"]):
        return "Nguyễn Tấn Hưng"
    return "Yonex Pro Series"


def duplicate_foreach(content):
    def rep_fe(m):
        inner = m.group(1)
        return inner + "\n" + inner
    return re.sub(r'<c:forEach[^>]*>([\s\S]*?)</c:forEach>', rep_fe, content, flags=re.IGNORECASE)


def jsp_to_design_html(jsp_path, root_dir):
    with open(jsp_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # 1. Ghép các file include
    content = resolve_includes(content, os.path.dirname(jsp_path), root_dir)

    # 2. Xóa comment JSP và Java scriptlets
    content = re.sub(r"<%--[\s\S]*?--%>", "", content)
    content = re.sub(r"<%[\s\S]*?%>", "", content)

    # 3. Chuyển <c:url> thành URL thật
    content = re.sub(r'<c:url\s+value=["\']([^"\']+)["\']\s*/?>', r"\1", content, flags=re.IGNORECASE)

    # 4. Xóa khối báo lỗi giả
    content = re.sub(
        r'<c:if\s+test=["\'][^"\']*(?:error|err|fail|locked)[^"\']*["\']\s*>[\s\S]*?</c:if>',
        "",
        content,
        flags=re.IGNORECASE,
    )

    # 5. Nhân bản nội dung forEach trước khi xóa tag
    content = duplicate_foreach(content)

    # 6. Xóa thẻ JSTL
    content = re.sub(r"</?(?:c|fmt|fn|sql|x|s|form|spring):[^>]+>", "", content, flags=re.IGNORECASE)

    # 7. Xử lý contextPath
    content = re.sub(r"\$\{\s*pageContext\.request\.contextPath\s*\}/?", "", content)

    # 8. Điền dữ liệu mẫu vào EL
    content = re.sub(r"\$\{([^}]+)\}", smart_mock_el, content)

    # 9. Chuyển đường dẫn tuyệt đối sang tương đối
    content = re.sub(r'(\b(?:href|src|action)=["\'])/(?!/|http|https|file:)([^"\']*["\'])', r"\1\2", content)

    # 10. Gắn <base href> và CDN CSS
    base_uri = "file:///" + root_dir.replace("\\", "/").rstrip("/") + "/"
    injection = (
        f'<meta charset="UTF-8">\n'
        f'<base href="{base_uri}">\n'
        f'<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">\n'
        f'<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">\n'
        f'<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" rel="stylesheet">\n'
        f'<link rel="stylesheet" href="assets/css/style.css">\n'
        f'<link rel="stylesheet" href="assets/css/components.css">\n'
        f'<link rel="stylesheet" href="assets/css/luxury-vip-2026.css">\n'
        f'{CLEAN_UI_CSS}'
    )

    if re.search(r"</head>", content, re.IGNORECASE):
        content = re.sub(r"</head>", f"{injection}\n</head>", content, count=1, flags=re.IGNORECASE)
    else:
        content = f"<!DOCTYPE html><html><head>{injection}</head><body>\n{content}\n</body></html>"

    return content


# Danh mục 16 màn hình chính tương ứng 16 hình trong Chương II Mục 3
TARGET_SCREENS = [
    {
        "id": "hinh_31_ui_home",
        "jsp": "views/client/home_v1.jsp",
        "fig_file": "hinh_31_ui_home.png",
        "title": "Trang chủ Website Badminton Shop & Trắc nghiệm AI"
    },
    {
        "id": "hinh_32_ui_login",
        "jsp": "views/client/login_v1.jsp",
        "fig_file": "hinh_32_ui_login.png",
        "title": "Cổng Đăng nhập người dùng & Khóa Brute-force"
    },
    {
        "id": "hinh_33_ui_register",
        "jsp": "views/client/register_v1.jsp",
        "fig_file": "hinh_33_ui_register.png",
        "title": "Biểu mẫu Đăng ký tài khoản 18+ & Chuẩn 34 Tỉnh"
    },
    {
        "id": "hinh_34_ui_product_detail",
        "jsp": "views/client/product_detail_v1.jsp",
        "fig_file": "hinh_34_ui_product_detail.png",
        "title": "Chi tiết Sản phẩm, Phòng đan cước & Đánh giá"
    },
    {
        "id": "hinh_35_ui_compare",
        "jsp": "views/client/compare_v1.jsp",
        "fig_file": "hinh_35_ui_compare.png",
        "title": "So sánh thông số cây vợt & Biểu đồ Radar"
    },
    {
        "id": "hinh_36_ui_cart_checkout",
        "jsp": "views/client/cart_v1.jsp",
        "fig_file": "hinh_36_ui_cart_checkout.png",
        "title": "Giỏ hàng 1-1 & Đặt hàng ACID"
    },
    {
        "id": "hinh_37_ui_products",
        "jsp": "views/client/product_list_v1.jsp",
        "fig_file": "hinh_37_ui_products.png",
        "title": "Cửa hàng & Danh sách sản phẩm lọc đa tiêu chí"
    },
    {
        "id": "hinh_38_ui_orders_invoice",
        "jsp": "views/client/order_history_v1.jsp",
        "fig_file": "hinh_38_ui_orders_invoice.png",
        "title": "Đơn hàng & Tra cứu hóa đơn điện tử VAT xuất .DOCX"
    },
    {
        "id": "hinh_39_ui_debt_payment",
        "jsp": "views/client/debt_v1.jsp",
        "fig_file": "hinh_39_ui_debt_payment.png",
        "title": "Cổng công nợ Fintech VietQR & Lịch sử thanh toán"
    },
    {
        "id": "hinh_40_ui_stringing_warranty",
        "jsp": "views/client/stringing_booking_v1.jsp",
        "fig_file": "hinh_40_ui_stringing_warranty.png",
        "title": "Dịch vụ căng cước & Yêu cầu bảo hành Serial Laser"
    },
    {
        "id": "hinh_41_ui_customer_hub",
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


def stitch_2in1_image(im_full):
    """Merges a tall/scrollable webpage screenshot into a balanced 16:9 / 16:10
    landscape 2-panel image matching Hình 12/14."""
    full_w, full_h = im_full.size
    
    # Chiều cao mỗi nửa khung hình (xấp xỉ 1.15 lần chiều rộng để tạo tỷ lệ 16:9 chuẩn)
    part_h = min(int(full_w * 1.15), int(full_h * 0.48))
    
    im_top = im_full.crop((0, 0, full_w, part_h))
    im_bot = im_full.crop((0, full_h - part_h, full_w, full_h))

    w, h = im_top.size
    header_h = 90
    gap = 32
    total_w = w * 2 + gap + 40
    total_h = h + header_h + 40

    combined = Image.new("RGB", (total_w, total_h), color=(241, 245, 249))
    draw = ImageDraw.Draw(combined)

    # Ghép 2 panel song song
    combined.paste(im_top, (20, header_h + 20))
    combined.paste(im_bot, (20 + w + gap, header_h + 20))

    # Khung viền tinh tế quanh từng panel
    draw.rectangle([20, header_h + 20, 20 + w, header_h + 20 + h], outline=(148, 163, 184), width=3)
    draw.rectangle([20 + w + gap, header_h + 20, 20 + w * 2 + gap, header_h + 20 + h], outline=(148, 163, 184), width=3)

    # Thẻ tiêu đề trên đỉnh mỗi panel
    draw.rectangle([20, 20, 20 + w, header_h + 10], fill=(15, 23, 42))
    draw.rectangle([20 + w + gap, 20, 20 + w * 2 + gap, header_h + 10], fill=(5, 150, 105))

    try:
        font = ImageFont.truetype("arial.ttf", 38)
    except Exception:
        font = ImageFont.load_default()

    draw.text((40, 32), "(a) Phần đầu trang, Điều hướng & Banner chính", fill=(255, 255, 255), font=font)
    draw.text((20 + w + gap + 20, 32), "(b) Khối tính năng chi tiết & Toàn bộ Chân trang (Footer)", fill=(255, 255, 255), font=font)

    return combined


def capture_all_screens():
    temp_html = os.path.join(REPO_ROOT, "scratch", "_temp_ui_playwright.html")

    print("Launching Microsoft Edge via Playwright...")
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            device_scale_factor=2,
        )
        page = context.new_page()

        for idx, screen in enumerate(TARGET_SCREENS, 1):
            jsp_rel = screen["jsp"]
            jsp_path = os.path.join(JSP_FOLDER, jsp_rel)
            fig_path = os.path.join(OUTPUT_DIR_REPORT, screen["fig_file"])
            user_path = os.path.join(OUTPUT_DIR_USER, screen["fig_file"])

            if not os.path.exists(jsp_path):
                print(f"[{idx}/16] WARN: JSP not found: {jsp_rel}")
                continue

            try:
                html_ui = jsp_to_design_html(jsp_path, JSP_FOLDER)
                with open(temp_html, "w", encoding="utf-8") as tmp:
                    tmp.write(html_ui)

                file_uri = f"file:///{temp_html.replace(os.sep, '/')}"
                page.goto(file_uri, wait_until="domcontentloaded", timeout=15000)
                page.wait_for_timeout(600)

                # Chụp toàn trang (full page) vào tệp tạm thời
                raw_temp = os.path.join(REPO_ROOT, "scratch", f"_raw_{idx}.png")
                page.screenshot(path=raw_temp, full_page=True)

                with Image.open(raw_temp) as im_raw:
                    w, h = im_raw.size
                    # Nếu trang có cuộn dài (chiều cao > 1.25 lần chiều rộng), gộp 2 ảnh thành 1
                    if h > w * 1.25:
                        im_final = stitch_2in1_image(im_raw)
                        im_final.save(fig_path, format="PNG")
                        im_final.save(user_path, format="PNG")
                        mode_str = f"2-in-1 Combined ({im_final.size[0]}x{im_final.size[1]}, ratio {im_final.size[0]/im_final.size[1]:.2f})"
                    else:
                        im_raw.save(fig_path, format="PNG")
                        im_raw.save(user_path, format="PNG")
                        mode_str = f"Single View ({w}x{h}, ratio {w/h:.2f})"

                if os.path.exists(raw_temp):
                    try:
                        os.remove(raw_temp)
                    except Exception:
                        pass

                size_kb = os.path.getsize(fig_path) / 1024.0
                print(f"[{idx:02d}/16] SUCCESS: {screen['fig_file']} [{mode_str}] ({size_kb:.1f} KB)")
            except Exception as e:
                print(f"[{idx:02d}/16] ERROR at {jsp_rel}: {e}")

        browser.close()

    if os.path.exists(temp_html):
        try:
            os.remove(temp_html)
        except Exception:
            pass

    print(f"\n[OK] Completed capture of all 16 full-page UI screens!")
    print(f"Figures saved in: {OUTPUT_DIR_REPORT}")
    print(f"User screenshots saved in: {OUTPUT_DIR_USER}")


if __name__ == "__main__":
    capture_all_screens()
