# -*- coding: utf-8 -*-
"""
render_lab4_wireframes.py
Vẽ các bản phác thảo giao diện Wireframe chuẩn UX/UI cho Bài 5 Lab 4:
1. Wireframe Trang chủ Website Badminton Shop & Trắc nghiệm AI Matchmaker
2. Wireframe Cổng Đăng nhập & Xác thực bảo mật (Auth/Login)
3. Wireframe Quản lý Danh mục hàng hóa (Admin Category CRUD)
4. Wireframe Chi tiết Sản phẩm & Phòng đan cước kỹ thuật
5. Wireframe Bàn làm việc Quản trị viên (Admin Dashboard & KPI)
Định dạng bản vẽ Wireframe khung lưới chuẩn, màu sắc Blueprint chuyên nghiệp.
"""

import os
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_REPORT_DIR = _REPO_ROOT / "docs" / "Báo Cáo"
_OUT_DIR = _SCRIPT_DIR / "wireframes"
_OUT_DIR.mkdir(parents=True, exist_ok=True)

if str(_REPORT_DIR) not in sys.path:
    sys.path.insert(0, str(_REPORT_DIR))

from render_ch2_ch3_visuals import render_html_to_png  # noqa: E402

WIREFRAME_BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
    background: #f1f5f9;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    color: #1e293b;
    padding: 24px;
    display: flex;
    justify-content: center;
    align-items: flex-start;
}
.wf-container {
    width: 1200px;
    background: #ffffff;
    border: 2px solid #cbd5e1;
    border-radius: 10px;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
    overflow: hidden;
}
.wf-header-bar {
    background: #0f172a;
    color: #ffffff;
    padding: 12px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2px solid #334155;
}
.wf-badge {
    background: #2563eb;
    color: #ffffff;
    font-size: 11px;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 4px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
.wf-wire-box {
    border: 1.5px dashed #94a3b8;
    background: #f8fafc;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #64748b;
    font-size: 13px;
    font-weight: 500;
    position: relative;
}
.wf-solid-box {
    border: 1px solid #cbd5e1;
    background: #ffffff;
    border-radius: 6px;
}
.wf-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 8px 16px;
    font-size: 12px;
    font-weight: 600;
    border-radius: 4px;
    border: 1px solid #94a3b8;
    background: #e2e8f0;
    color: #334155;
}
.wf-btn-primary {
    background: #2563eb;
    border-color: #1d4ed8;
    color: #ffffff;
}
.wf-btn-danger {
    background: #ef4444;
    border-color: #dc2626;
    color: #ffffff;
}
"""


def render_wireframe_home():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.nav-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 24px;
    background: #ffffff;
    border-bottom: 2px solid #e2e8f0;
}}
.hero-banner {{
    margin: 20px 24px;
    height: 240px;
    border: 2px dashed #3b82f6;
    background: #eff6ff;
    border-radius: 8px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 12px;
}}
.cat-strip {{
    display: flex;
    gap: 16px;
    padding: 0 24px 20px 24px;
}}
.cat-item {{
    flex: 1;
    height: 70px;
    border: 1.5px solid #cbd5e1;
    border-radius: 6px;
    background: #f8fafc;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 600;
    font-size: 13px;
    color: #475569;
}}
.prod-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 18px;
    padding: 0 24px 24px 24px;
}}
.prod-card {{
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 12px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    gap: 8px;
}}
.prod-thumb {{
    height: 140px;
    border: 1px dashed #94a3b8;
    background: #f1f5f9;
    border-radius: 4px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    color: #64748b;
}}
.footer-wf {{
    background: #0f172a;
    color: #94a3b8;
    padding: 20px 24px;
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    border-top: 1px solid #334155;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight: 700; font-size: 14px;">WIREFRAME 01: BẢN PHÁC THẢO TRANG CHỦ (HOMEPAGE)</div>
        <div class="wf-badge">CLIENT PORTAL / HOME_V1 & V2</div>
    </div>
    <div class="nav-bar">
        <div style="font-size: 18px; font-weight: 800; color: #2563eb;">🏸 BADMINTON SHOP</div>
        <div style="width: 450px; height: 38px; border: 1.5px solid #94a3b8; border-radius: 20px; display: flex; align-items: center; padding: 0 16px; color: #94a3b8; font-size: 13px;">
            🔍 Tìm kiếm vợt Yonex, Lining, Victor, cước đan...
        </div>
        <div style="display: flex; gap: 12px;">
            <div class="wf-btn">🛒 Giỏ hàng (2)</div>
            <div class="wf-btn wf-btn-primary">👤 Đăng nhập / Đăng ký</div>
        </div>
    </div>
    <div class="hero-banner">
        <div style="font-size: 20px; font-weight: 800; color: #1e3a8a;">[HERO BANNER & TRẮC NGHIỆM AI MATCHMAKER]</div>
        <div style="font-size: 13px; color: #3b82f6;">Khám phá cây vợt công thủ toàn diện hoàn hảo dựa trên lối đánh và lực cổ tay của bạn</div>
        <div class="wf-btn wf-btn-primary" style="padding: 10px 24px; font-size: 14px;">⚡ BẮT ĐẦU TRẮC NGHIỆM AI</div>
    </div>
    <div style="padding: 0 24px 10px 24px; font-weight: 700; font-size: 15px; color: #334155;">DANH MỤC SẢN PHẨM NỔI BẬT</div>
    <div class="cat-strip">
        <div class="cat-item">🏸 Vợt Cầu Lông (100)</div>
        <div class="cat-item">👟 Giày Cầu Lông (24)</div>
        <div class="cat-item">🧵 Cước Đan Yonex (16)</div>
        <div class="cat-item">🎒 Bao Vợt & Balo (18)</div>
        <div class="cat-item">👕 Trang Phục & Phụ Kiện</div>
    </div>
    <div style="padding: 0 24px 10px 24px; font-weight: 700; font-size: 15px; color: #334155;">TOP VỢT CẦU LÔNG CHUYÊN NGHIỆP</div>
    <div class="prod-grid">
        <div class="prod-card">
            <div class="prod-thumb">[ẢNH VỢT ASTROX 100ZZ]</div>
            <div style="font-weight: 700; font-size: 13px;">Yonex Astrox 100ZZ Kurenai</div>
            <div style="color: #dc2626; font-weight: 700; font-size: 14px;">4.250.000 đ</div>
            <div style="display: flex; gap: 6px;">
                <div class="wf-btn" style="flex: 1; font-size: 11px;">⚖ So sánh</div>
                <div class="wf-btn wf-btn-primary" style="flex: 1; font-size: 11px;">Mua ngay</div>
            </div>
        </div>
        <div class="prod-card">
            <div class="prod-thumb">[ẢNH VỢT NANOFLARE 1000Z]</div>
            <div style="font-weight: 700; font-size: 13px;">Yonex Nanoflare 1000Z Pro</div>
            <div style="color: #dc2626; font-weight: 700; font-size: 14px;">4.100.000 đ</div>
            <div style="display: flex; gap: 6px;">
                <div class="wf-btn" style="flex: 1; font-size: 11px;">⚖ So sánh</div>
                <div class="wf-btn wf-btn-primary" style="flex: 1; font-size: 11px;">Mua ngay</div>
            </div>
        </div>
        <div class="prod-card">
            <div class="prod-thumb">[ẢNH VỢT ARCSABER 11 PRO]</div>
            <div style="font-weight: 700; font-size: 13px;">Yonex Arcsaber 11 Pro</div>
            <div style="color: #dc2626; font-weight: 700; font-size: 14px;">3.950.000 đ</div>
            <div style="display: flex; gap: 6px;">
                <div class="wf-btn" style="flex: 1; font-size: 11px;">⚖ So sánh</div>
                <div class="wf-btn wf-btn-primary" style="flex: 1; font-size: 11px;">Mua ngay</div>
            </div>
        </div>
        <div class="prod-card">
            <div class="prod-thumb">[ẢNH VỢT LINING AXFORCE 90]</div>
            <div style="font-weight: 700; font-size: 13px;">Lining Axforce 90 Max Rồng</div>
            <div style="color: #dc2626; font-weight: 700; font-size: 14px;">4.500.000 đ</div>
            <div style="display: flex; gap: 6px;">
                <div class="wf-btn" style="flex: 1; font-size: 11px;">⚖ So sánh</div>
                <div class="wf-btn wf-btn-primary" style="flex: 1; font-size: 11px;">Mua ngay</div>
            </div>
        </div>
    </div>
    <div class="footer-wf">
        <div>HỆ THỐNG CỬA HÀNG BADMINTON SHOP — DỊCH VỤ CĂNG CƯỚC ĐIỆN TỬ YONEX CHUẨN QUỐC TẾ</div>
        <div>Hotline: 0987.654.321 | Cam kết 100% chính hãng có Serial Laser</div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_1_trang_chu.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=920)
    print("Rendered: wireframe_1_trang_chu.png")


def render_wireframe_login():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.login-wrap {{
    padding: 60px 24px;
    display: flex;
    justify-content: center;
    align-items: center;
}}
.login-box {{
    width: 480px;
    border: 2px solid #94a3b8;
    border-radius: 10px;
    padding: 32px;
    background: #ffffff;
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08);
    display: flex;
    flex-direction: column;
    gap: 18px;
}}
.input-group {{
    display: flex;
    flex-direction: column;
    gap: 6px;
}}
.input-label {{
    font-size: 13px;
    font-weight: 700;
    color: #334155;
}}
.input-box {{
    height: 42px;
    border: 1.5px solid #cbd5e1;
    border-radius: 6px;
    padding: 0 14px;
    display: flex;
    align-items: center;
    color: #64748b;
    font-size: 13px;
    background: #f8fafc;
}}
.security-note {{
    border: 1px dashed #f59e0b;
    background: #fffbeb;
    border-radius: 6px;
    padding: 10px 14px;
    font-size: 12px;
    color: #b45309;
    line-height: 1.4;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight: 700; font-size: 14px;">WIREFRAME 02: BẢN PHÁC THẢO CỔNG ĐĂNG NHẬP & XÁC THỰC (LOGIN)</div>
        <div class="wf-badge">BÀI 3: AUTHSERVLET & USERDAO</div>
    </div>
    <div class="login-wrap">
        <div class="login-box">
            <div style="text-align: center; margin-bottom: 8px;">
                <div style="font-size: 24px; font-weight: 800; color: #2563eb;">🏸 ĐĂNG NHẬP HỆ THỐNG</div>
                <div style="font-size: 13px; color: #64748b; margin-top: 4px;">Website Bán Vợt Cầu Lông & Dịch Vụ Badminton Shop</div>
            </div>
            <div class="security-note">
                🔒 <strong>Bảo vệ an ninh cao:</strong> Mật khẩu băm một chiều PBKDF2 210.000 vòng, khóa tạm 15 phút nếu nhập sai quá 5 lần liên tiếp (chống Brute-force).
            </div>
            <div class="input-group">
                <div class="input-label">Địa chỉ Email hoặc Tên đăng nhập:</div>
                <div class="input-box">admin@badmintonshop.vn / customer@gmail.com</div>
            </div>
            <div class="input-group">
                <div class="input-label">Mật khẩu:</div>
                <div class="input-box">••••••••••••••••</div>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; font-size: 12px;">
                <label style="display: flex; align-items: center; gap: 6px; color: #475569;">
                    <input type="checkbox" checked> Ghi nhớ phiên làm việc (Remember Me)
                </label>
                <a href="#" style="color: #2563eb; text-decoration: none; font-weight: 600;">Quên mật khẩu?</a>
            </div>
            <div class="wf-btn wf-btn-primary" style="height: 44px; font-size: 14px; font-weight: 700;">
                🚀 ĐĂNG NHẬP VÀO HỆ THỐNG
            </div>
            <div style="text-align: center; font-size: 13px; color: #64748b; border-top: 1px solid #e2e8f0; padding-top: 14px;">
                Chưa có tài khoản? <span style="color: #2563eb; font-weight: 700;">Đăng ký ngay (Yêu cầu >= 18 tuổi)</span>
            </div>
        </div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_2_dang_nhap.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=840)
    print("Rendered: wireframe_2_dang_nhap.png")


def render_wireframe_category_crud():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.layout-split {{
    display: flex;
    min-height: 600px;
}}
.sidebar {{
    width: 250px;
    background: #0f172a;
    color: #e2e8f0;
    padding: 20px 14px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    border-right: 1px solid #334155;
}}
.side-item {{
    padding: 10px 12px;
    border-radius: 6px;
    font-size: 13px;
    font-weight: 600;
    color: #94a3b8;
    display: flex;
    align-items: center;
    gap: 8px;
}}
.side-item.active {{
    background: #2563eb;
    color: #ffffff;
}}
.main-content {{
    flex: 1;
    padding: 24px;
    display: flex;
    flex-direction: column;
    gap: 18px;
}}
.top-action-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
}}
.crud-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
}}
.crud-table th {{
    background: #f1f5f9;
    color: #334155;
    font-weight: 700;
    text-align: left;
    padding: 12px;
    border-bottom: 2px solid #cbd5e1;
}}
.crud-table td {{
    padding: 12px;
    border-bottom: 1px solid #e2e8f0;
    color: #1e293b;
}}
.modal-preview {{
    border: 1.5px solid #2563eb;
    background: #f8fafc;
    border-radius: 8px;
    padding: 16px;
    margin-top: 10px;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight: 700; font-size: 14px;">WIREFRAME 03: PHÁC THẢO QUẢN LÝ DANH MỤC HÀNG HÓA (ADMIN CATEGORY CRUD)</div>
        <div class="wf-badge">BÀI 4: FULL CRUD CATEGORYDAO</div>
    </div>
    <div class="layout-split">
        <div class="sidebar">
            <div style="font-weight: 800; font-size: 15px; color: #ffffff; margin-bottom: 14px;">🏸 ADMIN COCKPIT</div>
            <div class="side-item">📊 Tổng quan Dashboard</div>
            <div class="side-item">📦 Quản lý Sản phẩm</div>
            <div class="side-item active">📂 Quản lý Danh mục (CRUD)</div>
            <div class="side-item">🛒 Quản lý Đơn hàng</div>
            <div class="side-item">🧵 Đan cước & Bảo hành</div>
            <div class="side-item">👥 Quản trị Người dùng</div>
            <div class="side-item">⚙ Cấu hình Hệ thống</div>
        </div>
        <div class="main-content">
            <div class="top-action-bar">
                <div>
                    <h2 style="font-size: 18px; font-weight: 800; color: #0f172a;">QUẢN TRỊ DANH MỤC SẢN PHẨM (CATEGORY)</h2>
                    <p style="font-size: 12px; color: #64748b; margin-top: 2px;">Quản lý toàn bộ nhóm hàng vợt cầu lông, giày thể thao và phụ kiện chính hãng</p>
                </div>
                <div style="display: flex; gap: 10px;">
                    <div style="height: 36px; border: 1px solid #cbd5e1; border-radius: 4px; padding: 0 12px; display: flex; align-items: center; font-size: 12px; color: #64748b; width: 220px;">
                        🔍 Lọc theo tên danh mục...
                    </div>
                    <div class="wf-btn wf-btn-primary">➕ Thêm Danh Mục Mới</div>
                </div>
            </div>

            <table class="crud-table">
                <thead>
                    <tr>
                        <th style="width: 60px;">MÃ</th>
                        <th>TÊN DANH MỤC</th>
                        <th>MÔ TẢ CHI TIẾT</th>
                        <th style="width: 130px;">SỐ SẢN PHẨM</th>
                        <th style="width: 100px;">TRẠNG THÁI</th>
                        <th style="width: 150px; text-align: center;">THAO TÁC</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>#1</strong></td>
                        <td><strong>Vợt Cầu Lông Yonex</strong></td>
                        <td>Dòng vợt cao cấp Astrox, Nanoflare, Arcsaber nhập khẩu Nhật Bản</td>
                        <td><span style="background: #dbeafe; color: #1e40af; padding: 2px 8px; border-radius: 4px; font-weight: 700;">64 Vợt</span></td>
                        <td><span style="color: #16a34a; font-weight: 700;">Hiển thị</span></td>
                        <td style="text-align: center;">
                            <button class="wf-btn" style="padding: 4px 8px; font-size: 11px;">✏ Sửa</button>
                            <button class="wf-btn wf-btn-danger" style="padding: 4px 8px; font-size: 11px;">🗑 Xóa</button>
                        </td>
                    </tr>
                    <tr>
                        <td><strong>#2</strong></td>
                        <td><strong>Vợt Cầu Lông Lining</strong></td>
                        <td>Dòng vợt công phá đỉnh cao Axforce, Halbertec, Aeronaut</td>
                        <td><span style="background: #dbeafe; color: #1e40af; padding: 2px 8px; border-radius: 4px; font-weight: 700;">22 Vợt</span></td>
                        <td><span style="color: #16a34a; font-weight: 700;">Hiển thị</span></td>
                        <td style="text-align: center;">
                            <button class="wf-btn" style="padding: 4px 8px; font-size: 11px;">✏ Sửa</button>
                            <button class="wf-btn wf-btn-danger" style="padding: 4px 8px; font-size: 11px;">🗑 Xóa</button>
                        </td>
                    </tr>
                    <tr>
                        <td><strong>#3</strong></td>
                        <td><strong>Cước Đan Vợt & Dây</strong></td>
                        <td>Cước trợ lực nổ Yonex BG65, BG80 Power, Aerobite, Nanogy 95</td>
                        <td><span style="background: #dbeafe; color: #1e40af; padding: 2px 8px; border-radius: 4px; font-weight: 700;">14 Loại</span></td>
                        <td><span style="color: #16a34a; font-weight: 700;">Hiển thị</span></td>
                        <td style="text-align: center;">
                            <button class="wf-btn" style="padding: 4px 8px; font-size: 11px;">✏ Sửa</button>
                            <button class="wf-btn wf-btn-danger" style="padding: 4px 8px; font-size: 11px;">🗑 Xóa</button>
                        </td>
                    </tr>
                    <tr>
                        <td><strong>#4</strong></td>
                        <td><strong>Giày Cầu Lông Chuyên Dụng</strong></td>
                        <td>Đế Power Cushion êm ái, bám sân tuyệt đối và bảo vệ cổ chân</td>
                        <td><span style="background: #dbeafe; color: #1e40af; padding: 2px 8px; border-radius: 4px; font-weight: 700;">18 Mẫu</span></td>
                        <td><span style="color: #16a34a; font-weight: 700;">Hiển thị</span></td>
                        <td style="text-align: center;">
                            <button class="wf-btn" style="padding: 4px 8px; font-size: 11px;">✏ Sửa</button>
                            <button class="wf-btn wf-btn-danger" style="padding: 4px 8px; font-size: 11px;">🗑 Xóa</button>
                        </td>
                    </tr>
                </tbody>
            </table>

            <div class="modal-preview">
                <div style="font-weight: 700; font-size: 13px; color: #1e40af; margin-bottom: 8px;">
                    📝 BIỂU MẪU DIALOG: THÊM / CẬP NHẬT DANH MỤC (MODAL FORM)
                </div>
                <div style="display: grid; grid-template-columns: 2fr 3fr 1fr; gap: 12px; align-items: center;">
                    <div style="height: 36px; border: 1px solid #94a3b8; border-radius: 4px; padding: 0 10px; display: flex; align-items: center; font-size: 12px; color: #334155;">
                        Tên danh mục: Vợt Cầu Lông Victor
                    </div>
                    <div style="height: 36px; border: 1px solid #94a3b8; border-radius: 4px; padding: 0 10px; display: flex; align-items: center; font-size: 12px; color: #334155;">
                        Mô tả: Dòng vợt DriveX, Thruster Ryuga tấn công cắm sân
                    </div>
                    <div class="wf-btn wf-btn-primary" style="height: 36px;">💾 Lưu Dữ Liệu</div>
                </div>
            </div>
        </div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_3_quan_ly_danh_muc.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=880)
    print("Rendered: wireframe_3_quan_ly_danh_muc.png")


def render_wireframe_product_detail():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.detail-grid {{
    display: grid;
    grid-template-columns: 5fr 7fr;
    gap: 30px;
    padding: 24px;
}}
.gallery-box {{
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    background: #f8fafc;
    height: 380px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 12px;
}}
.thumbs-strip {{
    display: flex;
    gap: 10px;
    margin-top: 12px;
}}
.thumb-mini {{
    width: 60px;
    height: 60px;
    border: 1.5px solid #cbd5e1;
    border-radius: 4px;
    background: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 10px;
    color: #64748b;
}}
.specs-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12.5px;
    margin: 12px 0;
}}
.specs-table td {{
    padding: 7px 10px;
    border-bottom: 1px solid #e2e8f0;
}}
.stringing-box {{
    border: 1.5px solid #3b82f6;
    background: #eff6ff;
    border-radius: 8px;
    padding: 14px;
    display: flex;
    flex-direction: column;
    gap: 10px;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight: 700; font-size: 14px;">WIREFRAME 04: BẢN PHÁC THẢO CHI TIẾT SẢN PHẨM & PHÒNG ĐAN CƯỚC (PRODUCT DETAIL)</div>
        <div class="wf-badge">BÀI 5: PHÁT THẢO GIAO DIỆN HỆ THỐNG</div>
    </div>
    <div class="detail-grid">
        <div>
            <div class="gallery-box">
                <div style="font-size: 40px;">🏸</div>
                <div style="font-weight: 700; color: #475569;">[KHUNG HIỂN THỊ ẢNH VỢT GÓC ĐỘ CAO]</div>
                <div style="font-size: 11px; color: #94a3b8;">Hỗ trợ Zoom kính lúp & Xem xoay 360 độ</div>
            </div>
            <div class="thumbs-strip">
                <div class="thumb-mini" style="border-color: #2563eb; font-weight: 700;">Ảnh 1</div>
                <div class="thumb-mini">Ảnh 2</div>
                <div class="thumb-mini">Ảnh 3</div>
                <div class="thumb-mini">Khung vợt</div>
                <div class="thumb-mini">Đũa vợt</div>
            </div>
        </div>
        <div style="display: flex; flex-direction: column; gap: 12px;">
            <div style="font-size: 22px; font-weight: 800; color: #0f172a;">VỢT CẦU LÔNG YONEX ASTROX 100ZZ KURENAI (CHÍNH HÃNG)</div>
            <div style="font-size: 12px; color: #64748b;">Mã sản phẩm: AX100ZZ | Thương hiệu: Yonex Japan | Tình trạng: Còn hàng (12 cây)</div>
            <div style="font-size: 24px; font-weight: 800; color: #dc2626;">4.250.000 đ <span style="font-size: 14px; color: #94a3b8; text-decoration: line-through;">4.600.000 đ</span></div>

            <table class="specs-table">
                <tr><td style="color: #64748b; width: 140px;">Trọng lượng / Cán cầm:</td><td><strong>4U (83g) / G5</strong></td></tr>
                <tr><td style="color: #64748b;">Độ cứng thân đũa:</td><td><strong>Extra Stiff (Rất cứng - Đũa siêu mỏng Hyper Slim)</strong></td></tr>
                <tr><td style="color: #64748b;">Điểm cân bằng:</td><td><strong>303mm (Nặng đầu - Chuyên đập công cầu)</strong></td></tr>
                <tr><td style="color: #64748b;">Mức căng lưới tối đa:</td><td><strong>28 LBS (12.7 kg)</strong></td></tr>
            </table>

            <div class="stringing-box">
                <div style="font-weight: 700; font-size: 13px; color: #1e40af;">🧵 TÙY CHỌN DỊCH VỤ CĂNG CƯỚC ĐIỆN TỬ YONEX (TẠI CHỖ):</div>
                <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px;">
                    <div style="border: 1px solid #94a3b8; background: #fff; padding: 6px; border-radius: 4px; font-size: 11px;">
                        Loại cước: <strong>Yonex BG65 Ti</strong>
                    </div>
                    <div style="border: 1px solid #94a3b8; background: #fff; padding: 6px; border-radius: 4px; font-size: 11px;">
                        Số ký căng: <strong>11.0 kg (24.2 LBS)</strong>
                    </div>
                    <div style="border: 1px solid #94a3b8; background: #fff; padding: 6px; border-radius: 4px; font-size: 11px;">
                        Kiểu xỏ: <strong>4 nút chuẩn Yonex</strong>
                    </div>
                </div>
            </div>

            <div style="display: flex; gap: 10px; margin-top: 8px;">
                <div class="wf-btn wf-btn-primary" style="flex: 2; height: 44px; font-size: 14px;">⚡ MUA NGAY (IDEMPOTENT ORDER)</div>
                <div class="wf-btn" style="flex: 1; height: 44px; font-size: 13px;">🛒 Thêm vào giỏ</div>
                <div class="wf-btn" style="height: 44px; font-size: 13px;">⚖ So sánh vợt</div>
            </div>
        </div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_4_chi_tiet_san_pham.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=840)
    print("Rendered: wireframe_4_chi_tiet_san_pham.png")


def render_wireframe_admin_dashboard():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.dash-layout {{
    display: flex;
    min-height: 600px;
}}
.sidebar {{
    width: 240px;
    background: #0f172a;
    color: #e2e8f0;
    padding: 20px 14px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    border-right: 1px solid #334155;
}}
.side-item {{
    padding: 10px 12px;
    border-radius: 6px;
    font-size: 13px;
    font-weight: 600;
    color: #94a3b8;
}}
.side-item.active {{
    background: #2563eb;
    color: #ffffff;
}}
.dash-main {{
    flex: 1;
    padding: 24px;
    display: flex;
    flex-direction: column;
    gap: 20px;
}}
.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
}}
.kpi-card {{
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 16px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    gap: 6px;
}}
.dash-charts {{
    display: grid;
    grid-template-columns: 7fr 5fr;
    gap: 16px;
}}
.chart-box {{
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 16px;
    background: #ffffff;
    height: 220px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    color: #64748b;
    font-size: 13px;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight: 700; font-size: 14px;">WIREFRAME 05: PHÁC THẢO BÀN LÀM VIỆC QUẢN TRỊ VIÊN (ADMIN DASHBOARD & KPI)</div>
        <div class="wf-badge">BÀI 5: PHÁT THẢO GIAO DIỆN HỆ THỐNG</div>
    </div>
    <div class="dash-layout">
        <div class="sidebar">
            <div style="font-weight: 800; font-size: 15px; color: #ffffff; margin-bottom: 14px;">🏸 BADMINTON ADMIN</div>
            <div class="side-item active">📊 Dashboard & Doanh thu</div>
            <div class="side-item">📦 Quản lý Sản phẩm (100)</div>
            <div class="side-item">📂 Quản lý Danh mục (CRUD)</div>
            <div class="side-item">🛒 Quản lý Đơn hàng (VietQR)</div>
            <div class="side-item">🧵 Kỹ thuật Căng cước</div>
            <div class="side-item">👥 Khách hàng & Thành viên</div>
            <div class="side-item">📑 Báo cáo Lãi/Lỗ P&L</div>
        </div>
        <div class="dash-main">
            <div>
                <h2 style="font-size: 18px; font-weight: 800; color: #0f172a;">EXECUTIVE COCKPIT — CHỈ SỐ VẬN HÀNH THỜI GIAN THỰC</h2>
                <p style="font-size: 12px; color: #64748b;">Tổng hợp số liệu kinh doanh, trạng thái đơn hàng và công nợ đối soát</p>
            </div>

            <div class="kpi-grid">
                <div class="kpi-card" style="border-top: 3px solid #2563eb;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 700;">TỔNG DOANH THU THÁNG</div>
                    <div style="font-size: 22px; font-weight: 800; color: #1e3a8a;">482.500.000 đ</div>
                    <div style="font-size: 11px; color: #16a34a;">▲ +18.4% so với tháng trước</div>
                </div>
                <div class="kpi-card" style="border-top: 3px solid #16a34a;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 700;">ĐƠN HÀNG HOÀN TẤT</div>
                    <div style="font-size: 22px; font-weight: 800; color: #15803d;">348 Đơn</div>
                    <div style="font-size: 11px; color: #64748b;">Tỷ lệ giao thành công 98.2%</div>
                </div>
                <div class="kpi-card" style="border-top: 3px solid #f59e0b;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 700;">ĐƠN CẦN ĐAN CƯỚC</div>
                    <div style="font-size: 22px; font-weight: 800; color: #b45309;">24 Cây vợt</div>
                    <div style="font-size: 11px; color: #b45309;">Kỹ thuật viên đang xử lý</div>
                </div>
                <div class="kpi-card" style="border-top: 3px solid #dc2626;">
                    <div style="font-size: 11px; color: #64748b; font-weight: 700;">CHỜ DUYỆT VIETQR</div>
                    <div style="font-size: 22px; font-weight: 800; color: #b91c1c;">8 Giao dịch</div>
                    <div style="font-size: 11px; color: #b91c1c;">Cần đối soát công nợ</div>
                </div>
            </div>

            <div class="dash-charts">
                <div class="chart-box">
                    <div style="font-weight: 700; color: #334155; margin-bottom: 8px;">📈 BIỂU ĐỒ DOANH THU THEO TUẦN (CHART WIREFRAME)</div>
                    <div style="width: 90%; height: 120px; border: 1.5px dashed #94a3b8; background: #f8fafc; display: flex; align-items: center; justify-content: center; font-size: 12px;">
                        [Biểu đồ đường SVG: Xu hướng tăng trưởng doanh thu 7 ngày gần nhất]
                    </div>
                </div>
                <div class="chart-box">
                    <div style="font-weight: 700; color: #334155; margin-bottom: 8px;">🥧 CƠ CẤU DOANH MỤC SẢN PHẨM</div>
                    <div style="width: 90%; height: 120px; border: 1.5px dashed #94a3b8; background: #f8fafc; display: flex; align-items: center; justify-content: center; font-size: 12px;">
                        [Biểu đồ tròn Donut: Vợt 62%, Cước 18%, Giày 14%, Khác 6%]
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_5_admin_dashboard.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=860)
    print("Rendered: wireframe_5_admin_dashboard.png")


def render_wireframe_catalog_filter():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.catalog-layout {{
    display: flex;
    padding: 20px 24px;
    gap: 20px;
}}
.filter-sidebar {{
    width: 280px;
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 16px;
    background: #ffffff;
}}
.filter-group {{
    margin-bottom: 16px;
    padding-bottom: 12px;
    border-bottom: 1px dashed #cbd5e1;
}}
.filter-title {{
    font-size: 13px;
    font-weight: 700;
    color: #1e293b;
    margin-bottom: 8px;
}}
.filter-option {{
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    color: #475569;
    margin-bottom: 5px;
}}
.catalog-content {{
    flex: 1;
}}
.catalog-topbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 14px;
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    margin-bottom: 16px;
}}
.prod-grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
}}
.wf-card {{
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 12px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    gap: 8px;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight:700;">WIREFRAME 06: CỬA HÀNG & BỘ LỌC ĐA TIÊU CHÍ (product_list_v2.jsp)</div>
        <div class="wf-badge">100 SẢN PHẨM • LỌC THEO THƯƠNG HIỆU, LBS & LỐI ĐÁNH</div>
    </div>
    <div class="catalog-layout">
        <div class="filter-sidebar">
            <div style="font-weight: 800; color: #1e3a8a; margin-bottom: 12px;">🔍 BỘ LỌC TÌM KIẾM</div>
            <div class="filter-group">
                <div class="filter-title">HÃNG VỢT CHÍNH HÃNG</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Yonex (42 mẫu)</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Victor (28 mẫu)</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Li-Ning (22 mẫu)</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Mizuno & Apacs</div>
            </div>
            <div class="filter-group">
                <div class="filter-title">TRỌNG LƯỢNG & CÁN VỢT</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> 3U (85 - 89g) • Đầm tay</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> 4U (80 - 84g) • Toàn diện</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> 5U (75 - 79g) • Siêu nhẹ</div>
            </div>
            <div class="filter-group">
                <div class="filter-title">LỐI ĐÁNH SỞ TRƯỜNG</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Tấn công mạnh mẽ (Head Heavy)</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Phản tạt phòng thủ (Head Light)</div>
                <div class="filter-option"><span style="width:14px;height:14px;border:1.5px solid #64748b;display:inline-block;"></span> Công thủ toàn diện (Even Balance)</div>
            </div>
            <div style="background: #2563eb; color: #fff; text-align: center; padding: 8px; border-radius: 4px; font-size: 12px; font-weight: 700;">ÁP DỤNG BỘ LỌC</div>
        </div>
        <div class="catalog-content">
            <div class="catalog-topbar">
                <div style="font-size: 12px; color: #475569;">Hiển thị <b>100 sản phẩm</b> vợt cầu lông chính hãng</div>
                <div style="font-size: 12px; color: #475569; display: flex; gap: 8px; align-items: center;">
                    Sắp xếp: 
                    <span style="border:1px solid #cbd5e1; padding: 4px 10px; border-radius: 4px; background:#fff;">Giá: Thấp đến Cao ▼</span>
                </div>
            </div>
            <div class="prod-grid-3">
                <div class="wf-card">
                    <div style="height: 120px; border: 1.5px dashed #94a3b8; background: #f8fafc; display: flex; align-items: center; justify-content: center; font-size: 11px;">[ẢNH VỢT YONEX ASTROX 100ZZ]</div>
                    <div style="font-size: 11px; color: #2563eb; font-weight: 700;">YONEX JAPAN</div>
                    <div style="font-size: 13px; font-weight: 700; color: #1e293b;">Vợt Yonex Astrox 100ZZ Kurenai</div>
                    <div style="font-size: 11px; color: #64748b;">3U/4U • Sức căng: 20-28 lbs</div>
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-top: 4px;">
                        <span style="font-size: 13px; font-weight: 800; color: #b91c1c;">4.250.000 đ</span>
                        <span style="background: #0f172a; color:#fff; font-size: 10px; padding: 4px 8px; border-radius: 4px;">+ Giỏ hàng</span>
                    </div>
                </div>
                <div class="wf-card">
                    <div style="height: 120px; border: 1.5px dashed #94a3b8; background: #f8fafc; display: flex; align-items: center; justify-content: center; font-size: 11px;">[ẢNH VỢT VICTOR THRUSTER F CLAW]</div>
                    <div style="font-size: 11px; color: #2563eb; font-weight: 700;">VICTOR TAIWAN</div>
                    <div style="font-size: 13px; font-weight: 700; color: #1e293b;">Vợt Victor Thruster F Claw Tai Tzu Ying</div>
                    <div style="font-size: 11px; color: #64748b;">4U-G5 • Sức căng: 20-31 lbs</div>
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-top: 4px;">
                        <span style="font-size: 13px; font-weight: 800; color: #b91c1c;">3.950.000 đ</span>
                        <span style="background: #0f172a; color:#fff; font-size: 10px; padding: 4px 8px; border-radius: 4px;">+ Giỏ hàng</span>
                    </div>
                </div>
                <div class="wf-card">
                    <div style="height: 120px; border: 1.5px dashed #94a3b8; background: #f8fafc; display: flex; align-items: center; justify-content: center; font-size: 11px;">[ẢNH VỢT LI-NING AXFORCE 90 DRAGON]</div>
                    <div style="font-size: 11px; color: #2563eb; font-weight: 700;">LI-NING CHINA</div>
                    <div style="font-size: 13px; font-weight: 700; color: #1e293b;">Vợt Li-Ning Axforce 90 Dragon Max</div>
                    <div style="font-size: 11px; color: #64748b;">3U/4U • Sức căng: 20-30 lbs</div>
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-top: 4px;">
                        <span style="font-size: 13px; font-weight: 800; color: #b91c1c;">4.600.000 đ</span>
                        <span style="background: #0f172a; color:#fff; font-size: 10px; padding: 4px 8px; border-radius: 4px;">+ Giỏ hàng</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_6_cua_hang_bo_loc.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=840)
    print("Rendered: wireframe_6_cua_hang_bo_loc.png")


def render_wireframe_compare():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.comp-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
}}
.comp-table th, .comp-table td {{
    border: 1px solid #cbd5e1;
    padding: 12px 14px;
    font-size: 12.5px;
}}
.comp-table th {{
    background: #0f172a;
    color: #ffffff;
    text-align: center;
}}
.comp-table td:first-child {{
    background: #f8fafc;
    font-weight: 700;
    color: #334155;
    width: 220px;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight:700;">WIREFRAME 07: SO SÁNH ĐỐI ĐẦU THÔNG SỐ VỢT (compare_v2.jsp)</div>
        <div class="wf-badge">SO SÁNH 3 CÂY VỢT • ĐIỂM CÂN BẰNG, LBS & ĐỘ CỨNG THÂN</div>
    </div>
    <div style="padding: 24px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 16px;">
            <div style="font-size: 16px; font-weight: 800; color: #1e3a8a;">⚔️ BẢNG ĐỐI CHIẾU THÔNG SỐ THỰC CHIẾN</div>
            <div style="font-size: 12px; background: #e0f2fe; color: #0369a1; padding: 6px 12px; border-radius: 4px; font-weight: 600;">+ Thêm vợt thứ 4 vào so sánh</div>
        </div>
        <table class="comp-table">
            <tr>
                <th>TIÊU CHÍ KỸ THUẬT</th>
                <th>YONEX ASTROX 100ZZ</th>
                <th>VICTOR THRUSTER F CLAW</th>
                <th>LI-NING AXFORCE 90</th>
            </tr>
            <tr>
                <td>Hình ảnh sản phẩm</td>
                <td style="text-align:center;"><div style="height:90px; border:1px dashed #94a3b8; background:#f8fafc; display:flex; align-items:center; justify-content:center;">[ẢNH YONEX 100ZZ]</div></td>
                <td style="text-align:center;"><div style="height:90px; border:1px dashed #94a3b8; background:#f8fafc; display:flex; align-items:center; justify-content:center;">[ẢNH VICTOR TK-F]</div></td>
                <td style="text-align:center;"><div style="height:90px; border:1px dashed #94a3b8; background:#f8fafc; display:flex; align-items:center; justify-content:center;">[ẢNH AXFORCE 90]</div></td>
            </tr>
            <tr>
                <td>Giá niêm yết chính hãng</td>
                <td style="text-align:center; font-weight:700; color:#b91c1c;">4.250.000 đ</td>
                <td style="text-align:center; font-weight:700; color:#b91c1c;">3.950.000 đ</td>
                <td style="text-align:center; font-weight:700; color:#b91c1c;">4.600.000 đ</td>
            </tr>
            <tr>
                <td>Trọng lượng & Chu vi cán</td>
                <td style="text-align:center;">3U/4U - G5</td>
                <td style="text-align:center;">4U - G5</td>
                <td style="text-align:center;">3U/4U - G5</td>
            </tr>
            <tr>
                <td>Điểm cân bằng (Balance)</td>
                <td style="text-align:center; font-weight:700; color:#2563eb;">305 mm (Nặng đầu)</td>
                <td style="text-align:center; font-weight:700; color:#2563eb;">300 mm (Hơi nặng đầu)</td>
                <td style="text-align:center; font-weight:700; color:#2563eb;">308 mm (Siêu nặng đầu)</td>
            </tr>
            <tr>
                <td>Độ cứng thân vợt (Flex)</td>
                <td style="text-align:center;">Rất cứng (Extra Stiff)</td>
                <td style="text-align:center;">Cứng vừa (Medium Stiff)</td>
                <td style="text-align:center;">Cứng (Stiff)</td>
            </tr>
            <tr>
                <td>Sức căng tối đa (Max Tension)</td>
                <td style="text-align:center;">28 lbs (~12.7 kg)</td>
                <td style="text-align:center;">31 lbs (~14.0 kg)</td>
                <td style="text-align:center;">30 lbs (~13.6 kg)</td>
            </tr>
            <tr>
                <td>Lối đánh khuyến nghị</td>
                <td style="text-align:center;">Tấn công đập cầu uy lực</td>
                <td style="text-align:center;">Điều cầu & Phản tạt nhanh</td>
                <td style="text-align:center;">Đập cầu cắm sân đỉnh cao</td>
            </tr>
        </table>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_7_so_sanh_vot.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=840)
    print("Rendered: wireframe_7_so_sanh_vot.png")


def render_wireframe_cart_checkout():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.chk-layout {{
    display: flex;
    padding: 24px;
    gap: 24px;
}}
.chk-left {{
    flex: 1.2;
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 20px;
    background: #ffffff;
}}
.chk-right {{
    flex: 0.8;
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 20px;
    background: #f8fafc;
}}
.field-box {{
    margin-bottom: 12px;
}}
.field-label {{
    font-size: 12px;
    font-weight: 700;
    color: #475569;
    margin-bottom: 4px;
}}
.field-input {{
    width: 100%;
    height: 38px;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 0 10px;
    background: #fff;
    font-size: 12.5px;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight:700;">WIREFRAME 08: GIỎ HÀNG & THANH TOÁN VIETQR 24/7 (checkout_v2.jsp)</div>
        <div class="wf-badge">GIAO DỊCH ACID • QUÉT MÃ VIETQR ĐỘNG KHỚP SỐ TIỀN</div>
    </div>
    <div class="chk-layout">
        <div class="chk-left">
            <div style="font-size: 15px; font-weight: 800; color: #1e3a8a; margin-bottom: 16px;">📦 THÔNG TIN GIAO HÀNG (34 TỈNH THÀNH)</div>
            <div style="display:flex; gap:12px;">
                <div class="field-box" style="flex:1;">
                    <div class="field-label">Họ và Tên người nhận *</div>
                    <div class="field-input" style="line-height:38px;">Nguyễn Văn A</div>
                </div>
                <div class="field-box" style="flex:1;">
                    <div class="field-label">Số điện thoại liên hệ *</div>
                    <div class="field-input" style="line-height:38px;">0987 654 321</div>
                </div>
            </div>
            <div class="field-box">
                <div class="field-label">Địa chỉ nhận hàng chi tiết *</div>
                <div class="field-input" style="line-height:38px;">Số 123 Đường Nguyễn Văn Linh, Quận 7, TP. Hồ Chí Minh</div>
            </div>
            <div style="font-size: 15px; font-weight: 800; color: #1e3a8a; margin: 18px 0 12px 0;">💳 PHƯƠNG THỨC THANH TOÁN</div>
            <div style="border: 2px solid #2563eb; background:#eff6ff; padding: 12px; border-radius: 6px; margin-bottom: 10px; display:flex; align-items:center; gap:10px;">
                <input type="radio" checked>
                <div>
                    <div style="font-size: 13px; font-weight: 700; color: #1e3a8a;">Chuyển khoản VietQR NAPAS 24/7 (Khuyên dùng)</div>
                    <div style="font-size: 11px; color: #64748b;">Hệ thống tự động sinh mã QR động kèm số tiền và nội dung đơn</div>
                </div>
            </div>
            <div style="border: 1px solid #cbd5e1; background:#fff; padding: 12px; border-radius: 6px; display:flex; align-items:center; gap:10px;">
                <input type="radio">
                <div>
                    <div style="font-size: 13px; font-weight: 700; color: #334155;">Thanh toán khi nhận hàng (COD)</div>
                    <div style="font-size: 11px; color: #64748b;">Kiểm tra hàng trước khi thanh toán tiền mặt cho shipper</div>
                </div>
            </div>
        </div>
        <div class="chk-right">
            <div style="font-size: 15px; font-weight: 800; color: #1e3a8a; margin-bottom: 16px;">🧾 TÓM TẮT ĐƠN HÀNG</div>
            <div style="display:flex; justify-content:space-between; margin-bottom: 8px; font-size: 12.5px;">
                <span>Vợt Yonex Astrox 100ZZ (x1)</span>
                <span style="font-weight:700;">4.250.000 đ</span>
            </div>
            <div style="display:flex; justify-content:space-between; margin-bottom: 8px; font-size: 11.5px; color:#64748b;">
                <span>+ Căng cước Yonex BG66 (11.0 kg)</span>
                <span>180.000 đ</span>
            </div>
            <div style="display:flex; justify-content:space-between; margin-bottom: 12px; font-size: 12.5px; color:#16a34a;">
                <span>Voucher giảm giá (BADMINTON50)</span>
                <span>- 50.000 đ</span>
            </div>
            <div style="border-top: 1.5px dashed #cbd5e1; padding-top: 10px; display:flex; justify-content:space-between; font-size: 15px; font-weight: 800; color: #b91c1c; margin-bottom: 16px;">
                <span>TỔNG THANH TOÁN:</span>
                <span>4.380.000 đ</span>
            </div>
            <div style="text-align:center; border: 1.5px dashed #94a3b8; background:#fff; padding: 14px; border-radius: 6px;">
                <div style="font-size: 11px; color: #64748b; font-weight:700; margin-bottom: 6px;">MÃ VIETQR ĐỘNG TỰ ĐỘNG KHỚP SỐ TIỀN</div>
                <div style="width: 120px; height: 120px; border: 2px solid #0f172a; margin: 0 auto; display:flex; align-items:center; justify-content:center; font-size: 10px;">[MÃ QR VIETQR 4.380.000 Đ]</div>
                <div style="font-size: 11px; color: #2563eb; font-weight:700; margin-top: 6px;">Nội dung: BDSHOP DH8829</div>
            </div>
            <div style="margin-top: 16px; background:#16a34a; color:#fff; text-align:center; padding: 12px; font-weight:800; font-size:13px; border-radius:6px;">XÁC NHẬN ĐẶT HÀNG</div>
        </div>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_8_gio_hang_checkout.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=840)
    print("Rendered: wireframe_8_gio_hang_checkout.png")


def render_wireframe_technician():
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{WIREFRAME_BASE_CSS}
.tech-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 16px;
}}
.tech-table th, .tech-table td {{
    border: 1px solid #cbd5e1;
    padding: 10px 12px;
    font-size: 12px;
}}
.tech-table th {{
    background: #0f172a;
    color: #ffffff;
    text-align: left;
}}
</style>
</head>
<body>
<div class="wf-container">
    <div class="wf-header-bar">
        <div style="font-weight:700;">WIREFRAME 09: BÀN LÀM VIỆC KỸ THUẬT VIÊN CĂNG CƯỚC (/technician/workbench_v2.jsp)</div>
        <div class="wf-badge">PHÂN HỆ KỸ THUẬT • HÀNG ĐỢI ĐAN VỢT & THẨM ĐỊNH BẢO HÀNH LASER</div>
    </div>
    <div style="padding: 24px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div style="font-size: 16px; font-weight: 800; color: #1e3a8a;">🛠️ HÀNG ĐỢI CĂNG CƯỚC VỢT CẦU LÔNG (STRINGING QUEUE)</div>
                <div style="font-size: 12px; color: #64748b;">Kỹ thuật viên đang trực máy: <b>Nguyễn Văn Phong (KT01)</b> • Máy căng điện tử Victor C-7032PRO</div>
            </div>
            <div style="display:flex; gap:10px;">
                <span style="background:#22c55e; color:#fff; padding:6px 14px; border-radius:4px; font-size:12px; font-weight:700;">+ Tiếp nhận vợt mới</span>
            </div>
        </div>
        <table class="tech-table">
            <tr>
                <th>MÃ PHIẾU</th>
                <th>CÂY VỢT</th>
                <th>LỰC CĂNG (LBS/KG)</th>
                <th>LOẠI CƯỚC</th>
                <th>KIỂU ĐAN</th>
                <th>KHÁCH HÀNG</th>
                <th>TRẠNG THÁI</th>
                <th>THAO TÁC</th>
            </tr>
            <tr>
                <td><b>#CC-2026-101</b></td>
                <td>Yonex Astrox 100ZZ (3U)</td>
                <td><b style="color:#b91c1c;">26.5 lbs (12.0 kg)</b></td>
                <td>Yonex BG66 Ultimax (Vàng)</td>
                <td>4 nút Yonex chuẩn thi đấu</td>
                <td>Nguyễn Tiến Đạt</td>
                <td><span style="background:#fef08a; color:#854d0e; padding:3px 8px; border-radius:4px; font-weight:700;">ĐANG CĂNG</span></td>
                <td><span style="background:#2563eb; color:#fff; padding:3px 8px; border-radius:4px;">Hoàn thành</span></td>
            </tr>
            <tr>
                <td><b>#CC-2026-102</b></td>
                <td>Victor Thruster F Claw (4U)</td>
                <td><b style="color:#b91c1c;">25.0 lbs (11.3 kg)</b></td>
                <td>Victor VBS-66 Nano (Trắng)</td>
                <td>4 nút chuẩn BWF</td>
                <td>Lê Hoàng M</td>
                <td><span style="background:#fed7aa; color:#9a3412; padding:3px 8px; border-radius:4px; font-weight:700;">CHỜ ĐAN</span></td>
                <td><span style="background:#0f172a; color:#fff; padding:3px 8px; border-radius:4px;">Nhận máy</span></td>
            </tr>
            <tr>
                <td><b>#CC-2026-103</b></td>
                <td>Li-Ning Axforce 90 Dragon (3U)</td>
                <td><b style="color:#b91c1c;">28.0 lbs (12.7 kg)</b></td>
                <td>Li-Ning No.1 Boost (Đỏ)</td>
                <td>2 nút truyền thống</td>
                <td>Trần Văn B</td>
                <td><span style="background:#bbf7d0; color:#166534; padding:3px 8px; border-radius:4px; font-weight:700;">ĐÃ XONG</span></td>
                <td><span style="background:#16a34a; color:#fff; padding:3px 8px; border-radius:4px;">Giao khách</span></td>
            </tr>
        </table>
    </div>
</div>
</body>
</html>"""
    out_file = _OUT_DIR / "wireframe_9_technician_dan_vot.png"
    render_html_to_png(html_content, str(out_file), width=1280, height=720)
    print("Rendered: wireframe_9_technician_dan_vot.png")


def main():
    print("=== RENDERING LAB 4 WIREFRAMES ===")
    render_wireframe_home()
    render_wireframe_login()
    render_wireframe_category_crud()
    render_wireframe_product_detail()
    render_wireframe_admin_dashboard()
    render_wireframe_catalog_filter()
    render_wireframe_compare()
    render_wireframe_cart_checkout()
    render_wireframe_technician()
    print("ALL 9 WIREFRAMES RENDERED SUCCESSFULLY!")


if __name__ == "__main__":
    main()

