# -*- coding: utf-8 -*-
"""
render_full_wireframes.py
Tạo bản vẽ Wireframe phác thảo giao diện FULL từ Header đến Footer
Chuẩn phong cách Wireframe UX (Hộp X chéo, Navbar, Search, Cards, Bảng, Nút bấm, Footer đầy đủ)
Khớp 100% hình mẫu tham khảo (Hình 17: Giao diện trang chủ) và mã nguồn JSP thực tế của Badminton Shop.
Tạo đầy đủ 13 file wireframe cho Bài 5 Lab4.docx.
"""

import os
import pathlib
import subprocess
import tempfile

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT_DIR = os.path.abspath("docs/LAB4/wireframes")
os.makedirs(OUT_DIR, exist_ok=True)


import time

def render_html(html_str, out_png, width=1200, height=1600):
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        html_path = os.path.join(tmpdir, "page.html")
        user_data = os.path.join(tmpdir, "profile")
        os.makedirs(user_data, exist_ok=True)
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_str)
        file_uri = pathlib.Path(html_path).as_uri()
        abs_png = os.path.abspath(out_png)
        if os.path.isfile(abs_png):
            try:
                os.remove(abs_png)
            except Exception:
                pass
        cmd = [
            EDGE_EXE,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--hide-scrollbars",
            f"--user-data-dir={user_data}",
            f"--window-size={width},{height}",
            "--force-device-scale-factor=1.5",
            f"--screenshot={abs_png}",
            file_uri,
        ]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(60):
            time.sleep(0.5)
            if os.path.isfile(abs_png) and os.path.getsize(abs_png) > 10000:
                break
            if proc.poll() is not None:
                break
        try:
            proc.kill()
        except Exception:
            pass
        if not os.path.isfile(abs_png) or os.path.getsize(abs_png) < 10000:
            raise RuntimeError(f"Edge screenshot failed to generate: {out_png}")


WF_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
    background: #e2e8f0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    color: #1e293b;
    padding: 24px;
    display: flex;
    justify-content: center;
}
.wf-page {
    width: 1100px;
    background: #ffffff;
    border: 2px solid #475569;
    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    display: flex;
    flex-direction: column;
}
/* Header Topbar */
.wf-topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 14px 28px;
    border-bottom: 1.5px solid #64748b;
    background: #ffffff;
}
.wf-logo {
    width: 140px;
    height: 42px;
    border: 1.5px solid #334155;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 15px;
    letter-spacing: 0.5px;
    background: #f8fafc;
}
.wf-search {
    width: 480px;
    height: 38px;
    border: 1.5px solid #64748b;
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 16px;
    font-size: 13px;
    color: #64748b;
    background: #ffffff;
}
.wf-auth-links {
    display: flex;
    align-items: center;
    gap: 16px;
    font-size: 13px;
    font-weight: 600;
    color: #334155;
}
.wf-cart-icon {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 13px;
    font-weight: 700;
    border: 1.5px solid #64748b;
    padding: 6px 14px;
    border-radius: 6px;
    background: #f8fafc;
}
/* Navbar */
.wf-nav {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 28px;
    padding: 12px 28px;
    border-bottom: 2px solid #334155;
    background: #ffffff;
    font-size: 13.5px;
    font-weight: 700;
    color: #1e293b;
}
.wf-nav-item {
    cursor: pointer;
    padding: 4px 8px;
}
.wf-nav-item.active {
    border-bottom: 2px solid #0f172a;
}
/* Image Box with X */
.wf-x-box {
    position: relative;
    border: 1.5px solid #64748b;
    background: #f8fafc;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
}
.wf-x-box svg {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
}
.wf-x-label {
    position: relative;
    z-index: 2;
    background: rgba(255, 255, 255, 0.92);
    border: 1px solid #94a3b8;
    padding: 4px 10px;
    border-radius: 4px;
    font-size: 11.5px;
    font-weight: 700;
    color: #334155;
    text-align: center;
}
/* Typography & Sections */
.wf-sec-title {
    font-size: 16px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 14px;
    color: #0f172a;
    border-bottom: 1.5px solid #0f172a;
    padding-bottom: 4px;
    display: inline-block;
}
.wf-text-line {
    height: 10px;
    background: #cbd5e1;
    border-radius: 4px;
    margin-bottom: 8px;
}
.wf-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 8px 18px;
    border: 1.5px solid #334155;
    border-radius: 4px;
    font-size: 12px;
    font-weight: 700;
    background: #e2e8f0;
    color: #0f172a;
    text-transform: uppercase;
}
.wf-btn-dark {
    background: #0f172a;
    color: #ffffff;
    border-color: #0f172a;
}
/* Product Cards */
.wf-card-grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}
.wf-card-grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
}
.wf-pcard {
    border: 1.5px solid #64748b;
    border-radius: 6px;
    padding: 12px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    gap: 8px;
}
.wf-pcard-title {
    font-size: 13px;
    font-weight: 700;
    color: #0f172a;
}
.wf-pcard-price {
    font-size: 13.5px;
    font-weight: 800;
    color: #b91c1c;
}
/* Tables */
.wf-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12.5px;
}
.wf-table th {
    background: #e2e8f0;
    border: 1.5px solid #64748b;
    padding: 8px 10px;
    text-align: left;
    font-weight: 700;
}
.wf-table td {
    border: 1px solid #94a3b8;
    padding: 8px 10px;
    vertical-align: middle;
}
/* Footer */
.wf-footer {
    background: #f1f5f9;
    border-top: 2px solid #475569;
    padding: 24px 28px 16px 28px;
    margin-top: auto;
}
.wf-footer-cols {
    display: grid;
    grid-template-columns: 1.6fr 1fr 1fr 1fr;
    gap: 24px;
    margin-bottom: 20px;
}
.wf-footer-brand {
    font-size: 14px;
    font-weight: 800;
    margin-bottom: 8px;
    color: #0f172a;
}
.wf-footer-text {
    font-size: 11.5px;
    line-height: 1.5;
    color: #475569;
}
.wf-footer-heading {
    font-size: 12.5px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 10px;
    color: #1e293b;
}
.wf-footer-link {
    font-size: 11.5px;
    color: #475569;
    margin-bottom: 6px;
}
.wf-footer-bottom {
    border-top: 1px solid #cbd5e1;
    padding-top: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 11.5px;
    color: #64748b;
}
.wf-socials {
    display: flex;
    gap: 12px;
    font-weight: 700;
}
"""


def svg_x_bg(label=""):
    lbl_html = f'<div class="wf-x-label">{label}</div>' if label else ""
    return f"""
    <svg viewBox="0 0 100 100" preserveAspectRatio="none">
        <line x1="0" y1="0" x2="100" y2="100" stroke="#94a3b8" stroke-width="0.8"/>
        <line x1="0" y1="100" x2="100" y2="0" stroke="#94a3b8" stroke-width="0.8"/>
    </svg>
    {lbl_html}
    """


def make_client_header(active_nav="Trang chủ"):
    navs = ["Trang chủ", "Giới thiệu", "Cửa hàng", "So sánh vợt", "Đặt lịch Căng cước", "Liên hệ"]
    nav_html = "".join(f'<div class="wf-nav-item {"active" if n == active_nav else ""}">{n}</div>' for n in navs)
    return f"""
    <div class="wf-topbar">
        <div class="wf-logo">🏸 SMASH VIP</div>
        <div class="wf-search">
            <span>Tìm kiếm vợt Yonex, Victor, cước đan...</span>
            <span>🔍</span>
        </div>
        <div class="wf-auth-links">
            <span>Đăng nhập</span>
            <span>|</span>
            <span>Đăng ký</span>
            <div class="wf-cart-icon">🛒 Giỏ hàng (2)</div>
        </div>
    </div>
    <div class="wf-nav">
        {nav_html}
    </div>
    """


def make_client_footer():
    return """
    <div class="wf-footer">
        <div class="wf-footer-cols">
            <div>
                <div class="wf-footer-brand">🏸 SMASH VIP 2026 - BADMINTON SHOP</div>
                <div class="wf-footer-text">
                    Hệ thống bán lẻ vợt cầu lông chính hãng hàng đầu Việt Nam. Đại lý ủy quyền Yonex, Victor, Li-Ning, Mizuno.
                    Dịch vụ căng cước máy điện tử chuẩn BWF với bảo hành Laser cán vợt.
                </div>
            </div>
            <div>
                <div class="wf-footer-heading">VỀ CHÚNG TÔI</div>
                <div class="wf-footer-link">Giới thiệu hệ thống</div>
                <div class="wf-footer-link">Quy trình căng cước</div>
                <div class="wf-footer-link">Bảo hành Serial Laser</div>
                <div class="wf-footer-link">Chính sách đổi trả</div>
            </div>
            <div>
                <div class="wf-footer-heading">HỖ TRỢ KHÁCH HÀNG</div>
                <div class="wf-footer-link">Hướng dẫn chọn vợt AI</div>
                <div class="wf-footer-link">Tra cứu đơn hàng</div>
                <div class="wf-footer-link">Thanh toán VietQR 24/7</div>
                <div class="wf-footer-link">Tra cứu hóa đơn VAT</div>
            </div>
            <div>
                <div class="wf-footer-heading">KẾT NỐI & PHÁP LÝ</div>
                <div class="wf-footer-link">Giấy phép ĐKKD số: 048099001234</div>
                <div class="wf-footer-link">Hotline: 0914.340.309</div>
                <div class="wf-footer-link">Email: support@badmintonshop.vn</div>
                <div class="wf-footer-link">Địa chỉ: Hải Châu, TP. Đà Nẵng</div>
            </div>
        </div>
        <div class="wf-footer-bottom">
            <div>Bản quyền © 2026 Badminton Shop VIP. Chuẩn hệ thống Java Web MVC.</div>
            <div class="wf-socials">
                <span>[f] Facebook</span>
                <span>[▶] YouTube</span>
                <span>[𝕏] Twitter</span>
            </div>
        </div>
    </div>
    """


def make_admin_header(title="BÀN LÀM VIỆC QUẢN TRỊ VIÊN (ADMIN DASHBOARD)"):
    return f"""
    <div class="wf-topbar" style="background:#0f172a; color:#ffffff; border-color:#334155;">
        <div style="display:flex; align-items:center; gap:14px;">
            <div class="wf-logo" style="background:#1e293b; color:#ffffff; border-color:#475569;">🏸 ADMIN APEX</div>
            <div style="font-weight:700; font-size:14px; text-transform:uppercase;">{title}</div>
        </div>
        <div style="display:flex; align-items:center; gap:16px; font-size:12.5px;">
            <span>Phiên làm việc: <strong>Admin (Root)</strong></span>
            <div class="wf-btn wf-btn-dark" style="border-color:#475569; padding:5px 12px;">Đăng xuất</div>
        </div>
    </div>
    """


def make_admin_footer():
    return """
    <div class="wf-footer" style="background:#0f172a; color:#94a3b8; border-color:#334155;">
        <div style="display:flex; justify-content:space-between; align-items:center; font-size:11.5px;">
            <div>Hệ thống Quản trị BadmintonShop APEX v4.0 PRO • CSDL SQL Server (33 bảng, 22 chỉ mục, ACID)</div>
            <div>Trạng thái: <strong>Sẵn sàng (Online)</strong> • Audit Logs Active</div>
        </div>
    </div>
    """


# =========================================================================
# 13 WIREFRAME BUILDERS (KHỚP 100% CÁC TRANG JSP)
# =========================================================================

def build_wf_5_1_home():
    body = f"""
    {make_client_header("Trang chủ")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:22px;">
        <!-- Hero Banner with X -->
        <div class="wf-x-box" style="height:250px; border-radius:6px;">
            {svg_x_bg("HERO BANNER QUẢNG CÁO CAROUSEL: YONEX ASTROX 100ZZ KURENAI (BẮT ĐẦU TRẮC NGHIỆM AI 30s)")}
        </div>

        <!-- Section 1: Giới thiệu & Trắc nghiệm AI -->
        <div style="display:grid; grid-template-columns: 340px 1fr; gap:20px; align-items:center;">
            <div class="wf-x-box" style="height:190px; border-radius:6px;">
                {svg_x_bg("ẢNH KHÁM PHÁ AI COPILOT")}
            </div>
            <div>
                <div class="wf-sec-title">GIỚI THIỆU TRỢ LÝ AI CHỌN VỢT (AI MATCHMAKER)</div>
                <div class="wf-text-line" style="width:90%;"></div>
                <div class="wf-text-line" style="width:100%;"></div>
                <div class="wf-text-line" style="width:75%;"></div>
                <div style="margin-top:14px; display:flex; gap:12px;">
                    <div class="wf-btn wf-btn-dark">⚡ BẮT ĐẦU TRẮC NGHIỆM AI (30 GIÂY)</div>
                    <div class="wf-btn">XEM BỘ SƯU TẬP VỢT HOT</div>
                </div>
            </div>
        </div>

        <!-- Section 2: Danh mục thương hiệu nhanh -->
        <div>
            <div class="wf-sec-title">BỘ LỌC THƯƠNG HIỆU HÀNG ĐẦU</div>
            <div style="display:flex; gap:14px;">
                <div class="wf-btn wf-btn-dark" style="flex:1;">TẤT CẢ (ALL)</div>
                <div class="wf-btn" style="flex:1;">YONEX PRO</div>
                <div class="wf-btn" style="flex:1;">VICTOR SPEED</div>
                <div class="wf-btn" style="flex:1;">LI-NING ATTACK</div>
                <div class="wf-btn" style="flex:1;">MIZUNO FORTIUS</div>
                <div class="wf-btn" style="flex:1;">APACS POWER</div>
            </div>
        </div>

        <!-- Section 3: Sản phẩm nổi bật 4 cột -->
        <div>
            <div class="wf-sec-title">SẢN PHẨM NỔI BẬT (FEATURED PRODUCTS)</div>
            <div class="wf-card-grid-4">
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">
                        {svg_x_bg("ẢNH: ASTROX 100ZZ")}
                    </div>
                    <div class="wf-pcard-title">Yonex Astrox 100ZZ Kurenai</div>
                    <div class="wf-pcard-price">4.490.000 đ</div>
                    <div style="font-size:11px; color:#64748b;">★★★★★ (4.9) • 120 đánh giá</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ Hàng ]</div>
                </div>
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">
                        {svg_x_bg("ẢNH: RYUGA II")}
                    </div>
                    <div class="wf-pcard-title">Victor Thruster Ryuga II</div>
                    <div class="wf-pcard-price">3.750.000 đ</div>
                    <div style="font-size:11px; color:#64748b;">★★★★★ (4.8) • 95 đánh giá</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ Hàng ]</div>
                </div>
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">
                        {svg_x_bg("ẢNH: HALBERTEC 9000")}
                    </div>
                    <div class="wf-pcard-title">Li-Ning Halbertec 9000</div>
                    <div class="wf-pcard-price">4.200.000 đ</div>
                    <div style="font-size:11px; color:#64748b;">★★★★★ (5.0) • 64 đánh giá</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ Hàng ]</div>
                </div>
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">
                        {svg_x_bg("ẢNH: NANOFLARE 1000Z")}
                    </div>
                    <div class="wf-pcard-title">Yonex Nanoflare 1000Z</div>
                    <div class="wf-pcard-price">4.350.000 đ</div>
                    <div style="font-size:11px; color:#64748b;">★★★★★ (4.9) • 112 đánh giá</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ Hàng ]</div>
                </div>
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_2_login():
    body = f"""
    {make_client_header("Trang chủ")}
    <div style="padding: 40px 28px; display:flex; justify-content:center; align-items:center;">
        <div style="width: 520px; border: 2px solid #475569; border-radius: 8px; padding: 32px; background: #ffffff;">
            <div style="text-align:center; margin-bottom: 24px;">
                <div style="font-size: 20px; font-weight: 800; text-transform:uppercase;">CỔNG ĐĂNG NHẬP HỆ THỐNG</div>
                <div style="font-size: 12.5px; color:#64748b; margin-top:4px;">Website Bán Vợt Cầu Lông & Dịch Vụ Căng Cước VIP</div>
            </div>

            <!-- Banner an ninh -->
            <div style="border: 1.5px dashed #b91c1c; background: #fef2f2; padding: 10px 14px; border-radius: 6px; font-size: 11.5px; color: #991b1b; margin-bottom: 20px;">
                🔒 <strong>Bảo vệ an ninh Brute-force:</strong> Mật khẩu băm PBKDF2 210.000 vòng. Tự động khóa tạm 15 phút nếu nhập sai quá 5 lần liên tiếp.
            </div>

            <!-- Form fields -->
            <div style="display:flex; flex-direction:column; gap:14px;">
                <div>
                    <div style="font-size:12px; font-weight:700; margin-bottom:6px;">Email hoặc Tên đăng nhập:</div>
                    <div style="height:38px; border:1.5px solid #64748b; border-radius:4px; padding:0 12px; display:flex; align-items:center; font-size:12.5px; color:#64748b; background:#f8fafc;">
                        [ Input: email / username ]
                    </div>
                </div>
                <div>
                    <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; margin-bottom:6px;">
                        <span>Mật khẩu:</span>
                        <span style="color:#0284c7; text-decoration:underline;">Quên mật khẩu?</span>
                    </div>
                    <div style="height:38px; border:1.5px solid #64748b; border-radius:4px; padding:0 12px; display:flex; align-items:center; justify-content:space-between; font-size:12.5px; color:#64748b; background:#f8fafc;">
                        <span>[ Password Input: •••••••••••• ]</span>
                        <span>[👁 Ẩn/Hiện]</span>
                    </div>
                </div>
                <div style="display:flex; justify-content:space-between; align-items:center; font-size:12px;">
                    <label style="display:flex; align-items:center; gap:6px;">
                        <input type="checkbox" checked> Ghi nhớ đăng nhập 7 ngày (Cookie)
                    </label>
                    <span style="font-size:11px; color:#059669; font-weight:700;">[ CSRF Token Valid ]</span>
                </div>
                <div class="wf-btn wf-btn-dark" style="height:42px; font-size:13.5px; margin-top:8px;">
                    ĐĂNG NHẬP NGAY (POST /login)
                </div>
                <div style="text-align:center; font-size:12.5px; color:#475569; margin-top:10px; border-top:1px solid #cbd5e1; padding-top:14px;">
                    Chưa có tài khoản thành viên? <strong style="color:#0f172a;">Đăng ký ngay (Yêu cầu >= 18 tuổi)</strong>
                </div>
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_3_register():
    body = f"""
    {make_client_header("Trang chủ")}
    <div style="padding: 24px 28px; display:flex; justify-content:center;">
        <div style="width: 820px; border: 2px solid #475569; border-radius: 8px; padding: 24px 32px; background: #ffffff;">
            <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1.5px solid #334155; padding-bottom:12px; margin-bottom:16px;">
                <div style="font-size:18px; font-weight:800; text-transform:uppercase;">ĐĂNG KÝ TÀI KHOẢN KHÁCH HÀNG (>= 18 TUỔI)</div>
                <div style="font-size:11.5px; font-weight:700; background:#e2e8f0; border:1px solid #64748b; padding:4px 10px; border-radius:4px;">Chuẩn Địa Giới 34 Tỉnh 2025</div>
            </div>

            <div style="border: 1.5px dashed #0284c7; background: #f0f9ff; padding: 10px 14px; border-radius: 6px; font-size: 11.5px; color: #0369a1; margin-bottom: 16px;">
                ℹ️ <strong>Quy tắc xác thực:</strong> Kiểm tra năm sinh (>= 18 tuổi), kiểm tra tính duy nhất số điện thoại và tự động đồng bộ số CCCD sang Mã số thuế phục vụ hóa đơn VAT.
            </div>

            <div style="display:grid; grid-template-columns: 1fr 1fr; gap:14px; font-size:12px;">
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Họ và Tên đầy đủ (fullName):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Input: Nguyễn Văn An ]</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Số điện thoại duy nhất (phone):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Input: 0914340309 ]</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Email đăng nhập (email):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Input: an.nguyen@gmail.com ]</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Số CCCD (cccd):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Input: 048099001234 ]</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Ngày sinh (dob — Chặn nếu &lt; 18 tuổi):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Date: 1999-05-15 ] (27 tuổi)</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Mã số thuế cá nhân (maSoThue):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Auto-copy CCCD: 048099001234 ]</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Tỉnh / Thành phố (province — 34 Tỉnh):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; justify-content:space-between; background:#f8fafc;"><span>TP. Đà Nẵng</span><span>▼</span></div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Phường / Xã (ward — 3.321 đơn vị):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; justify-content:space-between; background:#f8fafc;"><span>Phường Hải Châu</span><span>▼</span></div>
                </div>
                <div style="grid-column: span 2;">
                    <div style="font-weight:700; margin-bottom:4px;">Địa chỉ chi tiết (street / address):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">[ Input: 120 Nguyễn Văn Linh, P. Hải Châu, TP. Đà Nẵng ]</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Mật khẩu (password):</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">••••••••••••</div>
                </div>
                <div>
                    <div style="font-weight:700; margin-bottom:4px;">Xác nhận mật khẩu:</div>
                    <div style="height:36px; border:1.5px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">••••••••••••</div>
                </div>
            </div>

            <div class="wf-btn wf-btn-dark" style="width:100%; height:42px; font-size:13.5px; margin-top:20px;">
                HOÀN TẤT ĐĂNG KÝ TÀI KHOẢN (POST /register + csrfToken)
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_4_product_detail():
    body = f"""
    {make_client_header("Cửa hàng")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:20px;">
        <div style="display:grid; grid-template-columns: 420px 1fr; gap:24px;">
            <!-- Cột trái: Thư viện ảnh -->
            <div style="display:flex; flex-direction:column; gap:10px;">
                <div class="wf-x-box" style="height:300px; border-radius:6px;">
                    {svg_x_bg("ẢNH CHÍNH VỢT PHÓNG TO: YONEX ASTROX 100ZZ KURENAI (LIGHTBOX)")}
                </div>
                <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:8px;">
                    <div class="wf-x-box" style="height:65px; border-radius:4px;">{svg_x_bg("Khung")}</div>
                    <div class="wf-x-box" style="height:65px; border-radius:4px;">{svg_x_bg("Thân")}</div>
                    <div class="wf-x-box" style="height:65px; border-radius:4px;">{svg_x_bg("Nón")}</div>
                    <div class="wf-x-box" style="height:65px; border-radius:4px;">{svg_x_bg("Cán")}</div>
                </div>
            </div>

            <!-- Cột phải: Thông số thực chiến & Đặt hàng -->
            <div style="display:flex; flex-direction:column; gap:12px;">
                <div style="font-size:22px; font-weight:800;">Yonex Astrox 100ZZ Kurenai (Đỏ Rực Rỡ)</div>
                <div style="display:flex; gap:10px; align-items:center;">
                    <span style="font-size:12px; font-weight:700; background:#e2e8f0; padding:3px 8px; border-radius:4px;">Thương hiệu: YONEX</span>
                    <span style="font-size:12px; font-weight:700; background:#e2e8f0; padding:3px 8px; border-radius:4px;">Mã SP: SP001</span>
                    <span style="font-size:12px; color:#059669; font-weight:700;">Tình trạng: Còn hàng (25 cây)</span>
                </div>
                <div style="font-size:22px; font-weight:800; color:#b91c1c;">4.490.000 đ <span style="font-size:14px; text-decoration:line-through; color:#94a3b8;">4.890.000 đ</span></div>

                <!-- Bảng thông số -->
                <table class="wf-table" style="margin-top:6px;">
                    <tr><th>Trọng lượng / Chu vi cán</th><td>4U-G5 (83g ± 2g)</td><th>Điểm cân bằng</th><td>Nặng đầu (Head Heavy ~305mm)</td></tr>
                    <tr><th>Độ cứng đũa vợt</th><td>Siêu cứng (Extra Stiff)</td><th>Vật liệu khung</th><td>HM Graphite + Namd + NANOMETRIC</td></tr>
                    <tr><th>Sức căng khuyến nghị</th><td>20 - 28 lbs (Tối đa 12.5 kg)</td><th>Lối chơi phù hợp</th><td>Tấn công áp đảo, đập cầu uy lực</td></tr>
                </table>

                <!-- Phòng tùy biến đan cước -->
                <div style="border:1.5px dashed #0284c7; background:#f0f9ff; padding:12px; border-radius:6px;">
                    <div style="font-size:12.5px; font-weight:800; color:#0369a1; margin-bottom:8px;">🏸 PHÒNG TÙY BIẾN ĐAN CƯỚC (STRINGING WORKSHOP)</div>
                    <div style="display:flex; gap:10px;">
                        <div class="wf-btn" style="flex:1;">24 lbs (Phong trào)</div>
                        <div class="wf-btn wf-btn-dark" style="flex:1;">26 lbs (Bán chuyên)</div>
                        <div class="wf-btn" style="flex:1;">28 lbs (Chuyên nghiệp)</div>
                        <div class="wf-btn" style="flex:1;">Tùy chỉnh Kg</div>
                    </div>
                </div>

                <div style="display:flex; gap:12px; margin-top:8px;">
                    <div style="width:100px; height:40px; border:1.5px solid #64748b; border-radius:4px; display:flex; align-items:center; justify-content:space-around; font-weight:700;">
                        <span>-</span><span>1</span><span>+</span>
                    </div>
                    <div class="wf-btn wf-btn-dark" style="flex:1; height:40px; font-size:13px;">[ + THÊM VÀO GIỎ HÀNG ]</div>
                    <div class="wf-btn" style="height:40px; font-size:13px;">[ ⚖ SO SÁNH THÔNG SỐ ]</div>
                </div>
            </div>
        </div>

        <!-- Khối Đánh giá sao -->
        <div style="border-top:1.5px solid #64748b; padding-top:16px;">
            <div class="wf-sec-title">ĐÁNH GIÁ TỪ KHÁCH HÀNG (REVIEWS & RATINGS)</div>
            <div style="display:flex; gap:20px; align-items:center;">
                <div style="text-align:center; padding:16px 24px; border:1.5px solid #64748b; border-radius:6px; background:#f8fafc;">
                    <div style="font-size:32px; font-weight:900; color:#b91c1c;">4.9 / 5.0</div>
                    <div style="font-size:13px; color:#64748b;">★★★★★ (120 lượt)</div>
                </div>
                <div style="flex:1;">
                    <div class="wf-text-line" style="width:95%;"></div>
                    <div class="wf-text-line" style="width:85%;"></div>
                    <div class="wf-text-line" style="width:70%;"></div>
                </div>
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_5_cart():
    body = f"""
    {make_client_header("Cửa hàng")}
    <div style="padding: 24px 28px; display:flex; flex-direction:column; gap:20px;">
        <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #334155; padding-bottom:8px;">
            <div style="font-size:18px; font-weight:800; text-transform:uppercase;">GIỎ HÀNG CỦA BẠN (CART SYNCHRONIZED 1-1 DB)</div>
            <div style="font-size:12.5px; color:#64748b;">Mặt hàng trong giỏ: <strong>2 sản phẩm</strong></div>
        </div>

        <div style="display:grid; grid-template-columns: 1fr 340px; gap:24px;">
            <!-- Cột trái: Bảng sản phẩm giỏ hàng -->
            <div>
                <table class="wf-table">
                    <thead>
                        <tr>
                            <th>Sản phẩm</th>
                            <th style="width:120px;">Đơn giá</th>
                            <th style="width:120px;">Số lượng</th>
                            <th style="width:130px;">Thành tiền</th>
                            <th style="width:60px;">Xóa</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>
                                <div style="display:flex; gap:10px; align-items:center;">
                                    <div class="wf-x-box" style="width:50px; height:50px; border-radius:4px;">{svg_x_bg("")}</div>
                                    <div>
                                        <div style="font-weight:700;">Yonex Astrox 100ZZ Kurenai</div>
                                        <div style="font-size:11px; color:#64748b;">Căng cước: BG65 Ti (11.5 kg)</div>
                                    </div>
                                </div>
                            </td>
                            <td>4.490.000 đ</td>
                            <td>
                                <div style="display:flex; border:1px solid #64748b; border-radius:4px; width:80px; justify-content:space-around;">
                                    <span>-</span><span>1</span><span>+</span>
                                </div>
                            </td>
                            <td style="font-weight:700; color:#b91c1c;">4.490.000 đ</td>
                            <td style="text-align:center; color:#b91c1c; font-weight:700;">[✕]</td>
                        </tr>
                        <tr>
                            <td>
                                <div style="display:flex; gap:10px; align-items:center;">
                                    <div class="wf-x-box" style="width:50px; height:50px; border-radius:4px;">{svg_x_bg("")}</div>
                                    <div>
                                        <div style="font-weight:700;">Victor Thruster Ryuga II</div>
                                        <div style="font-size:11px; color:#64748b;">Căng cước: Nanogy 98 (11.0 kg)</div>
                                    </div>
                                </div>
                            </td>
                            <td>3.750.000 đ</td>
                            <td>
                                <div style="display:flex; border:1px solid #64748b; border-radius:4px; width:80px; justify-content:space-around;">
                                    <span>-</span><span>1</span><span>+</span>
                                </div>
                            </td>
                            <td style="font-weight:700; color:#b91c1c;">3.750.000 đ</td>
                            <td style="text-align:center; color:#b91c1c; font-weight:700;">[✕]</td>
                        </tr>
                    </tbody>
                </table>
                <div style="display:flex; justify-content:space-between; margin-top:14px;">
                    <div class="wf-btn">← TIẾP TỤC MUA HÀNG</div>
                    <div class="wf-btn">XÓA SẠCH GIỎ HÀNG</div>
                </div>
            </div>

            <!-- Cột phải: Tóm tắt thanh toán -->
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:18px; background:#f8fafc; display:flex; flex-direction:column; gap:12px;">
                <div style="font-size:15px; font-weight:800; border-bottom:1.5px solid #334155; padding-bottom:6px;">TÓM TẮT ĐƠN HÀNG</div>
                <div style="display:flex; justify-content:space-between; font-size:12.5px;">
                    <span>Tạm tính hàng hóa:</span><span>8.240.000 đ</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12.5px;">
                    <span>Phí căng cước (2 vợt):</span><span>220.000 đ</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12.5px; color:#059669;">
                    <span>Voucher Flash Sale (VIP2026):</span><span>- 500.000 đ</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12.5px;">
                    <span>Phí vận chuyển:</span><span style="color:#059669; font-weight:700;">MIỄN PHÍ</span>
                </div>
                <div style="border-top:1.5px solid #334155; padding-top:8px; display:flex; justify-content:space-between; font-size:15px; font-weight:800;">
                    <span>Tổng cộng:</span><span style="color:#b91c1c;">7.960.000 đ</span>
                </div>
                <div class="wf-btn wf-btn-dark" style="height:42px; font-size:13.5px; margin-top:10px;">
                    TIẾN HÀNH ĐẶT HÀNG (CHECKOUT)
                </div>
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_6_checkout():
    body = f"""
    {make_client_header("Cửa hàng")}
    <div style="padding: 24px 28px; display:flex; flex-direction:column; gap:20px;">
        <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #334155; padding-bottom:8px;">
            <div style="font-size:18px; font-weight:800; text-transform:uppercase;">THANH TOÁN & ĐẶT HÀNG (CHECKOUT ACID TRANSACTION)</div>
            <div style="font-size:11.5px; font-weight:700; background:#e2e8f0; border:1px solid #64748b; padding:4px 10px; border-radius:4px;">Chống nhấn đúp (Idempotency UUID)</div>
        </div>

        <div style="display:grid; grid-template-columns: 1fr 380px; gap:24px;">
            <!-- Cột trái: Thông tin nhận hàng & địa giới 34 tỉnh -->
            <div style="display:flex; flex-direction:column; gap:16px;">
                <div style="border:1.5px solid #64748b; border-radius:6px; padding:18px; background:#ffffff;">
                    <div style="font-size:14px; font-weight:800; margin-bottom:12px; border-bottom:1px solid #cbd5e1; padding-bottom:6px;">1. ĐỊA CHỈ NHẬN HÀNG (CHUẨN ĐỊA GIỚI 34 TỈNH 2025)</div>
                    <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; font-size:12px;">
                        <div>
                            <div style="font-weight:700; margin-bottom:4px;">Họ tên người nhận:</div>
                            <div style="height:36px; border:1px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">Nguyễn Văn An</div>
                        </div>
                        <div>
                            <div style="font-weight:700; margin-bottom:4px;">Số điện thoại:</div>
                            <div style="height:36px; border:1px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">0914340309</div>
                        </div>
                        <div>
                            <div style="font-weight:700; margin-bottom:4px;">Tỉnh / Thành phố:</div>
                            <div style="height:36px; border:1px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; justify-content:space-between; background:#f8fafc;"><span>TP. Đà Nẵng</span><span>▼</span></div>
                        </div>
                        <div>
                            <div style="font-weight:700; margin-bottom:4px;">Phường / Xã:</div>
                            <div style="height:36px; border:1px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; justify-content:space-between; background:#f8fafc;"><span>Phường Hải Châu</span><span>▼</span></div>
                        </div>
                        <div style="grid-column:span 2;">
                            <div style="font-weight:700; margin-bottom:4px;">Địa chỉ chi tiết:</div>
                            <div style="height:36px; border:1px solid #64748b; border-radius:4px; padding:0 10px; display:flex; align-items:center; background:#f8fafc;">120 Nguyễn Văn Linh, P. Hải Châu, TP. Đà Nẵng</div>
                        </div>
                    </div>
                </div>

                <!-- Phương thức thanh toán -->
                <div style="border:1.5px solid #64748b; border-radius:6px; padding:18px; background:#ffffff;">
                    <div style="font-size:14px; font-weight:800; margin-bottom:12px; border-bottom:1px solid #cbd5e1; padding-bottom:6px;">2. PHƯƠNG THỨC THANH TOÁN</div>
                    <div style="display:flex; flex-direction:column; gap:10px; font-size:12.5px;">
                        <label style="display:flex; align-items:center; gap:10px; padding:8px 12px; border:1.5px solid #0f172a; border-radius:4px; background:#f8fafc;">
                            <input type="radio" name="pay" checked>
                            <strong>Chuyển khoản Ngân hàng qua VietQR (Khuyên dùng - Đối soát tự động 24/7)</strong>
                        </label>
                        <label style="display:flex; align-items:center; gap:10px; padding:8px 12px; border:1px solid #cbd5e1; border-radius:4px;">
                            <input type="radio" name="pay">
                            <span>Thanh toán khi nhận hàng (COD - Kiểm tra hàng trước khi trả tiền)</span>
                        </label>
                    </div>
                </div>
            </div>

            <!-- Cột phải: Tóm tắt đơn hàng & nút chốt đơn -->
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:18px; background:#f8fafc; display:flex; flex-direction:column; gap:12px;">
                <div style="font-size:14px; font-weight:800; border-bottom:1.5px solid #334155; padding-bottom:6px;">CHI TIẾT THANH TOÁN</div>
                <div style="font-size:12px; color:#475569;">
                    • 1x Yonex Astrox 100ZZ (4.490.000 đ)<br>
                    • 1x Victor Thruster Ryuga II (3.750.000 đ)
                </div>
                <div style="display:flex; gap:6px; margin:6px 0;">
                    <div style="flex:1; height:34px; border:1px solid #64748b; border-radius:4px; padding:0 8px; display:flex; align-items:center; font-size:11.5px; background:#fff;">Mã: VIP2026</div>
                    <div class="wf-btn" style="padding:0 12px; font-size:11px;">ÁP DỤNG</div>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12.5px;">
                    <span>Tổng tiền hàng:</span><span>8.240.000 đ</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12.5px; color:#059669;">
                    <span>Giảm giá Voucher:</span><span>- 500.000 đ</span>
                </div>
                <div style="border-top:1.5px solid #334155; padding-top:8px; display:flex; justify-content:space-between; font-size:15px; font-weight:800;">
                    <span>Thành tiền:</span><span style="color:#b91c1c;">7.960.000 đ</span>
                </div>
                <div class="wf-btn wf-btn-dark" style="height:44px; font-size:13.5px; margin-top:10px;">
                    🚀 XÁC NHẬN ĐẶT HÀNG VIP (POST /checkout)
                </div>
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_7_admin_products():
    body = f"""
    {make_admin_header("QUẢN TRỊ SẢN PHẨM & KHO HÀNG (MANAGE PRODUCTS & INVENTORY)")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:10px;">
                <div class="wf-btn wf-btn-dark">+ THÊM SẢN PHẨM MỚI</div>
                <div class="wf-btn">📥 XUẤT FILE EXCEL</div>
                <div class="wf-btn">🔄 ĐỒNG BỘ TỒN KHO</div>
            </div>
            <div style="width:320px; height:34px; border:1.5px solid #64748b; border-radius:4px; display:flex; align-items:center; padding:0 10px; font-size:12px; color:#64748b; background:#fff;">
                🔍 Tìm kiếm sản phẩm theo tên, mã hoặc hãng...
            </div>
        </div>

        <table class="wf-table">
            <thead>
                <tr>
                    <th style="width:60px;">Mã</th>
                    <th style="width:80px;">Hình ảnh</th>
                    <th>Tên Sản Phẩm</th>
                    <th style="width:110px;">Danh mục</th>
                    <th style="width:110px;">Giá bán</th>
                    <th style="width:90px;">Tồn kho</th>
                    <th style="width:110px;">Trạng thái</th>
                    <th style="width:140px; text-align:center;">Thao tác</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>SP001</strong></td>
                    <td><div class="wf-x-box" style="width:45px; height:45px; border-radius:4px;">{svg_x_bg("")}</div></td>
                    <td><strong>Yonex Astrox 100ZZ Kurenai</strong><br><span style="font-size:11px; color:#64748b;">4U-G5 • HM Graphite</span></td>
                    <td>Vợt Cầu Lông</td>
                    <td style="font-weight:700; color:#b91c1c;">4.490.000 đ</td>
                    <td style="font-weight:700;">25 cây</td>
                    <td><span style="font-size:11px; font-weight:700; background:#dcfce7; color:#166534; padding:2px 8px; border-radius:4px;">Đang kinh doanh</span></td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Sửa</span> <span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xóa</span></td>
                </tr>
                <tr>
                    <td><strong>SP002</strong></td>
                    <td><div class="wf-x-box" style="width:45px; height:45px; border-radius:4px;">{svg_x_bg("")}</div></td>
                    <td><strong>Victor Thruster Ryuga II</strong><br><span style="font-size:11px; color:#64748b;">3U-G5 • Pyrofil</span></td>
                    <td>Vợt Cầu Lông</td>
                    <td style="font-weight:700; color:#b91c1c;">3.750.000 đ</td>
                    <td style="font-weight:700;">18 cây</td>
                    <td><span style="font-size:11px; font-weight:700; background:#dcfce7; color:#166534; padding:2px 8px; border-radius:4px;">Đang kinh doanh</span></td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Sửa</span> <span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xóa</span></td>
                </tr>
                <tr>
                    <td><strong>SP003</strong></td>
                    <td><div class="wf-x-box" style="width:45px; height:45px; border-radius:4px;">{svg_x_bg("")}</div></td>
                    <td><strong>Li-Ning Halbertec 9000</strong><br><span style="font-size:11px; color:#64748b;">4U-G5 • Med Carbon</span></td>
                    <td>Vợt Cầu Lông</td>
                    <td style="font-weight:700; color:#b91c1c;">4.200.000 đ</td>
                    <td style="font-weight:700; color:#b91c1c;">3 cây (Sắp hết)</td>
                    <td><span style="font-size:11px; font-weight:700; background:#fef3c7; color:#92400e; padding:2px 8px; border-radius:4px;">Cảnh báo tồn</span></td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Sửa</span> <span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xóa</span></td>
                </tr>
            </tbody>
        </table>

        <div style="display:flex; justify-content:space-between; align-items:center; font-size:12px; color:#64748b;">
            <div>Hiển thị 1 - 3 của tổng số 108 sản phẩm trong hệ thống</div>
            <div style="display:flex; gap:6px;">
                <div class="wf-btn">1</div>
                <div class="wf-btn">2</div>
                <div class="wf-btn">3</div>
                <div class="wf-btn">Tiếp →</div>
            </div>
        </div>
    </div>
    {make_admin_footer()}
    """
    return body


def build_wf_5_8_admin_orders():
    body = f"""
    {make_admin_header("QUẢN LÝ ĐƠN HÀNG & ĐỐI SOÁT THANH TOÁN VIETQR")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:flex; gap:10px;">
            <div class="wf-btn wf-btn-dark">TẤT CẢ ĐƠN (142)</div>
            <div class="wf-btn">CHỜ XÁC NHẬN (8)</div>
            <div class="wf-btn">CHỜ ĐỐI SOÁT VIETQR (5)</div>
            <div class="wf-btn">ĐANG GIAO HÀNG (24)</div>
            <div class="wf-btn">HOÀN TẤT (105)</div>
        </div>

        <table class="wf-table">
            <thead>
                <tr>
                    <th style="width:85px;">Mã đơn</th>
                    <th>Khách hàng</th>
                    <th>Mặt hàng chi tiết</th>
                    <th style="width:120px;">Tổng tiền</th>
                    <th style="width:130px;">Phương thức</th>
                    <th style="width:120px;">Trạng thái</th>
                    <th style="width:140px; text-align:center;">Duyệt / Hành động</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>#DH202601</strong></td>
                    <td><strong>Nguyễn Văn An</strong><br><span style="font-size:11px; color:#64748b;">0914340309 • Đà Nẵng</span></td>
                    <td>Yonex Astrox 100ZZ (x1)<br><span style="font-size:11px; color:#64748b;">Cước BG65 Ti 11.5kg</span></td>
                    <td style="font-weight:700; color:#b91c1c;">4.490.000 đ</td>
                    <td><span style="font-size:11px; font-weight:700; background:#dbeafe; color:#1e40af; padding:2px 6px; border-radius:4px;">VietQR Chờ Duyệt</span></td>
                    <td><span style="font-size:11px; font-weight:700; background:#fef3c7; color:#92400e; padding:2px 6px; border-radius:4px;">Chờ đối soát</span></td>
                    <td style="text-align:center;"><span class="wf-btn wf-btn-dark" style="padding:3px 8px; font-size:11px;">[✓ Duyệt tiền]</span></td>
                </tr>
                <tr>
                    <td><strong>#DH202602</strong></td>
                    <td><strong>Trần Minh Tuấn</strong><br><span style="font-size:11px; color:#64748b;">0905123456 • TP.HCM</span></td>
                    <td>Victor Thruster Ryuga II (x1)</td>
                    <td style="font-weight:700; color:#b91c1c;">3.750.000 đ</td>
                    <td><span style="font-size:11px; font-weight:700; background:#dcfce7; color:#166534; padding:2px 6px; border-radius:4px;">VietQR Đã Thu</span></td>
                    <td><span style="font-size:11px; font-weight:700; background:#dcfce7; color:#166534; padding:2px 6px; border-radius:4px;">Đang giao hàng</span></td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xem HĐ VAT</span></td>
                </tr>
            </tbody>
        </table>
    </div>
    {make_admin_footer()}
    """
    return body


def build_wf_5_9_technician():
    body = f"""
    {make_admin_header("BÀN LÀM VIỆC KỸ THUẬT VIÊN CĂNG CƯỚC & BẢO HÀNH LASER")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:16px;">
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc; text-align:center;">
                <div style="font-size:12px; font-weight:700; color:#64748b;">CHỜ KỸ THUẬT NHẬN</div>
                <div style="font-size:24px; font-weight:900; color:#b91c1c;">4 phiếu</div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc; text-align:center;">
                <div style="font-size:12px; font-weight:700; color:#64748b;">ĐANG ĐAN TRÊN MÁY</div>
                <div style="font-size:24px; font-weight:900; color:#0284c7;">2 phiếu</div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc; text-align:center;">
                <div style="font-size:12px; font-weight:700; color:#64748b;">ĐAN XONG CHỜ TRẢ</div>
                <div style="font-size:24px; font-weight:900; color:#059669;">8 phiếu</div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc; text-align:center;">
                <div style="font-size:12px; font-weight:700; color:#64748b;">HỒ SƠ BẢO HÀNH LASER</div>
                <div style="font-size:24px; font-weight:900; color:#d97706;">1 hồ sơ</div>
            </div>
        </div>

        <table class="wf-table">
            <thead>
                <tr>
                    <th style="width:85px;">Mã phiếu</th>
                    <th>Khách hàng</th>
                    <th>Cây vợt & Dây cước</th>
                    <th style="width:110px;">Lực căng</th>
                    <th style="width:110px;">Kiểu đan</th>
                    <th style="width:120px;">Trạng thái</th>
                    <th style="width:140px; text-align:center;">Thao tác KTV</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>#STR001</strong></td>
                    <td><strong>Nguyễn Văn An</strong><br><span style="font-size:11px; color:#64748b;">0914340309</span></td>
                    <td>Yonex Astrox 100ZZ<br><span style="font-size:11px; color:#64748b;">Cước Yonex BG65 Ti Trắng</span></td>
                    <td style="font-weight:700; color:#b91c1c;">11.5 kg (25.5 lbs)</td>
                    <td>4 nút Haribito</td>
                    <td><span style="font-size:11px; font-weight:700; background:#fef3c7; color:#92400e; padding:2px 6px; border-radius:4px;">Chờ tiếp nhận</span></td>
                    <td style="text-align:center;"><span class="wf-btn wf-btn-dark" style="padding:4px 8px; font-size:11px;">[Nhận đan ngay]</span></td>
                </tr>
            </tbody>
        </table>
    </div>
    {make_admin_footer()}
    """
    return body


def build_wf_5_10_admin_category():
    body = f"""
    {make_admin_header("QUẢN LÝ DANH MỤC NGÀNH HÀNG (CATEGORY CRUD)")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div class="wf-btn wf-btn-dark">+ THÊM DANH MỤC MỚI</div>
            <div style="font-size:12px; color:#64748b;">Tổng số: <strong>6 danh mục hoạt động</strong></div>
        </div>

        <table class="wf-table">
            <thead>
                <tr>
                    <th style="width:80px;">Mã DM</th>
                    <th>Tên Danh Mục</th>
                    <th>Mô tả chi tiết</th>
                    <th style="width:120px;">Số sản phẩm</th>
                    <th style="width:140px; text-align:center;">Thao tác</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>DM01</strong></td>
                    <td><strong>Vợt Cầu Lông</strong></td>
                    <td>Các dòng vợt chính hãng Yonex, Victor, Li-Ning, Mizuno, Apacs</td>
                    <td style="font-weight:700;">108 cây</td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Sửa</span> <span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xóa</span></td>
                </tr>
                <tr>
                    <td><strong>DM02</strong></td>
                    <td><strong>Giày Cầu Lông</strong></td>
                    <td>Giày thi đấu chuyên nghiệp đệm Power Cushion / Nitro Edge</td>
                    <td style="font-weight:700;">34 đôi</td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Sửa</span> <span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xóa</span></td>
                </tr>
                <tr>
                    <td><strong>DM03</strong></td>
                    <td><strong>Cước Đan Vợt</strong></td>
                    <td>Dây cước BG65, BG65Ti, Aerobite, Exbolt 63/65/68</td>
                    <td style="font-weight:700;">22 loại</td>
                    <td style="text-align:center;"><span class="wf-btn" style="padding:3px 8px; font-size:11px;">Sửa</span> <span class="wf-btn" style="padding:3px 8px; font-size:11px;">Xóa</span></td>
                </tr>
            </tbody>
        </table>
    </div>
    {make_admin_footer()}
    """
    return body


def build_wf_5_11_products_catalog():
    body = f"""
    {make_client_header("Cửa hàng")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1.5px solid #64748b; padding-bottom:8px;">
            <div style="font-size:16px; font-weight:800; text-transform:uppercase;">CỬA HÀNG SẢN PHẨM & BỘ LỌC ĐA TIÊU CHÍ</div>
            <div style="font-size:12px; color:#64748b;">Hiển thị 108 cây vợt chính hãng</div>
        </div>

        <div style="display:grid; grid-template-columns: 240px 1fr; gap:20px;">
            <!-- Bộ lọc bên trái -->
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc; display:flex; flex-direction:column; gap:14px;">
                <div style="font-size:13px; font-weight:800; border-bottom:1px solid #cbd5e1; padding-bottom:4px;">BỘ LỌC TÌM KIẾM</div>
                <div>
                    <div style="font-size:12px; font-weight:700; margin-bottom:6px;">Thương hiệu:</div>
                    <label style="display:block; font-size:11.5px;"><input type="checkbox" checked> Yonex (42)</label>
                    <label style="display:block; font-size:11.5px;"><input type="checkbox"> Victor (28)</label>
                    <label style="display:block; font-size:11.5px;"><input type="checkbox"> Li-Ning (22)</label>
                    <label style="display:block; font-size:11.5px;"><input type="checkbox"> Mizuno (16)</label>
                </div>
                <div>
                    <div style="font-size:12px; font-weight:700; margin-bottom:6px;">Lối chơi:</div>
                    <label style="display:block; font-size:11.5px;"><input type="radio" name="play" checked> Tấn công (Head Heavy)</label>
                    <label style="display:block; font-size:11.5px;"><input type="radio" name="play"> Công thủ toàn diện</label>
                    <label style="display:block; font-size:11.5px;"><input type="radio" name="play"> Tốc độ & Phản tạt</label>
                </div>
                <div class="wf-btn wf-btn-dark" style="font-size:11px;">ÁP DỤNG BỘ LỌC</div>
            </div>

            <!-- Lưới sản phẩm -->
            <div class="wf-card-grid-3">
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">{svg_x_bg("ẢNH: ASTROX 100ZZ")}</div>
                    <div class="wf-pcard-title">Yonex Astrox 100ZZ Kurenai</div>
                    <div class="wf-pcard-price">4.490.000 đ</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ ]</div>
                </div>
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">{svg_x_bg("ẢNH: NANOFLARE 1000Z")}</div>
                    <div class="wf-pcard-title">Yonex Nanoflare 1000Z Pro</div>
                    <div class="wf-pcard-price">4.350.000 đ</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ ]</div>
                </div>
                <div class="wf-pcard">
                    <div class="wf-x-box" style="height:140px; border-radius:4px;">{svg_x_bg("ẢNH: ARCSABER 11 PRO")}</div>
                    <div class="wf-pcard-title">Yonex Arcsaber 11 Pro</div>
                    <div class="wf-pcard-price">4.150.000 đ</div>
                    <div class="wf-btn wf-btn-dark" style="font-size:11px; padding:6px;">[ + Thêm Giỏ ]</div>
                </div>
            </div>
        </div>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_12_compare():
    body = f"""
    {make_client_header("So sánh vợt")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1.5px solid #64748b; padding-bottom:8px;">
            <div style="font-size:16px; font-weight:800; text-transform:uppercase;">SO SÁNH THÔNG SỐ VỢT & BIỂU ĐỒ RADAR (TỐI ĐA 4 CÂY VỢT)</div>
            <div class="wf-btn">+ THÊM VỢT VÀO BẢNG</div>
        </div>

        <table class="wf-table">
            <thead>
                <tr>
                    <th style="width:160px;">Tiêu chí so sánh</th>
                    <th>Cây vợt 1: Astrox 100ZZ</th>
                    <th>Cây vợt 2: Thruster Ryuga II</th>
                    <th>Cây vợt 3: Halbertec 9000</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <th>Hình ảnh</th>
                    <td><div class="wf-x-box" style="width:80px; height:80px; margin:0 auto; border-radius:4px;">{svg_x_bg("")}</div></td>
                    <td><div class="wf-x-box" style="width:80px; height:80px; margin:0 auto; border-radius:4px;">{svg_x_bg("")}</div></td>
                    <td><div class="wf-x-box" style="width:80px; height:80px; margin:0 auto; border-radius:4px;">{svg_x_bg("")}</div></td>
                </tr>
                <tr><th>Giá bán</th><td style="color:#b91c1c; font-weight:700;">4.490.000 đ</td><td style="color:#b91c1c; font-weight:700;">3.750.000 đ</td><td style="color:#b91c1c; font-weight:700;">4.200.000 đ</td></tr>
                <tr><th>Điểm cân bằng</th><td>Nặng đầu (305 mm)</td><td>Nặng đầu (308 mm)</td><td>Cân bằng (295 mm)</td></tr>
                <tr><th>Độ cứng đũa</th><td>Siêu cứng (Extra Stiff)</td><td>Cứng (Stiff)</td><td>Trung bình (Medium)</td></tr>
                <tr><th>Trọng lượng</th><td>4U-G5 (83g)</td><td>3U-G5 (88g)</td><td>4U-G5 (84g)</td></tr>
            </tbody>
        </table>
    </div>
    {make_client_footer()}
    """
    return body


def build_wf_5_13_admin_dashboard():
    body = f"""
    {make_admin_header("ADMIN COCKPIT EXECUTIVE & BÁO CÁO LÃI/LỖ P&L")}
    <div style="padding: 20px 28px; display:flex; flex-direction:column; gap:16px;">
        <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:16px;">
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc;">
                <div style="font-size:11.5px; font-weight:700; color:#64748b;">TỔNG DOANH THU</div>
                <div style="font-size:22px; font-weight:900; color:#059669; margin:4px 0;">345.890.000 đ</div>
                <div style="font-size:11px; color:#059669;">▲ +18.5% so với tháng trước</div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc;">
                <div style="font-size:11.5px; font-weight:700; color:#64748b;">GIÁ VỐN HÀNG BÁN (COGS)</div>
                <div style="font-size:22px; font-weight:900; color:#b91c1c; margin:4px 0;">218.400.000 đ</div>
                <div style="font-size:11px; color:#64748b;">Phiếu nhập kho DB</div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc;">
                <div style="font-size:11.5px; font-weight:700; color:#64748b;">LỢI NHUẬN RÒNG (NET PROFIT)</div>
                <div style="font-size:22px; font-weight:900; color:#0284c7; margin:4px 0;">92.901.000 đ</div>
                <div style="font-size:11px; color:#0284c7;">Biên lợi nhuận 26.8%</div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#f8fafc;">
                <div style="font-size:11.5px; font-weight:700; color:#64748b;">ĐƠN HÀNG / CĂNG CƯỚC</div>
                <div style="font-size:22px; font-weight:900; color:#0f172a; margin:4px 0;">142 đơn</div>
                <div style="font-size:11px; color:#64748b;">100% đối soát VietQR</div>
            </div>
        </div>

        <div style="display:grid; grid-template-columns: 2fr 1fr; gap:16px;">
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#ffffff;">
                <div style="font-size:13px; font-weight:800; margin-bottom:10px;">BIỂU ĐỒ DOANH THU THEO NGÀY (REVENUE TREND)</div>
                <div class="wf-x-box" style="height:200px; border-radius:4px;">
                    {svg_x_bg("CHART CANVAS: DOANH THU BÁN VỢT & PHÍ CĂNG CƯỚC 30 NGÀY")}
                </div>
            </div>
            <div style="border:1.5px solid #64748b; border-radius:6px; padding:14px; background:#ffffff;">
                <div style="font-size:13px; font-weight:800; margin-bottom:10px;">TOP SẢN PHẨM BÁN CHẠY</div>
                <div style="font-size:12px; line-height:2.2;">
                    1. Yonex Astrox 100ZZ (38 cây)<br>
                    2. Victor Thruster Ryuga II (29 cây)<br>
                    3. Li-Ning Halbertec 9000 (24 cây)<br>
                    4. Yonex Nanoflare 1000Z (21 cây)
                </div>
            </div>
        </div>
    </div>
    {make_admin_footer()}
    """
    return body


def wrap_html(body_inner):
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<style>
{WF_CSS}
</style>
</head>
<body>
<div class="wf-page">
    {body_inner}
</div>
</body>
</html>
"""


def render_all_wireframes():
    builders = [
        ("wireframe_1_trang_chu.png", build_wf_5_1_home, 1500),
        ("wireframe_2_dang_nhap.png", build_wf_5_2_login, 1150),
        ("wireframe_3_dang_ky.png", build_wf_5_3_register, 1250),
        ("wireframe_4_chi_tiet_san_pham.png", build_wf_5_4_product_detail, 1400),
        ("wireframe_5_gio_hang.png", build_wf_5_5_cart, 1200),
        ("wireframe_6_checkout.png", build_wf_5_6_checkout, 1300),
        ("wireframe_7_admin_products.png", build_wf_5_7_admin_products, 1150),
        ("wireframe_8_admin_orders.png", build_wf_5_8_admin_orders, 1100),
        ("wireframe_9_technician.png", build_wf_5_9_technician, 1100),
        ("wireframe_10_admin_category.png", build_wf_5_10_admin_category, 1050),
        ("wireframe_11_cua_hang_bo_loc.png", build_wf_5_11_products_catalog, 1300),
        ("wireframe_12_so_sanh_vot.png", build_wf_5_12_compare, 1150),
        ("wireframe_13_admin_dashboard.png", build_wf_5_13_admin_dashboard, 1200),
    ]

    for filename, fn, h in builders:
        out_p = os.path.join(OUT_DIR, filename)
        if os.path.exists(out_p) and os.path.getsize(out_p) > 50000:
            print(f"Skipping existing {filename} ({os.path.getsize(out_p):,} bytes)")
            continue
        html_code = wrap_html(fn())
        print(f"Rendering {filename} (height={h})...")
        render_html(html_code, out_p, width=1150, height=h)
        print(f"-> DONE: {filename} ({os.path.getsize(out_p):,} bytes)")


if __name__ == "__main__":
    render_all_wireframes()
