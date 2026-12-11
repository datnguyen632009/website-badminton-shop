# -*- coding: utf-8 -*-
"""Generate 16 authentic JSP-matched UI mockups (H31..46) and 14 VS Code CodeSnap dark code snapshots
for Chương II Mục 3 and Chương III of Báo Cáo JAVA1.docx."""

import html
import os
import pathlib
import re
import subprocess
import tempfile
import time

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.abspath(os.path.join(_SCRIPT_DIR, "..", ".."))
OUT_DIR = os.path.join(_SCRIPT_DIR, "figures")
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def render_html_to_png(html_str, out_png, width=1280, height=1150):
    if not os.path.isfile(EDGE_EXE):
        raise FileNotFoundError(f"Microsoft Edge not found at: {EDGE_EXE}")
    abs_png = os.path.abspath(out_png)
    if os.path.isfile(abs_png) and os.path.getsize(abs_png) > 10000 and (time.time() - os.path.getmtime(abs_png) < 900):
        print(f"Skipping recently updated {os.path.basename(out_png)}")
        return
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
        for _ in range(160):
            time.sleep(0.5)
            if os.path.isfile(abs_png) and os.path.getsize(abs_png) > 1000:
                break
            if proc.poll() is not None:
                break
        try:
            proc.kill()
        except Exception:
            pass
        if not os.path.isfile(abs_png) or os.path.getsize(abs_png) < 1000:
            raise RuntimeError(f"Edge screenshot failed ({out_png})")


UI_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Segoe UI', Roboto, Arial, sans-serif; background: #f8fafc; color: #0f172a; }
.browser-frame { width: 1280px; min-height: 1050px; background: #ffffff; display: flex; flex-direction: column; border: 1px solid #cbd5e1; }
.chrome-bar { height: 34px; background: #e2e8f0; display: flex; align-items: center; padding: 0 14px; gap: 10px; border-bottom: 1px solid #cbd5e1; flex-shrink: 0; }
.dots { display: flex; gap: 6px; }
.dot { width: 10px; height: 10px; border-radius: 50%; }
.url-pill { flex: 1; background: #fff; border-radius: 6px; padding: 3px 12px; font-size: 11.5px; color: #334155; border: 1px solid #cbd5e1; font-family: Consolas, monospace; }
.ver-badge { font-size: 10.5px; font-weight: 700; padding: 3px 10px; border-radius: 99px; background: #059669; color: #fff; }
.topbar { height: 28px; background: #0f172a; color: #cbd5e1; font-size: 11px; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; flex-shrink: 0; }
.topbar span b { color: #fb923c; }
.nav { height: 52px; background: #ffffff; border-bottom: 2px solid #e2e8f0; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; flex-shrink: 0; gap: 14px; }
.brand { font-size: 17px; font-weight: 900; color: #059669; letter-spacing: 0.3px; white-space: nowrap; }
.brand span { color: #0f172a; font-size: 12px; font-weight: 700; display: block; line-height: 1; }
.search-box { width: 250px; background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 99px; padding: 5px 12px; font-size: 11.5px; color: #64748b; }
.nav-links { display: flex; gap: 14px; font-size: 12px; color: #334155; font-weight: 600; white-space: nowrap; }
.nav-links .active { color: #059669; font-weight: 800; border-bottom: 2px solid #059669; padding-bottom: 2px; }
.nav-right { display: flex; gap: 8px; align-items: center; font-size: 11.5px; white-space: nowrap; }
.btn { display: inline-block; padding: 5px 11px; border-radius: 7px; font-weight: 700; font-size: 11.5px; border: 1px solid #cbd5e1; background: #fff; color: #0f172a; text-align: center; cursor: pointer; }
.btn-emerald { background: #059669; border-color: #059669; color: #fff; }
.btn-dark { background: #0f172a; border-color: #0f172a; color: #fff; }
.btn-orange { background: #ea580c; border-color: #ea580c; color: #fff; }
.btn-blue { background: #2563eb; border-color: #2563eb; color: #fff; }
.btn-red { background: #dc2626; border-color: #dc2626; color: #fff; }
.main { flex: 1; padding: 14px 24px; overflow: hidden; background: #f8fafc; display: flex; flex-direction: column; gap: 10px; }
.card { background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 11px 14px; box-shadow: 0 1px 3px rgba(15,23,42,0.04); }
.card-title { font-size: 13px; font-weight: 800; color: #0f172a; margin-bottom: 7px; display: flex; justify-content: space-between; align-items: center; }
.badge { display: inline-block; padding: 2px 7px; border-radius: 99px; font-size: 10.5px; font-weight: 700; }
.bg-green { background: #dcfce7; color: #166534; }
.bg-blue { background: #dbeafe; color: #1e40af; }
.bg-amber { background: #fef3c7; color: #92400e; }
.bg-red { background: #fee2e2; color: #991b1b; }
.bg-slate { background: #e2e8f0; color: #334155; }
.wf-img { background: repeating-linear-gradient(135deg, #f8fafc, #f8fafc 8px, #e2e8f0 8px, #e2e8f0 9px); border: 1.5px dashed #94a3b8; border-radius: 8px; display: flex; align-items: center; justify-content: center; color: #475569; font-size: 11px; font-weight: 700; text-align: center; padding: 6px; }
.inp { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 5px 9px; font-size: 11.5px; color: #334155; width: 100%; }
.lbl { font-size: 11px; font-weight: 700; color: #334155; margin-bottom: 3px; display: block; }
table.tbl { width: 100%; border-collapse: collapse; font-size: 11.5px; }
table.tbl th { background: #f1f5f9; text-align: left; padding: 6px 8px; border-bottom: 2px solid #cbd5e1; color: #1e293b; font-weight: 700; font-size: 11px; }
table.tbl td { padding: 6px 8px; border-bottom: 1px solid #e2e8f0; color: #334155; vertical-align: middle; }
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.admin-shell { flex: 1; display: grid; grid-template-columns: 225px 1fr; overflow: hidden; }
.admin-side { background: linear-gradient(180deg, #0b1329 0%, #0f172a 100%); color: #cbd5e1; padding: 12px 10px; display: flex; flex-direction: column; gap: 4px; font-size: 11.5px; }
.admin-side .s-brand { color: #10b981; font-weight: 900; font-size: 13px; padding: 4px 8px 10px; border-bottom: 1px solid rgba(255,255,255,0.1); margin-bottom: 4px; }
.admin-side .s-item { padding: 5px 9px; border-radius: 6px; color: #cbd5e1; font-weight: 500; }
.admin-side .s-item.active { background: #059669; color: #fff; font-weight: 700; }
.admin-body { display: flex; flex-direction: column; overflow: hidden; background: #f8fafc; }
.admin-hdr { height: 44px; background: #fff; border-bottom: 1px solid #e2e8f0; display: flex; align-items: center; justify-content: space-between; padding: 0 18px; font-size: 12px; flex-shrink: 0; }
.cust-shell { flex: 1; display: grid; grid-template-columns: 235px 1fr; gap: 14px; padding: 14px 24px; background: #f8fafc; overflow: hidden; }
.cust-side { background: #fff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 12px; display: flex; flex-direction: column; gap: 5px; font-size: 11.5px; }
.cust-side .m-item { padding: 5px 9px; border-radius: 6px; color: #334155; font-weight: 600; }
.cust-side .m-item.active { background: #ecfdf5; color: #059669; border-left: 3px solid #059669; font-weight: 800; }
"""


def _browser_shell(url_path, ver_badge, inner_html):
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><style>{UI_CSS}</style></head>
<body>
<div class="browser-frame">
  <div class="chrome-bar">
    <div class="dots"><div class="dot" style="background:#ef4444"></div><div class="dot" style="background:#f59e0b"></div><div class="dot" style="background:#22c55e"></div></div>
    <div class="url-pill">http://localhost:8080/badmintonshop{html.escape(url_path)}</div>
    <div class="ver-badge">{html.escape(ver_badge)}</div>
  </div>
  {inner_html}
</div>
</body></html>"""


def _client_header(active_key="home", user_label="Tài khoản | Đăng nhập", cart_cnt="2"):
    nav = [
        ("home", "Trang chủ"),
        ("products", "Sản phẩm"),
        ("discount", "Sale 50% HOT"),
        ("compare", "So sánh"),
        ("invoice", "Tra cứu HĐ"),
        ("explore", "Khám phá"),
    ]
    nav_html = "".join(f'<div class="{"active" if k == active_key else ""}">{lbl}</div>' for k, lbl in nav)
    return f"""
  <div class="topbar">
    <div>Hiệu Ứng 2026 HOT &nbsp;|&nbsp; Showroom Đà Nẵng &nbsp;|&nbsp; Tra cứu đơn &nbsp;|&nbsp; Bảo hành Laser</div>
    <div>Hotline Tư Vấn: <b>0914.340.309</b> &nbsp;|&nbsp; datnguyen632009@gmail.com &nbsp;|&nbsp; V1 Sáng / V2 Tối</div>
  </div>
  <div class="nav">
    <div class="brand">SMASH VIP 2026<span>Badminton Store</span></div>
    <div class="search-box">Tìm vợt Yonex, Victor, Li-Ning... (/search)</div>
    <div class="nav-links">{nav_html}</div>
    <div class="nav-right">
      <div class="btn">V1 / V2</div>
      <div class="btn">{html.escape(user_label)}</div>
      <div class="btn btn-emerald">Giỏ hàng ({cart_cnt})</div>
    </div>
  </div>"""


def _client_footer():
    return """
  <div style="background:#0f172a;color:#94a3b8;padding:16px 24px;border-top:2px solid #334155;margin-top:auto;">
    <div style="display:grid;grid-template-columns:1.6fr 1fr 1fr 1fr;gap:20px;font-size:11px;">
      <div>
        <div style="font-size:12.5px;font-weight:800;color:#10b981;margin-bottom:4px;">🏸 SMASH VIP 2026 - BADMINTON SHOP</div>
        <div style="color:#cbd5e1;line-height:1.4;">Hệ thống phân phối vợt cầu lông chính hãng: Yonex, Victor, Li-Ning, Mizuno. Dịch vụ căng cước máy điện tử chuẩn BWF.</div>
        <div style="margin-top:6px;color:#94a3b8;">📍 120 Nguyễn Văn Linh, Q. Hải Châu, TP. Đà Nẵng</div>
        <div style="color:#94a3b8;">📞 Hotline: 0914.340.309 | Email: datnguyen632009@gmail.com</div>
      </div>
      <div>
        <div style="font-weight:800;color:#fff;margin-bottom:6px;text-transform:uppercase;">VỀ CHÚNG TÔI</div>
        <div style="margin-bottom:3px;">Hệ thống Showroom</div>
        <div style="margin-bottom:3px;">Quy trình căng cước</div>
        <div style="margin-bottom:3px;">Bảo hành Serial Laser</div>
        <div style="margin-bottom:3px;">Chính sách đổi trả 1-1</div>
      </div>
      <div>
        <div style="font-weight:800;color:#fff;margin-bottom:6px;text-transform:uppercase;">HỖ TRỢ KHÁCH HÀNG</div>
        <div style="margin-bottom:3px;">Trắc nghiệm AI Copilot</div>
        <div style="margin-bottom:3px;">Giao hàng 34 Tỉnh</div>
        <div style="margin-bottom:3px;">Thanh toán VietQR 24/7</div>
        <div style="margin-bottom:3px;">Hóa đơn VAT (.DOCX)</div>
      </div>
      <div>
        <div style="font-weight:800;color:#fff;margin-bottom:6px;text-transform:uppercase;">PHÁP LÝ & KẾT NỐI</div>
        <div style="margin-bottom:3px;">ĐKKD: 048099001234</div>
        <div style="display:flex;gap:4px;margin:6px 0;">
          <span class="badge bg-green">VietQR 24/7</span>
          <span class="badge bg-blue">COD Toàn Quốc</span>
          <span class="badge bg-amber">VAT .DOCX</span>
        </div>
        <div style="font-size:10px;color:#64748b;">© 2026 Badminton Shop VIP</div>
      </div>
    </div>
  </div>"""


def _admin_footer():
    return """
  <div style="background:#0f172a;color:#94a3b8;padding:8px 18px;border-top:1px solid #334155;display:flex;justify-content:space-between;align-items:center;font-size:11px;margin-top:auto;">
    <div>Hệ thống Quản trị APEX 4.0 PRO • CSDL SQL Server (33 bảng 3NF, 22 chỉ mục, ACID) • Tomcat 10.1</div>
    <div>Trạng thái: <strong style="color:#10b981;">Online (DB Connected)</strong> • Audit Logs Active • Phiên: Admin</div>
  </div>"""


def wrap_client_ui(url_path, active_nav, body_html, version_tag="V1 Sáng | V2 Cyber", user_label="Khách / Thành viên", dark_main=False):
    bg = "background:#0b1120;color:#e2e8f0;" if dark_main else ""
    inner = _client_header(active_nav, user_label=user_label) + f'<div class="main" style="{bg}">{body_html}</div>' + _client_footer()
    return _browser_shell(url_path, version_tag, inner)


def wrap_customer_ui(url_path, active_side, active_nav, body_html, version_tag="Customer Portal V1/V2"):
    side_items = [
        ("dashboard", "Tổng Quan Tài Khoản"),
        ("profile", "Hồ Sơ Cá Nhân"),
        ("orders", "Đơn Hàng Của Tôi"),
        ("stringing", "Đặt Lịch Căng Cước"),
        ("warranty", "Bảo Hành Serial Laser"),
        ("debt", "Quản Lý Công Nợ"),
        ("payment", "Lịch Sử Thanh Toán"),
        ("invoice", "Tra Cứu Hóa Đơn & MST"),
        ("password", "Đổi Mật Khẩu"),
    ]
    side_html = "".join(f'<div class="m-item {"active" if k == active_side else ""}">{lbl}</div>' for k, lbl in side_items)
    shell = f"""
    <div class="cust-shell">
      <div class="cust-side">
        <div style="text-align:center;padding-bottom:8px;border-bottom:1px solid #e2e8f0;margin-bottom:4px;">
          <div style="width:52px;height:52px;margin:0 auto 6px;border-radius:10px;background:linear-gradient(135deg,#059669,#0284c7);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;">VIP</div>
          <div style="font-weight:800;font-size:12.5px;">Nguyễn Văn An</div>
          <div style="font-size:10.5px;color:#059669;font-weight:700;">Hạng Vàng • 1.850 điểm</div>
        </div>
        {side_html}
        <div class="m-item" style="color:#dc2626;margin-top:auto;">Đăng Xuất (/logout)</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:10px;overflow:hidden;">{body_html}</div>
    </div>"""
    return _browser_shell(url_path, version_tag, _client_header(active_nav, user_label="Nguyễn Văn An") + shell + _client_footer())


def wrap_admin_ui(url_path, active_side, body_html, version_tag="Admin APEX 4.0 PRO (V1/V2)"):
    side_items = [
        ("dashboard", "Dashboard & KPI"),
        ("pnl", "Báo cáo Lãi/Lỗ P&L"),
        ("products", "Sản phẩm (CRUD)"),
        ("categories", "Danh mục ngành hàng"),
        ("orders", "Đơn hàng & Logistics"),
        ("payments", "Thanh toán VietQR"),
        ("invoices", "Hóa đơn Điện tử"),
        ("inventory", "Kho & Cảnh báo tồn"),
        ("discounts", "Mã giảm giá / Flash Sale"),
        ("stringing", "Căng cước đan vợt"),
        ("warranty", "Bảo hành Serial Laser"),
        ("users", "Người dùng & Phân quyền"),
        ("customer360", "Customer 360°"),
        ("reviews", "Đánh giá & Liên hệ"),
        ("logs", "Nhật ký (Audit Logs)"),
    ]
    side_html = "".join(f'<div class="s-item {"active" if k == active_side else ""}">{lbl}</div>' for k, lbl in side_items)
    shell = f"""
    <div class="admin-shell">
      <div class="admin-side">
        <div class="s-brand">BADMINTON SHOP<br><span style="color:#94a3b8;font-size:10px;font-weight:600;">APEX 4.0 ENTERPRISE</span></div>
        {side_html}
      </div>
      <div class="admin-body">
        <div class="admin-hdr">
          <div style="font-weight:800;color:#0f172a;">Hệ thống Quản trị Toàn diện Badminton Shop &nbsp;<span class="badge bg-green">V1 Light / V2 React 18 SPA</span></div>
          <div style="display:flex;gap:8px;align-items:center;">
            <div class="btn btn-emerald">+ Tạo Nhanh</div>
            <div class="btn">Thông báo (3)</div>
            <div class="btn btn-dark">Xem Shop</div>
          </div>
        </div>
        <div class="main" style="padding:12px 18px;">{body_html}</div>
        {_admin_footer()}
      </div>
    </div>"""
    return _browser_shell(url_path, version_tag, shell)


def render_ui_mockups():
    # 3.1 H31: Trang chủ (home_v1/v2.jsp)
    h31 = wrap_client_ui("/home", "home", """
    <div class="card" style="background:linear-gradient(135deg,#022c22,#064e3b);color:#fff;display:flex;justify-content:space-between;align-items:center;padding:16px 20px;">
      <div>
        <span class="badge bg-green">BẢN QUYỀN 2026 CHÍNH HÃNG</span>
        <div style="font-size:20px;font-weight:900;margin:6px 0;">YONEX ASTROX 100ZZ KURENAI & VICTOR THRUSTER RYUGA II</div>
        <div style="font-size:12px;color:#a7f3d0;">Công nghệ Rotational Generator System • Trợ lực đập cắm • Bảo hành Serial Laser 1 đổi 1</div>
      </div>
      <div style="display:flex;gap:10px;">
        <div class="btn btn-emerald" style="padding:8px 14px;font-size:12px;">BẮT ĐẦU TRẮC NGHIỆM AI 30 GIÂY</div>
        <div class="btn btn-orange" style="padding:8px 14px;font-size:12px;">XEM SALE 50% HOT</div>
      </div>
    </div>
    <div style="display:flex;gap:8px;align-items:center;">
      <span style="font-size:12px;font-weight:800;color:#334155;">Thương hiệu nổi bật:</span>
      <span class="badge bg-slate">Tất Cả Siêu Phẩm</span>
      <span class="badge bg-green">Yonex Pro Series</span>
      <span class="badge bg-blue">Victor Speed</span>
      <span class="badge bg-amber">Li-Ning Attack</span>
      <span class="badge bg-red">Mizuno Fortius</span>
      <span class="badge bg-slate">Apacs Power</span>
    </div>
    <div class="grid-4" style="flex:1;">
      <div class="card">
        <div class="wf-img" style="height:120px;margin-bottom:8px;">[Ảnh Bìa: Astrox 100ZZ]</div>
        <div style="font-weight:800;font-size:12px;">Yonex Astrox 100ZZ Kurenai</div>
        <div style="font-size:11px;color:#64748b;">Vợt tấn công đỉnh cao • 4U-G5</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px;">
          <span style="color:#059669;font-weight:900;font-size:13px;">4.490.000đ</span>
          <span class="btn btn-emerald">+ Thêm Giỏ</span>
        </div>
      </div>
      <div class="card">
        <div class="wf-img" style="height:120px;margin-bottom:8px;">[Ảnh Bìa: Thruster Ryuga II]</div>
        <div style="font-weight:800;font-size:12px;">Victor Thruster Ryuga II</div>
        <div style="font-size:11px;color:#64748b;">Uy lực rồng đen Lee Zii Jia • 3U/4U</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px;">
          <span style="color:#059669;font-weight:900;font-size:13px;">3.750.000đ</span>
          <span class="btn btn-emerald">+ Thêm Giỏ</span>
        </div>
      </div>
      <div class="card">
        <div class="wf-img" style="height:120px;margin-bottom:8px;">[Ảnh Bìa: Halbertec 9000]</div>
        <div style="font-weight:800;font-size:12px;">Li-Ning Halbertec 9000</div>
        <div style="font-size:11px;color:#64748b;">Công thủ toàn diện Yuta Watanabe</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px;">
          <span style="color:#059669;font-weight:900;font-size:13px;">4.200.000đ</span>
          <span class="btn btn-emerald">+ Thêm Giỏ</span>
        </div>
      </div>
      <div class="card">
        <div class="wf-img" style="height:120px;margin-bottom:8px;">[Ảnh Bìa: Nanoflare 1000Z]</div>
        <div style="font-weight:800;font-size:12px;">Yonex Nanoflare 1000Z</div>
        <div style="font-size:11px;color:#64748b;">Kỷ lục tốc độ đập cầu 565 km/h</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px;">
          <span style="color:#059669;font-weight:900;font-size:13px;">4.350.000đ</span>
          <span class="btn btn-emerald">+ Thêm Giỏ</span>
        </div>
      </div>
    </div>""", version_tag="Trang chủ Hệ thống (home_v1/v2.jsp)")
    render_html_to_png(h31, os.path.join(OUT_DIR, "hinh_31_ui_home.png"))

    # 3.2 H32: Đăng nhập (login_v1/v2.jsp)
    h32 = wrap_client_ui("/login", "home", """
    <div style="max-width:540px;margin:20px auto;width:100%;display:flex;flex-direction:column;gap:12px;">
      <div class="card" style="padding:22px;">
        <div style="text-align:center;margin-bottom:14px;">
          <div class="brand" style="font-size:22px;">SMASH VIP 2026</div>
          <div style="font-size:13px;font-weight:800;color:#0f172a;margin-top:4px;">CỔNG ĐĂNG NHẬP HỆ THỐNG</div>
          <div style="font-size:11.5px;color:#64748b;">Dành cho Khách hàng, Kỹ thuật viên & Quản trị viên</div>
        </div>
        <div style="background:#fef2f2;border:1px solid #fecaca;border-radius:6px;padding:8px 12px;margin-bottom:12px;font-size:11px;color:#991b1b;">
          🛡️ <b>Cơ chế An ninh Brute-force:</b> Khóa đăng nhập tạm thời 15 phút nếu nhập sai quá 5 lần liên tiếp.
        </div>
        <div style="display:flex;flex-direction:column;gap:10px;">
          <div>
            <span class="lbl">Email hoặc Tên đăng nhập (email / username)</span>
            <div class="inp">khachhang@badminton.vn</div>
          </div>
          <div>
            <div style="display:flex;justify-content:space-between;"><span class="lbl">Mật khẩu (password)</span><a style="font-size:11px;color:#059669;font-weight:700;">Quên mật khẩu?</a></div>
            <div class="inp">••••••••••••</div>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;font-size:11.5px;">
            <label style="display:flex;align-items:center;gap:6px;color:#334155;"><input type="checkbox" checked> Ghi nhớ đăng nhập 7 ngày (HttpOnly Cookie)</label>
            <span class="badge bg-green">CSRF Token Verified</span>
          </div>
          <div class="btn btn-emerald" style="width:100%;padding:9px;font-size:13px;margin-top:6px;">ĐĂNG NHẬP NGAY (POST /login)</div>
        </div>
        <div style="text-align:center;font-size:11.5px;color:#475569;margin-top:14px;border-top:1px solid #e2e8f0;padding-top:10px;">
          Chưa có tài khoản thành viên? <b style="color:#059669;">Đăng ký tài khoản ngay (/register)</b>
        </div>
      </div>
    </div>""", version_tag="Cổng Xác thực Đăng nhập (login_v1/v2.jsp)")
    render_html_to_png(h32, os.path.join(OUT_DIR, "hinh_32_ui_login.png"))

    # 3.3 H33: Đăng ký (register_v1/v2.jsp)
    h33 = wrap_client_ui("/register", "home", """
    <div style="max-width:820px;margin:8px auto;width:100%;">
      <div class="card" style="padding:18px 22px;">
        <div class="card-title" style="border-bottom:1px solid #e2e8f0;padding-bottom:8px;">
          <div>ĐĂNG KÝ TÀI KHOẢN KHÁCH HÀNG THÀNH VIÊN (>= 18 TUỔI)</div>
          <span class="badge bg-green">Chuẩn Địa Giới 34 Tỉnh 2025</span>
        </div>
        <div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:6px;padding:6px 12px;margin:10px 0;font-size:11px;color:#1e40af;">
          ℹ️ <b>Quy định pháp lý:</b> Hệ thống kiểm tra người dùng từ đủ 18 tuổi và tự động đồng bộ Mã số thuế (MST) từ số Căn cước công dân (CCCD).
        </div>
        <div class="grid-2" style="gap:9px;">
          <div><span class="lbl">Họ và Tên đầy đủ (fullName)</span><div class="inp">Nguyễn Văn An</div></div>
          <div><span class="lbl">Số điện thoại duy nhất (phone)</span><div class="inp">0914340309</div></div>
          <div><span class="lbl">Địa chỉ Email đăng nhập (email)</span><div class="inp">nguyenvanan@gmail.com</div></div>
          <div><span class="lbl">Số CCCD (9–12 số)</span><div class="inp">048099001234</div></div>
          <div><span class="lbl">Ngày sinh (dob — Chặn nếu &lt; 18 tuổi)</span><div class="inp">1999-05-15 (Tuổi: 27 — Đủ điều kiện)</div></div>
          <div><span class="lbl">Mã số thuế cá nhân (maSoThue)</span><div class="inp">048099001234 (Đồng bộ theo CCCD)</div></div>
          <div><span class="lbl">Tỉnh / Thành phố (34 Tỉnh)</span><div class="inp">TP. Đà Nẵng</div></div>
          <div><span class="lbl">Phường / Xã (3.321 đơn vị)</span><div class="inp">Phường Hải Châu</div></div>
          <div style="grid-column:span 2;"><span class="lbl">Địa chỉ số nhà, tên đường (street)</span><div class="inp">120 Nguyễn Văn Linh, Phường Hải Châu, TP. Đà Nẵng</div></div>
          <div><span class="lbl">Mật khẩu (password)</span><div class="inp">••••••••••••</div></div>
          <div><span class="lbl">Xác nhận mật khẩu</span><div class="inp">••••••••••••</div></div>
        </div>
        <div class="btn btn-emerald" style="width:100%;margin-top:12px;padding:9px;font-size:12.5px;">HOÀN TẤT ĐĂNG KÝ TÀI KHOẢN (POST /register + csrfToken)</div>
      </div>
    </div>""", version_tag="Đăng ký Tài khoản 18+ (register_v1/v2.jsp)")
    render_html_to_png(h33, os.path.join(OUT_DIR, "hinh_33_ui_register.png"))

    # 3.4 H34: Chi tiết sản phẩm (/product/detail?id=...)
    h34 = wrap_client_ui("/product/detail?id=1", "products", """
    <div style="display:grid;grid-template-columns:360px 1fr;gap:16px;flex:1;overflow:hidden;">
      <div class="card" style="display:flex;flex-direction:column;gap:8px;">
        <div class="wf-img" style="height:280px;font-size:14px;">[Ảnh Vợt Phóng To: Yonex Astrox 100ZZ Kurenai]</div>
        <div style="display:flex;gap:6px;"><div class="wf-img" style="height:55px;flex:1;">Ảnh góc 1</div><div class="wf-img" style="height:55px;flex:1;">Khung vợt</div><div class="wf-img" style="height:55px;flex:1;">Đũa vợt</div></div>
      </div>
      <div style="display:flex;flex-direction:column;gap:8px;overflow:hidden;">
        <div class="card">
          <div class="card-title">Yonex Astrox 100ZZ Kurenai Đỏ <span class="badge bg-green">Còn hàng (12 cây)</span></div>
          <div style="display:flex;gap:12px;align-items:center;margin-bottom:8px;">
            <span style="color:#059669;font-size:20px;font-weight:900;">4.490.000đ</span>
            <span style="color:#94a3b8;text-decoration:line-through;font-size:13px;">4.950.000đ</span>
            <span class="badge bg-red">-10% HOT</span>
          </div>
          <div class="grid-3" style="font-size:11.5px;color:#475569;margin-bottom:8px;">
            <div><b>Độ cứng:</b> Siêu cứng (Extra Stiff)</div><div><b>Trọng lượng:</b> 4U (83g) • G5</div><div><b>Điểm cân bằng:</b> 305mm (Nặng đầu)</div>
          </div>
        </div>
        <div class="card" style="border:2px solid #059669;background:#f0fdf4;">
          <div class="card-title" style="color:#065f46;">Phòng Tùy Biến Đan Cước Điện Tử (Stringing Studio)</div>
          <div style="display:flex;gap:6px;margin-bottom:6px;">
            <div class="btn">24 lbs (Tập luyện)</div><div class="btn btn-emerald">26 lbs (Phong trào)</div><div class="btn">28 lbs (Bán chuyên)</div><div class="btn">30 lbs (Chuyên nghiệp)</div>
          </div>
          <div style="font-size:11.5px;color:#065f46;">Dây cước: <b>Yonex BG65 Ti (+180.000đ)</b> • Kiểu đan 4 nút BWF tiêu chuẩn</div>
        </div>
        <div class="card" style="display:flex;gap:10px;align-items:center;margin-top:auto;">
          <div style="width:70px;"><span class="lbl">Số lượng</span><div class="inp" style="text-align:center;">1</div></div>
          <div class="btn btn-emerald" style="flex:1;padding:10px;font-size:12.5px;">THÊM VÀO GIỎ HÀNG (POST /cart)</div>
          <div class="btn btn-blue" style="padding:10px;">So Sánh Vợt (/compare)</div>
        </div>
      </div>
    </div>""", version_tag="Chi tiết Sản phẩm & Đan cước (product_detail_v1/v2.jsp)")
    render_html_to_png(h34, os.path.join(OUT_DIR, "hinh_34_ui_product_detail.png"))

    # 3.5 H35: So sánh thông số vợt (/compare)
    h35 = wrap_client_ui("/compare", "compare", """
    <div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:10px 16px;">
      <div style="font-weight:800;font-size:13px;">BẢNG ĐỐI CHIẾU THÔNG SỐ VỢT & BIỂU ĐỒ RADAR (Tối đa 4 cây vợt)</div>
      <div style="display:flex;gap:8px;"><div class="btn btn-emerald">+ Thêm Vợt So Sánh</div><div class="btn btn-red">Xóa Tất Cả</div></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 280px;gap:12px;flex:1;overflow:hidden;">
      <div class="card" style="padding:0;overflow:hidden;">
        <table class="tbl">
          <thead><tr><th>Tiêu chí đối chiếu</th><th>Yonex Astrox 100ZZ</th><th>Victor Thruster Ryuga II</th><th>Li-Ning Halbertec 9000</th></tr></thead>
          <tbody>
            <tr><td><b>Ảnh sản phẩm</b></td><td><div class="wf-img" style="height:70px;">Astrox 100ZZ</div></td><td><div class="wf-img" style="height:70px;">Ryuga II</div></td><td><div class="wf-img" style="height:70px;">Halbertec 9000</div></td></tr>
            <tr><td><b>Giá bán chính hãng</b></td><td><span style="color:#059669;font-weight:800;">4.490.000đ</span></td><td><span style="color:#059669;font-weight:800;">3.750.000đ</span></td><td><span style="color:#059669;font-weight:800;">4.200.000đ</span></td></tr>
            <tr><td><b>Độ cứng thân vợt</b></td><td>Siêu cứng (Extra Stiff)</td><td>Cứng (Stiff)</td><td>Trung bình - Cứng</td></tr>
            <tr><td><b>Điểm cân bằng</b></td><td>305 mm (Nặng đầu)</td><td>302 mm (Nặng đầu)</td><td>295 mm (Cân bằng)</td></tr>
            <tr><td><b>Trọng lượng</b></td><td>4U (83g)</td><td>4U (84g)</td><td>4U (84g)</td></tr>
            <tr><td><b>Lối chơi tối ưu</b></td><td>Tấn công áp đảo</td><td>Đập cầu uy lực</td><td>Điều cầu kiểm soát</td></tr>
            <tr><td><b>Thao tác</b></td><td><span class="btn btn-emerald">Thêm Giỏ</span></td><td><span class="btn btn-emerald">Thêm Giỏ</span></td><td><span class="btn btn-emerald">Thêm Giỏ</span></td></tr>
          </tbody>
        </table>
      </div>
      <div class="card" style="display:flex;flex-direction:column;justify-content:center;align-items:center;">
        <div class="card-title">Biểu Đồ Radar Năng Lực</div>
        <div class="wf-img" style="width:230px;height:230px;border-radius:50%;margin:10px 0;">[Biểu Đồ Radar Đa Giác: Sức Mạnh • Tốc Độ • Độ Cứng • Kiểm Soát]</div>
        <div style="font-size:10.5px;color:#64748b;text-align:center;">Yonex (Xanh lục) • Victor (Cam) • Li-Ning (Đỏ)</div>
      </div>
    </div>""", version_tag="So sánh Thông số & Radar (compare_v1/v2.jsp)")
    render_html_to_png(h35, os.path.join(OUT_DIR, "hinh_35_ui_compare.png"))

    # 3.6 H36: Giỏ hàng & Thanh toán (/cart, /checkout)
    h36 = wrap_client_ui("/cart | /checkout", "products", """
    <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:14px;flex:1;overflow:hidden;">
      <div class="card">
        <div class="card-title">1. Giỏ Hàng Đồng Bộ 1-1 (cart_v1/v2.jsp) <span class="badge bg-green">DB Synchronized</span></div>
        <table class="tbl">
          <thead><tr><th>Sản phẩm</th><th>Đơn giá</th><th>SL</th><th>Thành tiền</th><th>Xóa</th></tr></thead>
          <tbody>
            <tr><td><b>Yonex Astrox 100ZZ</b><br><span style="font-size:10.5px;color:#059669;">+ Đan cước BG65 Ti 26 lbs</span></td><td>4.670.000đ</td><td><div class="inp" style="width:45px;text-align:center;">1</div></td><td><b>4.670.000đ</b></td><td><span class="btn btn-red">&times;</span></td></tr>
            <tr><td><b>Victor Thruster Ryuga II</b></td><td>3.750.000đ</td><td><div class="inp" style="width:45px;text-align:center;">1</div></td><td><b>3.750.000đ</b></td><td><span class="btn btn-red">&times;</span></td></tr>
          </tbody>
        </table>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px;padding-top:10px;border-top:1px solid #e2e8f0;">
          <div style="display:flex;gap:6px;"><div class="inp" style="width:130px;">Mã VOUCHER...</div><div class="btn btn-emerald">Áp Dụng</div></div>
          <div>Tổng giỏ hàng: <b style="font-size:16px;color:#059669;">8.420.000đ</b></div>
        </div>
      </div>
      <div class="card" style="display:flex;flex-direction:column;gap:8px;">
        <div class="card-title">2. Thanh Toán Idempotency (checkout_v1/v2.jsp)</div>
        <div class="grid-2" style="gap:7px;">
          <div><span class="lbl">Họ tên nhận hàng</span><div class="inp">Nguyễn Văn An</div></div>
          <div><span class="lbl">SĐT liên hệ</span><div class="inp">0914340309</div></div>
          <div style="grid-column:span 2;"><span class="lbl">Mã số thuế doanh nghiệp / cá nhân (MST)</span><div class="inp">048099001234</div></div>
          <div><span class="lbl">Tỉnh/Thành phố (34 Tỉnh)</span><div class="inp">TP. Đà Nẵng</div></div>
          <div><span class="lbl">Phường/Xã (3.321 đơn vị)</span><div class="inp">Phường Hải Châu</div></div>
          <div style="grid-column:span 2;"><span class="lbl">Địa chỉ nhận hàng (street)</span><div class="inp">120 Nguyễn Văn Linh</div></div>
        </div>
        <div>
          <span class="lbl">Phương thức thanh toán</span>
          <div style="display:flex;gap:8px;font-size:11.5px;">
            <label class="btn" style="flex:1;"><input type="radio" name="pay"> COD Tiền Mặt</label>
            <label class="btn btn-emerald" style="flex:1;"><input type="radio" name="pay" checked> Chuyển khoản VietQR</label>
          </div>
        </div>
        <div style="background:#f8fafc;border:1px solid #cbd5e1;padding:6px;border-radius:6px;font-size:11px;color:#475569;">
          🔒 Token bảo vệ: <code style="color:#059669;">checkoutToken=UUID</code> • Chống nhấn đúp tạo trùng đơn hàng.
        </div>
        <div class="btn btn-emerald" style="width:100%;padding:10px;font-size:13px;margin-top:auto;">XÁC NHẬN ĐẶT HÀNG VIP (POST /checkout)</div>
      </div>
    </div>""", version_tag="Giỏ hàng & Thanh toán (cart & checkout_v1/v2.jsp)")
    render_html_to_png(h36, os.path.join(OUT_DIR, "hinh_36_ui_cart_checkout.png"))

    # 3.7 H37: Cửa hàng & Danh sách sản phẩm (/products)
    h37 = wrap_client_ui("/products | /search", "products", """
    <div style="display:grid;grid-template-columns:250px 1fr;gap:14px;flex:1;overflow:hidden;">
      <div class="card" style="display:flex;flex-direction:column;gap:10px;font-size:11.5px;">
        <div class="card-title">Bộ Lọc Đa Chiều (/products)</div>
        <div><span class="lbl">Thương hiệu</span><div class="inp">Yonex, Victor, Li-Ning, Mizuno, Apacs</div></div>
        <div><span class="lbl">Lối chơi</span><div class="inp">Tấn công • Phòng thủ • Cân bằng</div></div>
        <div><span class="lbl">Khoảng giá (VNĐ)</span><div class="inp">1.000.000đ – 5.000.000đ</div></div>
        <div><span class="lbl">Sắp xếp</span><div class="inp">Bán chạy nhất • Giá giảm dần</div></div>
        <div style="display:flex;gap:6px;margin-top:4px;"><div class="btn btn-emerald" style="flex:1;">Áp Dụng Lọc</div><div class="btn">Đặt Lại</div></div>
      </div>
      <div style="display:flex;flex-direction:column;gap:10px;overflow:hidden;">
        <div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:8px 14px;">
          <div>Hiển thị <b>100</b> siêu phẩm vợt chính hãng (Trang 1 / 10)</div>
          <div style="display:flex;gap:6px;"><div class="btn">&laquo; Trước</div><div class="btn btn-emerald">1</div><div class="btn">2</div><div class="btn">3</div><div class="btn">Sau &raquo;</div></div>
        </div>
        <div class="grid-3" style="flex:1;">
          <div class="card"><div class="wf-img" style="height:115px;margin-bottom:6px;">[Astrox 100ZZ]</div><div style="font-weight:800;font-size:12px;">Yonex Astrox 100ZZ Kurenai</div><div style="color:#059669;font-weight:900;">4.490.000đ</div><div style="display:flex;gap:4px;margin-top:6px;"><span class="btn btn-emerald" style="flex:1;">Thêm Giỏ</span><span class="btn">Xem Nhanh</span></div></div>
          <div class="card"><div class="wf-img" style="height:115px;margin-bottom:6px;">[Thruster Ryuga II]</div><div style="font-weight:800;font-size:12px;">Victor Thruster Ryuga II</div><div style="color:#059669;font-weight:900;">3.750.000đ</div><div style="display:flex;gap:4px;margin-top:6px;"><span class="btn btn-emerald" style="flex:1;">Thêm Giỏ</span><span class="btn">Xem Nhanh</span></div></div>
          <div class="card"><div class="wf-img" style="height:115px;margin-bottom:6px;">[Halbertec 9000]</div><div style="font-weight:800;font-size:12px;">Li-Ning Halbertec 9000</div><div style="color:#059669;font-weight:900;">4.200.000đ</div><div style="display:flex;gap:4px;margin-top:6px;"><span class="btn btn-emerald" style="flex:1;">Thêm Giỏ</span><span class="btn">Xem Nhanh</span></div></div>
        </div>
      </div>
    </div>""", version_tag="Danh sách Sản phẩm (product_list_v1/v2.jsp)")
    render_html_to_png(h37, os.path.join(OUT_DIR, "hinh_37_ui_products.png"))

    # 3.8 H38: Đơn hàng & Tra cứu hóa đơn VAT xuất .DOCX (/order-history, /invoice/lookup)
    h38 = wrap_customer_ui("/order-history | /order-detail | /order/invoice | /invoice/lookup", "orders", "invoice", """
    <div class="card">
      <div class="card-title">1. Lịch Sử Đơn Hàng & Bảo Hành Laser (order_history_v1/v2.jsp) <span class="badge bg-green">orderDetailModal</span></div>
      <table class="tbl">
        <thead><tr><th>Mã Đơn</th><th>Sản phẩm & SL</th><th>Ngày đặt</th><th>Tổng tiền</th><th>Trạng thái</th><th>Thao tác</th></tr></thead>
        <tbody>
          <tr><td><b>#DH125</b></td><td>Yonex Astrox 100ZZ (x1)</td><td>12/11/2026</td><td>4.490.000đ</td><td><span class="badge bg-green">Hoàn thành</span></td><td><span class="btn">Chi tiết</span> <span class="btn btn-blue">Hóa đơn VAT</span> <span class="btn btn-emerald">BH Laser</span></td></tr>
          <tr><td><b>#DH124</b></td><td>Victor Thruster F (x1)</td><td>05/11/2026</td><td>3.750.000đ</td><td><span class="badge bg-amber">Đang giao</span></td><td><span class="btn">Chi tiết (/order-detail)</span> <span class="btn btn-red">Hủy đơn</span></td></tr>
        </tbody>
      </table>
    </div>
    <div class="grid-2">
      <div class="card">
        <div class="card-title">2. Hóa Đơn Điện Tử VAT (order_invoice_v1/v2.jsp)</div>
        <div style="font-size:11px;color:#334155;line-height:1.5;">
          Hiển thị thông tin Người bán, Người mua (MST/CCCD), bảng Giá gốc / Sau giảm / VAT 8% / Thành tiền, nút <b>In PDF</b> & <b>Tải Word .DOCX</b> (chống IDOR).
        </div>
      </div>
      <div class="card">
        <div class="card-title">3. Cổng Tra Cứu Hóa Đơn & MST (invoice_lookup_v1/v2.jsp)</div>
        <div style="display:flex;gap:6px;margin-bottom:5px;"><div class="inp">Mã tra cứu (code) hoặc MST...</div><div class="btn btn-emerald">Tra Cứu</div></div>
        <div style="font-size:11px;color:#334155;">Hỗ trợ xuất file .DOCX qua <b>/invoice/lookup/docx?code=...</b> & In Báo Cáo Thuế.</div>
      </div>
    </div>""", version_tag="Đơn hàng & Hóa đơn VAT (order_history & invoice_v1/v2.jsp)")
    render_html_to_png(h38, os.path.join(OUT_DIR, "hinh_38_ui_orders_invoice.png"))

    # 3.9 H39: Cổng công nợ VietQR & Lịch sử thanh toán (/customer/debt, /payment-history)
    h39 = wrap_customer_ui("/customer/debt | /payment-history", "debt", "home", """
    <div class="grid-3">
      <div class="card" style="background:#dc2626;color:#fff;"><div style="font-size:11px;">CHƯA THANH TOÁN</div><div style="font-size:18px;font-weight:900;">1.850.000đ</div></div>
      <div class="card" style="background:#d97706;color:#fff;"><div style="font-size:11px;">CHỜ DUYỆT ĐỐI SOÁT</div><div style="font-size:18px;font-weight:900;">450.000đ</div></div>
      <div class="card" style="background:#059669;color:#fff;"><div style="font-size:11px;">ĐÃ QUYẾT TOÁN</div><div style="font-size:18px;font-weight:900;">8.240.000đ</div></div>
    </div>
    <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:12px;">
      <div class="card">
        <div class="card-title">Bảng Công Nợ (debt_v1/v2.jsp) & Lịch Sử (payment_history)</div>
        <table class="tbl">
          <thead><tr><th>Mã Đơn</th><th>Sản phẩm</th><th>Số tiền nợ</th><th>Trạng thái</th><th>Thao tác</th></tr></thead>
          <tbody>
            <tr><td>#DH126</td><td>Halbertec 9000</td><td><b>1.850.000đ</b></td><td><span class="badge bg-red">Chưa thanh toán</span></td><td><span class="btn btn-emerald">Thanh Toán QR</span></td></tr>
            <tr><td>#DH125</td><td>Astrox 100ZZ</td><td>4.490.000đ</td><td><span class="badge bg-green">Đã quyết toán</span></td><td><span class="btn">Chi tiết GD</span></td></tr>
          </tbody>
        </table>
      </div>
      <div class="card" style="border:2px solid #059669;background:#f0fdf4;">
        <div class="card-title" style="color:#065f46;">Modal VietQR Động (fintechPaymentModal)</div>
        <div style="display:grid;grid-template-columns:82px 1fr;gap:10px;align-items:center;">
          <div class="wf-img" style="height:82px;">Mã VietQR Động</div>
          <div style="font-size:11px;line-height:1.45;"><b>Ngân hàng:</b> MB Bank<br><b>Số TK:</b> 0914340309 • <b>Sao chép</b><br><b>Nội dung:</b> THANHTOAN DH126</div>
        </div>
        <div class="btn btn-emerald" style="width:100%;margin-top:8px;">TÔI ĐÃ CHUYỂN KHOẢN XONG</div>
      </div>
    </div>""", version_tag="Công nợ VietQR & Thanh toán (debt_v1/v2.jsp)")
    render_html_to_png(h39, os.path.join(OUT_DIR, "hinh_39_ui_debt_payment.png"))

    # 3.10 H40: Dịch vụ căng cước & Yêu cầu bảo hành Laser (/stringing/booking, /warranty/claim)
    h40 = wrap_client_ui("/stringing/booking | /warranty/claim", "explore", """
    <div style="display:grid;grid-template-columns:1fr 1.45fr;gap:14px;flex:1;overflow:hidden;">
      <div class="card" style="display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:10px;">
        <div class="badge bg-green" style="font-size:12px;padding:5px 12px;">DỊCH VỤ ĐAN CƯỚC MÁY ĐIỆN TỬ</div>
        <b style="font-size:15px;">Thông Báo Dịch Vụ Đan Cước (stringing_booking_v1/v2.jsp)</b>
        <p style="font-size:11.5px;color:#475569;line-height:1.5;">Tích hợp trực tiếp tại quầy kỹ thuật & Trung tâm Khách hàng để theo dõi lực căng, loại cước và thanh toán qua <b>directPayModal</b>.</p>
        <div style="display:flex;gap:8px;"><div class="btn btn-emerald">Về Trang Chủ (/home)</div><div class="btn">Trung Tâm Khách Hàng</div></div>
      </div>
      <div class="card">
        <div class="card-title">Yêu Cầu Thẩm Định Bảo Hành Serial Laser (warranty_claim_v1/v2.jsp)</div>
        <div class="grid-2" style="gap:7px;">
          <div><span class="lbl">Mã Serial Vợt Laser (serialVot)</span><div class="inp">YNX-AX100-992841</div></div>
          <div><span class="lbl">Mã Đơn / Tên SP (maDonHangTenSP)</span><div class="inp">#DH125 - Yonex Astrox 100ZZ</div></div>
          <div><span class="lbl">Họ tên & SĐT</span><div class="inp">Nguyễn Văn An • 0914340309</div></div>
          <div><span class="lbl">CCCD / MST</span><div class="inp">048099001234</div></div>
          <div><span class="lbl">Tỉnh / Phường xã (34 Tỉnh)</span><div class="inp">TP. Đà Nẵng — P. Hải Châu</div></div>
          <div><span class="lbl">Địa chỉ chi tiết (fullAddress)</span><div class="inp">120 Nguyễn Văn Linh</div></div>
        </div>
        <div style="margin-top:6px;"><span class="lbl">Mô tả lỗi khung vợt (moTaLoi)</span><div class="inp">Sập gen vùng 12 giờ khi đan đúng mức căng khuyến nghị 26 lbs</div></div>
        <div style="display:flex;gap:8px;margin-top:9px;"><div class="btn">Xác Nhận & Điền Tự Động</div><div class="btn btn-emerald" style="flex:1;">Gửi Yêu Cầu Thẩm Định Bảo Hành (POST /warranty/claim)</div></div>
      </div>
    </div>""", version_tag="Căng cước & Bảo hành Laser (warranty_claim_v1/v2.jsp)")
    render_html_to_png(h40, os.path.join(OUT_DIR, "hinh_40_ui_stringing_warranty.png"))

    # 3.11 H41: Trung tâm khách hàng & Hồ sơ cá nhân Customer 360 (/customer/dashboard, /profile)
    h41 = wrap_customer_ui("/customer/dashboard | /profile | /wishlist | /notifications", "dashboard", "home", """
    <div class="grid-3">
      <div class="card" style="background:#059669;color:#fff;"><div style="font-size:11px;">PHIẾU ĐAN VỢT</div><div style="font-size:19px;font-weight:900;">2 Phiếu</div></div>
      <div class="card" style="background:#2563eb;color:#fff;"><div style="font-size:11px;">SẢN PHẨM YÊU THÍCH</div><div style="font-size:19px;font-weight:900;">5 Vợt (/wishlist)</div></div>
      <div class="card" style="background:#ea580c;color:#fff;"><div style="font-size:11px;">THÔNG BÁO MỚI</div><div style="font-size:19px;font-weight:900;">3 Tin (/notifications)</div></div>
    </div>
    <div class="card">
      <div class="card-title">1. Tiến Độ Đan Vợt & Thanh Toán Trực Tiếp (customer_command_center) <span class="badge bg-blue">directPayModal</span></div>
      <table class="tbl">
        <thead><tr><th>Mã phiếu</th><th>Tên vợt</th><th>Loại cước</th><th>Lực căng</th><th>Chi phí</th><th>Trạng thái & Thao tác</th></tr></thead>
        <tbody><tr><td>#DV-108</td><td>Astrox 100ZZ</td><td>BG65 Ti</td><td>26 lbs</td><td>180.000đ</td><td><span class="btn btn-emerald">Thanh Toán Trực Tiếp</span></td></tr></tbody>
      </table>
    </div>
    <div class="grid-2">
      <div class="card"><div class="card-title">2. Hồ Sơ & Đổi Mật Khẩu (/profile & /change-password)</div><div style="font-size:11px;color:#334155;">Cập nhật Avatar, fullName, phone, dob, cccd, maSoThue, 34 Tỉnh/Phường xã & Đổi Username / Đổi mật khẩu PBKDF2.</div></div>
      <div class="card"><div class="card-title">3. Yêu thích & Hộp Thư (/wishlist & /notifications)</div><div style="font-size:11px;color:#334155;">Chuyển nhanh sản phẩm yêu thích sang giỏ hàng; Hộp thư mailModal + "Đánh dấu tất cả đã đọc".</div></div>
    </div>""", version_tag="Không gian Khách hàng (customer_command_center_v1/v2.jsp)")
    render_html_to_png(h41, os.path.join(OUT_DIR, "hinh_41_ui_customer_hub.png"))

    # 3.12 H42: Bàn làm việc Kỹ thuật viên (/technician)
    h42 = _browser_shell("/technician", "Technician Workbench (workbench_v1/v2.jsp)", """
    <div class="nav" style="background:#0b1329;color:#fff;">
      <div class="brand" style="color:#10b981;">BÀN LÀM VIỆC KỸ THUẬT VIÊN<span style="color:#94a3b8;">Badminton Master Tech Workbench</span></div>
      <div class="nav-right"><div class="btn btn-emerald">Làm Mới Dữ Liệu</div><div class="btn">Dashboard Admin</div><div class="btn btn-red">Đăng xuất</div></div>
    </div>
    <div class="main">
      <div style="display:flex;gap:8px;"><div class="btn btn-emerald">Tab 1: Xưởng Căng Cước Vợt (12)</div><div class="btn">Tab 2: Trạm Thẩm Định Bảo Hành Laser (4)</div></div>
      <div class="card">
        <div class="card-title">Hàng Đợi Căng Cước Máy Điện Tử (POST /technician) <span class="badge bg-blue">Phân công & Thông báo Kép</span></div>
        <table class="tbl">
          <thead><tr><th>Mã phiếu</th><th>Khách hàng</th><th>Vợt & Dây cước</th><th>Sức căng</th><th>KTV Phụ trách</th><th>Trạng thái</th><th>Thao tác KTV</th></tr></thead>
          <tbody>
            <tr><td>#DV-109</td><td>Trần Minh (0905...)</td><td>Yonex 100ZZ / Exbolt 65</td><td>27 lbs (4 nút)</td><td>Chưa nhận</td><td><span class="badge bg-amber">Tiếp nhận</span></td><td><span class="btn btn-emerald">Nhận đan ngay (assignSelf)</span></td></tr>
            <tr><td>#DV-108</td><td>Nguyễn An (0914...)</td><td>Nanoflare 1000Z / BG65</td><td>26 lbs (2 nút)</td><td>KTV Tuấn</td><td><span class="badge bg-blue">Đang đan</span></td><td><span class="btn btn-blue">Báo Cáo Xong</span> <span class="btn">Sửa thông số</span></td></tr>
          </tbody>
        </table>
      </div>
      <div class="card">
        <div class="card-title">Modals Thao Tác Trực Tiếp: modalCompleteStringing • modalEditSpecs • modalAssessWarranty</div>
        <div style="font-size:11.5px;color:#334155;">Khi KTV cập nhật trạng thái (Lên máy / Đan xong / Bàn giao / Giám định bảo hành), Servlet tự động tạo thông báo gửi đồng thời cho <b>Khách hàng</b> và <b>Admin</b> kèm nhật ký LOG_HE_THONG.</div>
      </div>
    </div>""")
    render_html_to_png(h42, os.path.join(OUT_DIR, "hinh_42_ui_technician.png"))

    # 3.13 H43: Quản trị viên - Executive Cockpit & Báo cáo Lãi/Lỗ P&L (/admin/dashboard, /financial-pnl)
    h43 = wrap_admin_ui("/admin/dashboard | /admin/dashboard/V2 | /admin/financial-pnl", "dashboard", """
    <div style="display:flex;justify-content:space-between;align-items:center;">
      <div style="display:flex;gap:6px;"><div class="btn btn-emerald">Hôm nay</div><div class="btn">7 ngày</div><div class="btn">30 ngày</div><div class="btn">Tất cả</div></div>
      <div style="display:flex;gap:6px;"><div class="btn btn-blue">Chuyển React 18 SPA (V2)</div><div class="btn btn-dark">Xuất Excel Doanh thu</div></div>
    </div>
    <div class="grid-4">
      <div class="card" style="background:linear-gradient(135deg,#059669,#10b981);color:#fff;"><div style="font-size:10.5px;">DOANH THU GỘP (BÁN + ĐAN)</div><div style="font-size:18px;font-weight:900;">428.500.000đ</div></div>
      <div class="card" style="background:linear-gradient(135deg,#2563eb,#3b82f6);color:#fff;"><div style="font-size:10.5px;">GIÁ VỐN NHẬP KHO (COGS)</div><div style="font-size:18px;font-weight:900;">295.000.000đ</div></div>
      <div class="card" style="background:linear-gradient(135deg,#7c3aed,#8b5cf6);color:#fff;"><div style="font-size:10.5px;">CHI PHÍ VẬN HÀNH (10%)</div><div style="font-size:18px;font-weight:900;">42.850.000đ</div></div>
      <div class="card" style="background:linear-gradient(135deg,#ea580c,#f97316);color:#fff;"><div style="font-size:10.5px;">LỢI NHUẬN RÒNG (NET P&L)</div><div style="font-size:18px;font-weight:900;">90.650.000đ (21.2%)</div></div>
    </div>
    <div class="grid-2">
      <div class="card"><div class="card-title">Biểu đồ Doanh thu & Top Sản phẩm (dashboard_v1/v2)</div><div class="wf-img" style="height:145px;">Biểu Đồ Đường / Cột Doanh Thu Theo Ngày & Top Sản Phẩm Bán Chạy</div></div>
      <div class="card"><div class="card-title">Báo cáo Lãi/Lỗ & Phiếu Nhập Kho (financial_pnl_v1/v2)</div><table class="tbl"><thead><tr><th>Phiếu Nhập</th><th>Nhà Phân Phối</th><th>Giá Trị Nhập</th></tr></thead><tbody><tr><td>#PNK-018</td><td>Yonex Sunrise VN</td><td>145.000.000đ</td></tr><tr><td>#PNK-017</td><td>Victor Sport</td><td>82.000.000đ</td></tr></tbody></table></div>
    </div>""")
    render_html_to_png(h43, os.path.join(OUT_DIR, "hinh_43_ui_admin_cockpit.png"))

    # 3.14 H44: Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá (/admin/products, /categories, /inventory)
    h44 = wrap_admin_ui("/admin/products | /admin/categories | /admin/inventory | /admin/discounts | /admin/banners | /admin/news", "products", """
    <div class="grid-3">
      <div class="card"><div class="card-title">Kho & Cảnh Báo Tồn (/admin/inventory)</div><div style="font-size:11px;">Lọc: Tất cả | Còn hàng | Sắp hết | Hết hàng + Input cập nhật nhanh số lượng tồn.</div></div>
      <div class="card"><div class="card-title">Ưu Đãi & Flash Sale (/admin/discounts)</div><div style="font-size:11px;">Chuyển 2 chế độ form: 💰 Mã Giảm Giá (tiền/%) & ⚡ Flash Sale Khung Giờ Đếm Ngược.</div></div>
      <div class="card"><div class="card-title">Banner & Tin Tức (/admin/banners, /news)</div><div style="font-size:11px;">Thêm/Sửa/Ẩn Slider Banner trang chủ & Bài viết Tin tức cầu lông.</div></div>
    </div>
    <div class="card">
      <div class="card-title">Quản Lý Sản Phẩm & Danh Mục (manage_product, product_form, manage_category, category_form) <span class="btn btn-emerald">+ Thêm Sản Phẩm Mới</span></div>
      <table class="tbl">
        <thead><tr><th>ID</th><th>Tên Sản Phẩm</th><th>Thương Hiệu</th><th>Giá Bán</th><th>Tồn Kho</th><th>Trạng Thái</th><th>Thao tác</th></tr></thead>
        <tbody>
          <tr><td>#01</td><td>Yonex Astrox 100ZZ</td><td>Yonex</td><td>4.490.000đ</td><td>12</td><td><span class="badge bg-green">Active</span></td><td><span class="btn">Sửa (product_form)</span> <span class="btn btn-red">Xóa</span></td></tr>
          <tr><td>#02</td><td>Victor Thruster Ryuga II</td><td>Victor</td><td>3.750.000đ</td><td>3</td><td><span class="badge bg-amber">Sắp hết</span></td><td><span class="btn">Sửa</span> <span class="btn btn-red">Xóa</span></td></tr>
        </tbody>
      </table>
    </div>""")
    render_html_to_png(h44, os.path.join(OUT_DIR, "hinh_44_ui_admin_catalog.png"))

    # 3.15 H45: Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR (/admin/orders, /payments)
    h45 = wrap_admin_ui("/admin/orders | /admin/payments | /admin/invoices", "orders", """
    <div class="grid-2">
      <div class="card">
        <div class="card-title">1. Quản Trị Đơn Hàng & Logistics (manage_order_v1/v2.jsp) <span class="badge bg-blue">State Machine</span></div>
        <table class="tbl">
          <thead><tr><th>Mã đơn</th><th>Khách hàng</th><th>Tổng tiền</th><th>Trạng thái</th><th>Thao tác</th></tr></thead>
          <tbody>
            <tr><td>#DH126</td><td>Trần Minh</td><td>1.850.000đ</td><td><span class="badge bg-amber">Chờ xác nhận</span></td><td><span class="btn btn-emerald">Duyệt Đơn</span></td></tr>
            <tr><td>#DH125</td><td>Nguyễn An</td><td>4.490.000đ</td><td><span class="badge bg-green">Đã giao</span></td><td><span class="btn">Chi tiết</span></td></tr>
          </tbody>
        </table>
      </div>
      <div class="card">
        <div class="card-title">2. Đối Soát Thanh Toán VietQR (manage_payment_v1/v2.jsp)</div>
        <table class="tbl">
          <thead><tr><th>Mã GD</th><th>Đơn hàng</th><th>Số tiền</th><th>Xác minh</th></tr></thead>
          <tbody>
            <tr><td>#TX982</td><td>#DH126</td><td>1.850.000đ</td><td><span class="btn btn-emerald">Xác nhận</span> <span class="btn btn-red">Từ chối</span></td></tr>
            <tr><td>#TX981</td><td>#DH125</td><td>4.490.000đ</td><td><span class="badge bg-green">Đã khớp MB Bank</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="card">
      <div class="card-title">3. Quản Lý Hóa Đơn Điện Tử VAT & Tải .DOCX (/admin/invoices)</div>
      <div style="font-size:11.5px;color:#334155;line-height:1.5;">Hệ thống hỗ trợ duyệt hóa đơn, đóng dấu số điện tử, cấp mã tra cứu công khai và cho phép tải tệp Word .DOCX chuẩn theo mẫu hóa đơn bán hàng.</div>
    </div>""")
    render_html_to_png(h45, os.path.join(OUT_DIR, "hinh_45_ui_admin_orders.png"))

    # 3.16 H46: Quản trị người dùng, Phân quyền & Nhật ký Audit Logs (/admin/users, /logs)
    h46 = wrap_admin_ui("/admin/users | /admin/customer360 | /admin/logs | /error/*", "users", """
    <div class="grid-3">
      <div class="card">
        <div class="card-title">Người Dùng & Phân Quyền (/admin/users)</div>
        <table class="tbl">
          <thead><tr><th>Họ tên</th><th>Email</th><th>Vai trò</th><th>Thao tác</th></tr></thead>
          <tbody>
            <tr><td>Nguyễn Tiến Đạt</td><td>admin@badminton.vn</td><td><span class="badge bg-red">Admin</span></td><td><span class="btn">Phân quyền</span></td></tr>
            <tr><td>Nguyễn Văn An</td><td>khachhang@...</td><td><span class="badge bg-green">Customer</span></td><td><span class="btn">Reset Pass</span></td></tr>
          </tbody>
        </table>
      </div>
      <div class="card">
        <div class="card-title">Hồ Sơ Customer 360° (/admin/customer360)</div>
        <div style="font-size:11px;color:#334155;line-height:1.45;">• Tra cứu toàn diện theo CCCD / MST cá nhân.<br>• Snapshot lịch sử mua sắm, điểm thưởng VIP và tổng doanh thu trọn đời (LTV).</div>
      </div>
      <div class="card">
        <div class="card-title">Nhật Ký Hệ Thống (Audit Logs - /admin/logs)</div>
        <div style="font-size:11px;color:#334155;line-height:1.45;">• Ghi nhận tự động mọi thao tác CRUD vào bảng LOG_HE_THONG.<br>• Lọc theo ngày, người thực hiện & xuất báo cáo CSV/Excel.</div>
      </div>
    </div>
    <div class="card" style="background:#fef2f2;border-color:#fca5a5;">
      <div class="card-title" style="color:#991b1b;">Bộ Trang Báo Lỗi Chuẩn Hóa Toàn Hệ Thống (views/error/403, 404, 500 V1/V2)</div>
      <div style="font-size:11px;color:#7f1d1d;">• <b>403 Forbidden:</b> Chặn truy cập trái phép phân hệ quản trị (AuthFilter). &nbsp;• <b>404 Not Found:</b> Báo sai tài nguyên và gợi ý về /home. &nbsp;• <b>500 Internal Error:</b> Xử lý ngoại lệ an toàn, ẩn tuyệt đối StackTrace.</div>
    </div>""")
    render_html_to_png(h46, os.path.join(OUT_DIR, "hinh_46_ui_admin_users.png"))


# ==============================================================================
# GROUP C: CODESNAP DARK STUDIO VERBATIM JAVA CARDS (VS CODE DARK+ PALETTE)
# ==============================================================================
KW_CTRL = {"if", "else", "for", "while", "try", "catch", "finally", "return", "throw", "break", "continue", "switch", "case"}
KW_DECL = {"package", "import", "public", "private", "protected", "class", "interface", "implements", "extends", "static", "final", "volatile", "transient", "void", "throws", "new", "boolean", "int", "long", "double", "byte", "true", "false", "null", "synchronized", "super", "this"}
JAVA_TYPES = {
    "HikariConfig", "HikariDataSource", "Connection", "PreparedStatement", "ResultSet", "SQLException",
    "DriverManager", "DBConnection", "ProductDAO", "OrderDAO", "UserDAO", "DichVuDanCuocDAO", "ThanhToanDAO",
    "ThongBaoDAO", "HoaDonDAO", "DashboardDAO", "PhieuNhapKhoDAO", "CategoryDAO", "SanPham", "DonHang",
    "ChiTietDonHang", "NguoiDung", "ThanhToan", "ThongBao", "DichVuDanCuoc", "HoaDon", "PhieuNhapKho",
    "BigDecimal", "RoundingMode", "SecretKeyFactory", "PBEKeySpec", "SecureRandom", "MessageDigest",
    "HashedPassword", "KeySpec", "HttpServletRequest", "HttpServletResponse", "HttpSession", "ServletRequest",
    "ServletResponse", "FilterChain", "ServletException", "IOException", "UUID", "Calendar", "LocalDate",
    "Date", "List", "ArrayList", "Map", "Set", "String", "StringBuilder", "Object", "Integer",
    "ValidationUtils", "ProvinceService", "PasswordUtil", "CSRFUtils", "LoginSecurityManager",
    "RedirectUtil", "ViewResolver", "OrderStatus", "PaymentStatus", "DocxInvoiceService",
}

_TOKEN_RE = re.compile(
    r'(?P<comment>//[^\n]*)'
    r'|(?P<string>"(?:\\.|[^"\\])*")'
    r'|(?P<anno>@[A-Za-z_][A-Za-z0-9_]*)'
    r'|(?P<num>\b\d[\d_]*(?:\.\d+)?\b)'
    r'|(?P<word>\b[A-Za-z_][A-Za-z0-9_]*\b)'
)


def highlight_java_line(line_text):
    out = []
    pos = 0
    for m in _TOKEN_RE.finditer(line_text):
        if m.start() > pos:
            out.append(html.escape(line_text[pos:m.start()]))
        tok = m.group(0)
        kind = m.lastgroup
        esc = html.escape(tok)
        if kind == "comment":
            out.append(f'<span class="cm">{esc}</span>')
        elif kind == "string":
            out.append(f'<span class="st">{esc}</span>')
        elif kind == "anno":
            out.append(f'<span class="an">{esc}</span>')
        elif kind == "num":
            out.append(f'<span class="nm">{esc}</span>')
        elif kind == "word":
            if tok in KW_CTRL:
                out.append(f'<span class="kc">{esc}</span>')
            elif tok in KW_DECL:
                out.append(f'<span class="kd">{esc}</span>')
            elif tok in JAVA_TYPES or (tok[0].isupper() and any(c.islower() for c in tok)):
                out.append(f'<span class="tp">{esc}</span>')
            elif m.end() < len(line_text) and line_text[m.end()] == "(":
                out.append(f'<span class="fn">{esc}</span>')
            else:
                out.append(esc)
        pos = m.end()
    if pos < len(line_text):
        out.append(html.escape(line_text[pos:]))
    return "".join(out) or "&nbsp;"


def read_verbatim_slice(rel_path, start_line, end_line):
    abs_p = os.path.join(_REPO_ROOT, rel_path)
    with open(abs_p, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    end_idx = min(end_line, len(lines))
    sliced = lines[start_line - 1:end_idx]
    indents = [len(ln) - len(ln.lstrip(" ")) for ln in sliced if ln.strip()]
    min_ind = min(indents) if indents else 0
    rows = []
    for offset, ln in enumerate(sliced):
        ln_no = start_line + offset
        trimmed = ln[min_ind:] if len(ln) >= min_ind else ln
        rows.append(f'<tr><td class="ln">{ln_no}</td><td class="cd">{highlight_java_line(trimmed)}</td></tr>')
    return rel_path.replace("\\", "/"), f"Lines {start_line}–{end_idx}", "".join(rows), len(sliced)


def render_codesnap_single(rel_path, start_line, end_line, badge_label, out_png):
    path_disp, rng_disp, rows_html, n_lines = read_verbatim_slice(rel_path, start_line, end_line)
    win_h = max(360, 128 + n_lines * 21)
    width = 1180
    file_name = os.path.basename(path_disp)
    doc_html = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  width: {width}px;
  height: {win_h}px;
  background: linear-gradient(135deg, #1e293b 0%, #0f172a 55%, #172554 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px 28px;
  font-family: 'Segoe UI', Roboto, Arial, sans-serif;
  overflow: hidden;
}}
.snap-window {{
  width: 100%;
  background: #1e1e1e;
  border-radius: 14px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: 0 22px 55px rgba(0, 0, 0, 0.65);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}}
.titlebar {{
  height: 40px;
  background: #252526;
  border-bottom: 1px solid #333333;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
}}
.dots {{ display: flex; gap: 7px; }}
.dot {{ width: 12px; height: 12px; border-radius: 50%; }}
.fname {{ font-family: 'Cascadia Code', Consolas, monospace; font-size: 12.5px; color: #e2e8f0; font-weight: 700; }}
.fname span {{ color: #64748b; font-weight: 400; margin-left: 8px; font-size: 11.5px; }}
.lang-pill {{ background: #0f172a; border: 1px solid #38bdf8; color: #38bdf8; font-size: 10.5px; font-weight: 700; padding: 2px 10px; border-radius: 99px; }}
.code-wrap {{ padding: 12px 16px 14px 10px; }}
table.code {{ width: 100%; border-collapse: collapse; font-family: 'Cascadia Code', Consolas, 'Courier New', monospace; font-size: 13px; line-height: 1.48; }}
td.ln {{ width: 42px; text-align: right; padding-right: 12px; color: #525866; user-select: none; vertical-align: top; border-right: 1px solid #2d3139; }}
td.cd {{ padding-left: 14px; white-space: pre-wrap; word-break: break-word; color: #d4d4d4; }}
.kc {{ color: #c586c0; font-weight: 600; }}
.kd {{ color: #569cd6; font-weight: 600; }}
.tp {{ color: #4ec9b0; }}
.fn {{ color: #dcdcaa; }}
.st {{ color: #ce9178; }}
.cm {{ color: #6a9955; font-style: italic; }}
.an {{ color: #dcdcaa; }}
.nm {{ color: #b5cea8; }}
</style></head>
<body>
  <div class="snap-window">
    <div class="titlebar">
      <div class="dots"><div class="dot" style="background:#ff5f56"></div><div class="dot" style="background:#ffbd2e"></div><div class="dot" style="background:#27c93f"></div></div>
      <div class="fname">{html.escape(file_name)} <span>({html.escape(path_disp)} • {html.escape(rng_disp)})</span></div>
      <div class="lang-pill">{html.escape(badge_label)}</div>
    </div>
    <div class="code-wrap"><table class="code">{rows_html}</table></div>
  </div>
</body></html>"""
    render_html_to_png(doc_html, out_png, width=width, height=win_h)


def render_ch3_codesnaps():
    specs = [
        ("src/main/java/com/javaweb/connect/DBConnection.java", 53, 92, "JAVA • VÙNG KẾT NỐI HIKARICP", "code_db_hikaricp.png"),
        ("src/main/java/com/javaweb/dao/ProductDAO.java", 38, 86, "JDBC • TRUY VẤN GỘP ẢNH CHỐNG N+1", "code_product_nplus1.png"),
        ("src/main/java/com/javaweb/servlet/RegisterServlet.java", 161, 208, "SERVLET • ĐĂNG KÝ KIỂM TRA ĐỦ 18 TUỔI", "code_register_age18.png"),
        ("src/main/java/com/javaweb/servlet/LoginServlet.java", 149, 204, "SECURITY • CHỐNG DÒ QUÉT MẬT KHẨU", "code_login_bruteforce.png"),
        ("src/main/java/com/javaweb/utils/PasswordUtil.java", 45, 78, "MÃ HÓA • BĂM MẬT KHẨU PBKDF2", "code_pbkdf2_hash.png"),
        ("src/main/java/com/javaweb/filter/CSRFFilter.java", 67, 96, "BỘ LỌC • PHÒNG CHỐNG TẤN CÔNG CSRF", "code_csrf_filter.png"),
        ("src/main/java/com/javaweb/servlet/ProductListServlet.java", 28, 74, "SERVLET • TÌM KIẾM & BỘ LỌC ĐA TIÊU CHÍ", "code_product_filter.png"),
        ("src/main/java/com/javaweb/utils/ViewResolver.java", 23, 59, "ĐIỀU HƯỚNG • PHÂN GIẢI GIAO DIỆN V1 / V2", "code_viewresolver_v1v2.png"),
        ("src/main/java/com/javaweb/servlet/CheckoutServlet.java", 114, 145, "BẢO VỆ GIAO DỊCH • TOKEN CHỐNG TRÙNG ĐƠN", "code_checkout_idempotency.png"),
        ("src/main/java/com/javaweb/dao/OrderDAO.java", 98, 133, "SQL • GIAO DỊCH ĐẶT HÀNG NGUYÊN TỬ ACID", "code_order_acid.png"),
        ("src/main/java/com/javaweb/servlet/TechnicianServlet.java", 144, 199, "KỸ THUẬT • THÔNG BÁO TIẾN ĐỘ CĂNG CƯỚC", "code_technician_stringing.png"),
        ("src/main/java/com/javaweb/servlet/CustomerDebtServlet.java", 150, 209, "FINTECH • CỔNG VIETQR & ĐỐI SOÁT", "code_debt_vietqr.png"),
        ("src/main/java/com/javaweb/servlet/InvoiceDocxExportServlet.java", 73, 99, "XUẤT HÓA ĐƠN WORD .DOCX • CHỐNG IDOR", "code_invoice_docx_idor.png"),
        ("src/main/java/com/javaweb/servlet/AdminFinancialPnlServlet.java", 39, 84, "TÀI CHÍNH • TÍNH TOÁN LÃI LỖ P&L", "code_admin_pnl.png"),
    ]
    for rel_p, s_ln, e_ln, badge, fn in specs:
        render_codesnap_single(rel_p, s_ln, e_ln, badge, os.path.join(OUT_DIR, fn))


def main():
    print("1. Rendering 16 UI Mockups...")
    render_ui_mockups()
    print("2. Rendering 14 CodeSnap Snapshots...")
    render_ch3_codesnaps()
    print("All visuals rendered successfully.")


if __name__ == "__main__":
    main()
