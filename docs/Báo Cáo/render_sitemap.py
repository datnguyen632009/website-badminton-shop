# -*- coding: utf-8 -*-
"""Render a crisp high-DPI Sitemap diagram for Website Badminton Shop."""

import os
from PIL import Image, ImageDraw, ImageFont

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PNG = os.path.join(_SCRIPT_DIR, "sitemap_badminton_shop.png")


def load_font(size, bold=False):
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\tahomabd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\tahoma.ttf"]
    )
    for path in candidates:
        if os.path.isfile(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_round_box(draw, xy, fill, outline, radius=16, width=3, title=None, lines=None,
                   title_font=None, body_font=None, title_color=(255, 255, 255),
                   body_color=(30, 41, 59), header_h=None):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)
    if header_h and title:
        draw.rounded_rectangle([x1, y1, x2, y1 + header_h], radius=radius, fill=outline, outline=outline, width=1)
        draw.rectangle([x1, y1 + header_h - radius, x2, y1 + header_h], fill=outline)
        tb = draw.textbbox((0, 0), title, font=title_font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        draw.text((x1 + (x2 - x1 - tw) // 2, y1 + (header_h - th) // 2 - 2), title, font=title_font, fill=title_color)
        y_curr = y1 + header_h + 18
    else:
        y_curr = y1 + 18
        if title:
            tb = draw.textbbox((0, 0), title, font=title_font)
            tw, th = tb[2] - tb[0], tb[3] - tb[1]
            draw.text((x1 + (x2 - x1 - tw) // 2, y_curr), title, font=title_font, fill=title_color)
            y_curr += th + 12

    if lines:
        for text, is_sub in lines:
            col = (71, 85, 105) if is_sub else body_color
            draw.text((x1 + 22, y_curr), text, font=body_font, fill=col)
            bb = draw.textbbox((0, 0), text, font=body_font)
            y_curr += (bb[3] - bb[1]) + (10 if is_sub else 12)


def draw_orth_connector(draw, x1, y1, x2, y2, mid_y=None, color=(100, 116, 139), width=4):
    if mid_y is None:
        mid_y = (y1 + y2) // 2
    draw.line([(x1, y1), (x1, mid_y), (x2, mid_y), (x2, y2)], fill=color, width=width)
    draw.polygon([(x2, y2), (x2 - 8, y2 - 14), (x2 + 8, y2 - 14)], fill=color)


def main():
    W, H = 3200, 1820
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    f_title = load_font(44, bold=True)
    f_sub = load_font(26, bold=False)
    f_root = load_font(32, bold=True)
    f_root_sub = load_font(22, bold=False)
    f_col_hdr = load_font(26, bold=True)
    f_card_hdr = load_font(23, bold=True)
    f_card_body = load_font(20, bold=False)

    # Top Title Banner
    title = "SƠ ĐỒ MÀN HÌNH HỆ THỐNG (SITEMAP) - WEBSITE BADMINTON SHOP"
    tb = draw.textbbox((0, 0), title, font=f_title)
    draw.text(((W - (tb[2] - tb[0])) // 2, 34), title, font=f_title, fill=(15, 23, 42))
    sub = "Kiến trúc điều hướng Java Web MVC (v1 / v2) - 64 Servlets, 143 JSP Views & 3 Vai trò (Guest / Customer / Admin-Technician)"
    sb = draw.textbbox((0, 0), sub, font=f_sub)
    draw.text(((W - (sb[2] - sb[0])) // 2, 92), sub, font=f_sub, fill=(71, 85, 105))

    # Root Node
    root_box = (1100, 150, 2100, 285)
    draw.rounded_rectangle(root_box, radius=20, fill=(30, 58, 138), outline=(23, 37, 84), width=4)
    rt = "TRANG CHỦ HỆ THỐNG (/home, /)"
    rtb = draw.textbbox((0, 0), rt, font=f_root)
    draw.text((1600 - (rtb[2] - rtb[0]) // 2, 174), rt, font=f_root, fill=(255, 255, 255))
    rs = "Banner CMS | 100 Vợt thực chiến | Chuyển giao diện v1/v2 | AI Copilot 24/7"
    rsb = draw.textbbox((0, 0), rs, font=f_root_sub)
    draw.text((1600 - (rsb[2] - rsb[0]) // 2, 224), rs, font=f_root_sub, fill=(219, 234, 254))

    # Horizontal distribution bus
    columns = [
        {
            "x1": 60, "x2": 780,
            "hdr_bg": (2, 132, 199), "hdr_border": (3, 105, 161), "card_bg": (240, 249, 255),
            "title": "1. KHÁM PHÁ & TƯ VẤN (GUEST)",
            "cards": [
                ("Danh sách & Tìm kiếm Vợt", [
                    ("• /products: Lọc 5 hãng, 3U/4U, tầm giá", False),
                    ("• /search: Tìm kiếm theo từ khóa & đặc tính", False),
                    ("• Phân trang OFFSET/FETCH, OUTER APPLY", True),
                ], 145),
                ("Chi tiết & So sánh Vợt", [
                    ("• /product/detail: Thông số Carbon, ảnh HD", False),
                    ("• /compare: So sánh tối đa 4 cây vợt", False),
                    ("• /review: Xem đánh giá thực tế 1-5 sao", True),
                ], 145),
                ("Trợ lý AI Copilot & Tra cứu", [
                    ("• /api/ai-copilot: Tư vấn vợt (30 req/60s)", False),
                    ("• /warranty/lookup: Tra cứu BH Laser", False),
                    ("• /invoice/lookup: Tra cứu Hóa đơn FRS", True),
                ], 145),
                ("Tin tức, Chính sách & CSKH", [
                    ("• /news: Tin tức cầu lông & hướng dẫn", False),
                    ("• /info (/about, /warranty-policy)", False),
                    ("• /contact, /newsletter: Liên hệ hỗ trợ", True),
                ], 145),
            ],
        },
        {
            "x1": 830, "x2": 1550,
            "hdr_bg": (13, 148, 136), "hdr_border": (15, 118, 110), "card_bg": (240, 253, 250),
            "title": "2. TÀI KHOẢN & KHÁCH HÀNG",
            "cards": [
                ("Xác thực & Bảo mật", [
                    ("• /login: Đăng nhập, khóa Brute-force", False),
                    ("• /register: Kiểm tra >= 18 tuổi, MST", False),
                    ("• /forgot-password & /reset-password", True),
                ], 145),
                ("Hồ sơ & Trung tâm Khách hàng", [
                    ("• /customer/dashboard: Chi tiêu 360 & VIP", False),
                    ("• /profile/{username}: Avatar 20MB, 34 tỉnh/thành", False),
                    ("• /change-password, /notifications", True),
                ], 145),
                ("Yêu thích & Đánh giá Sản phẩm", [
                    ("• /wishlist, /wishlists: Danh sách lưu vợt", False),
                    ("• /review: Gửi đánh giá (lọc XSS, đã mua)", False),
                    ("• Tự đồng bộ thông báo chuông 2 chiều", True),
                ], 145),
                ("Đặt lịch Căng cước & Bảo hành", [
                    ("• /stringing/booking: Chọn dây, kg/lbs, nút", False),
                    ("• /warranty/claim: Gửi yêu cầu giám định", False),
                    ("• Theo dõi tiến độ máy đan thời gian thực", True),
                ], 145),
            ],
        },
        {
            "x1": 1600, "x2": 2320,
            "hdr_bg": (217, 119, 6), "hdr_border": (180, 83, 9), "card_bg": (255, 251, 235),
            "title": "3. MUA HÀNG, VIETQR & HÓA ĐƠN",
            "cards": [
                ("Giỏ hàng 1-1 & Mua lại", [
                    ("• /cart: Thêm, cập nhật, xóa sản phẩm", False),
                    ("• /cart/reorder: Đặt lại nhanh từ đơn cũ", False),
                    ("• Áp dụng Voucher / Flash Sale tức thì", True),
                ], 145),
                ("Thanh toán ACID Transaction", [
                    ("• /checkout: Khóa tồn kho, trừ Voucher", False),
                    ("• Chống gửi trùng Idempotency Token", False),
                    ("• Chọn COD hoặc Chuyển khoản VietQR", True),
                ], 145),
                ("Cổng Công nợ & Giao dịch VietQR", [
                    ("• /customer/debt: Sinh mã QR NAPAS 24/7", False),
                    ("• TT đơn hàng & phiếu công nợ căng cước", False),
                    ("• /payment-history: Lịch sử giao dịch", True),
                ], 145),
                ("Đơn hàng & Hóa đơn .DOCX", [
                    ("• /order-history & /order-detail", False),
                    ("• Tự hủy đơn chờ -> tự hoàn kho/Voucher", False),
                    ("• /order/invoice & /order/invoice/docx", True),
                ], 145),
            ],
        },
        {
            "x1": 2370, "x2": 3140,
            "hdr_bg": (185, 28, 28), "hdr_border": (153, 27, 27), "card_bg": (254, 242, 242),
            "title": "4. KỸ THUẬT & QUẢN TRỊ (ADMIN)",
            "cards": [
                ("Bàn làm việc Kỹ thuật viên", [
                    ("• /technician (/technician/workbench)", False),
                    ("• Tiếp nhận phiếu đan -> Lên máy -> Trả vợt", False),
                    ("• Phân quyền isTechnicianOrAdmin()", True),
                ], 145),
                ("Cockpit & Tài chính PnL", [
                    ("• /admin/dashboard (v1/v2) & /admin/cockpit", False),
                    ("• /admin/financial-pnl: Doanh thu & Lãi gộp", False),
                    ("• /admin/shifts, /admin/export", True),
                ], 145),
                ("Kho vận, Sản phẩm & Đơn hàng", [
                    ("• /admin/categories & /admin/products", False),
                    ("• /admin/suppliers, /admin/goods-receipts", False),
                    ("• /admin/orders, /admin/payments, /admin/inventory", True),
                ], 145),
                ("KTV Admin, Người dùng & Bảo mật", [
                    ("• /admin/stringing & /admin/warranty", False),
                    ("• /admin/users, /admin/discounts, /admin/rewards", False),
                    ("• /admin/banners, /news, /reviews, /contacts, /logs", True),
                ], 145),
            ],
        },
    ]

    bus_y = 335
    draw.line([(1600, 285), (1600, bus_y)], fill=(71, 85, 105), width=5)
    centers = [(c["x1"] + c["x2"]) // 2 for c in columns]
    draw.line([(centers[0], bus_y), (centers[-1], bus_y)], fill=(71, 85, 105), width=5)

    for col in columns:
        cx = (col["x1"] + col["x2"]) // 2
        draw_orth_connector(draw, cx, bus_y, cx, 395, mid_y=bus_y, color=(71, 85, 105), width=5)

        # Column Header
        hdr_box = (col["x1"], 395, col["x2"], 470)
        draw.rounded_rectangle(hdr_box, radius=14, fill=col["hdr_bg"], outline=col["hdr_border"], width=3)
        tb = draw.textbbox((0, 0), col["title"], font=f_col_hdr)
        draw.text((cx - (tb[2] - tb[0]) // 2, 417), col["title"], font=f_col_hdr, fill=(255, 255, 255))

        # Spine along left margin connecting stacked cards cleanly to the 4th card midpoint
        spine_x = col["x1"] + 24
        card_top = 510
        draw.line([(cx, 470), (cx, 492), (spine_x, 492), (spine_x, 1382)], fill=col["hdr_bg"], width=4)

        for card_title, lines, card_h in col["cards"]:
            c_x1 = col["x1"] + 54
            c_x2 = col["x2"]
            c_y1 = card_top
            c_y2 = card_top + card_h + 75

            mid_card_y = (c_y1 + c_y2) // 2
            draw.line([(spine_x, mid_card_y), (c_x1, mid_card_y)], fill=col["hdr_bg"], width=4)
            draw.polygon([(c_x1, mid_card_y), (c_x1 - 12, mid_card_y - 8), (c_x1 - 12, mid_card_y + 8)], fill=col["hdr_bg"])

            draw_round_box(
                draw,
                (c_x1, c_y1, c_x2, c_y2),
                fill=col["card_bg"],
                outline=col["hdr_bg"],
                radius=14,
                width=3,
                title=card_title,
                lines=lines,
                title_font=f_card_hdr,
                body_font=f_card_body,
                header_h=46,
            )
            card_top = c_y2 + 34

    # Bottom Cross-Cutting Security Bar
    sec_box = (60, 1555, 3140, 1755)
    draw.rounded_rectangle(sec_box, radius=18, fill=(241, 245, 249), outline=(51, 65, 85), width=3)
    sec_hdr = "TẦNG BẢO VỆ & ĐIỀU PHỐI TOÀN TUYẾN (9 SERVLET FILTERS & CHẾ ĐỘ v1 / v2)"
    shb = draw.textbbox((0, 0), sec_hdr, font=f_col_hdr)
    draw.text((1600 - (shb[2] - shb[0]) // 2, 1582), sec_hdr, font=f_col_hdr, fill=(15, 23, 42))

    sec_line1 = "EncodingFilter (UTF-8) -> RequestTracingFilter -> SecurityFilter -> RateLimitFilter -> XSSFilter (XSSRequestWrapper)"
    sec_line2 = "-> CSRFFilter (CSRFToken) -> AuthFilter (RBAC Admin / Customer / Technician) -> VersionRoutingFilter (/switch-version v1/v2)"
    s1b = draw.textbbox((0, 0), sec_line1, font=f_sub)
    s2b = draw.textbbox((0, 0), sec_line2, font=f_sub)
    draw.text((1600 - (s1b[2] - s1b[0]) // 2, 1638), sec_line1, font=f_sub, fill=(30, 41, 59))
    draw.text((1600 - (s2b[2] - s2b[0]) // 2, 1686), sec_line2, font=f_sub, fill=(30, 41, 59))

    img.save(OUT_PNG, dpi=(300, 300))
    print(f"SAVED SITEMAP: {OUT_PNG} ({os.path.getsize(OUT_PNG):,} bytes)")


if __name__ == "__main__":
    main()
