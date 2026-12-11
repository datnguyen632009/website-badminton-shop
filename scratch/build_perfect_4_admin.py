# -*- coding: utf-8 -*-
"""
Build Perfect 4 Admin Figures (Hình 43, 44, 45, 46)
Fixes:
1. "Thanh toán" in sidebar: clean pill badge "2", no leaked '0}">', no 'Yonex Pro Series'.
2. Active navigation menu accurately set for each screen:
   - 43: Dashboard (active)
   - 44: Sản phẩm (active)
   - 45: Đơn hàng (active)
   - 46: Người dùng (active)
3. Full height dark sidebar down to logout button, 100% NO white gap on the left.
4. Screen 45 (Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR):
   - Clean, rich order data table with realistic orders (#DH-10028, #DH-10027, #DH-10026)
   - Customer names (Nguyễn Tiến Đạt, Trần Hoàng Nam, Lê Văn Thịnh)
   - VietQR payment badges ('Đã đối soát (PAID)', 'COD Tiền mặt')
   - Order status badges ('Chờ xác nhận', 'Đang giao', 'Hoàn thành')
5. Screen 43 (Admin Dashboard):
   - Revenue Chart SVG with 7 days bars
   - Doughnut Chart SVG with order status breakdown
   - Top 5 products table with real badminton rackets
6. Screen 44 (Catalog & Inventory):
   - Clean products table with 5 rackets (Yonex, Lining, Victor, Mizuno, Apacs)
7. Screen 46 (Users & Audit):
   - Clean user table with 2 users (Admin Master, Nguyễn Tiến Đạt), CCCD, MST, PBKDF2 badges
"""

import os
import re
import sys
from playwright.sync_api import sync_playwright
from PIL import Image

REPO_ROOT = os.path.abspath(r"d:\website badminton")
FIG_DIR = os.path.join(REPO_ROOT, "docs", "Báo Cáo", "figures")
UI_DIR = os.path.join(REPO_ROOT, "ui_design_screenshots")

os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(UI_DIR, exist_ok=True)

# 1. Clean Sidebar HTML Generator
def generate_sidebar_html(active_id):
    """
    active_id: 'dashboard' | 'products' | 'orders' | 'users'
    """
    def nav_class(item_id):
        return "sidebar-nav-link active" if item_id == active_id else "sidebar-nav-link"

    return f"""
    <aside class="admin-sidebar" id="adminSidebar">
        <!-- Brand / Header -->
        <div class="sidebar-brand-block p-3 d-flex align-items-center gap-2 border-bottom border-secondary border-opacity-25">
            <div class="brand-icon-box bg-emerald text-white rounded-3 d-flex align-items-center justify-content-center" style="width: 38px; height: 38px; background: linear-gradient(135deg, #059669, #10b981);">
                <i class="bi bi-shield-lock-fill fs-5"></i>
            </div>
            <div>
                <div class="fw-black text-white lh-1 font-mono" style="font-size: 1.05rem; letter-spacing: 0.5px;">APEX 4.0 PRO</div>
                <div class="text-emerald small" style="font-size: 0.7rem; color: #34d399;"><span class="badge-dot bg-success me-1"></span>Hệ thống: Trực tuyến 100% DB</div>
            </div>
        </div>

        <!-- Search Bar -->
        <div class="px-3 pt-3 pb-2">
            <div class="sidebar-search-box position-relative">
                <i class="bi bi-search position-absolute top-50 start-0 translate-middle-y ms-2.5 text-secondary" style="font-size: 0.75rem;"></i>
                <input type="text" class="form-control form-control-sm bg-dark text-white border-secondary border-opacity-25 ps-4 py-1.5" placeholder="Tìm nhanh menu (Ctrl+/)..." style="font-size: 0.78rem; border-radius: 8px;">
            </div>
        </div>

        <!-- Navigation Menu Items -->
        <div class="sidebar-menu-nav px-2 py-1 flex-grow-1" style="overflow-y: visible;">
            <div class="sidebar-nav-group-title text-secondary text-uppercase fw-bold px-2 pt-2 pb-1" style="font-size: 0.65rem; letter-spacing: 0.08em;">Tổng Quan &amp; Báo Cáo</div>
            <a href="admin/dashboard" class="{nav_class('dashboard')}">
                <i class="bi bi-speedometer2 me-2.5"></i>
                <span>Dashboard</span>
            </a>
            <a href="admin/financial" class="{nav_class('financial')}">
                <i class="bi bi-graph-up-arrow me-2.5"></i>
                <span>Báo cáo Lãi/Lỗ P&amp;L</span>
            </a>
            <a href="admin/reports" class="{nav_class('reports')}">
                <i class="bi bi-file-earmark-bar-graph me-2.5"></i>
                <span>Xuất báo cáo</span>
            </a>

            <div class="sidebar-nav-group-title text-secondary text-uppercase fw-bold px-2 pt-3 pb-1" style="font-size: 0.65rem; letter-spacing: 0.08em;">Kinh Doanh &amp; Đơn Hàng</div>
            <a href="admin/products" class="{nav_class('products')}">
                <i class="bi bi-box-seam-fill me-2.5"></i>
                <span>Sản phẩm</span>
            </a>
            <a href="admin/categories" class="{nav_class('categories')}">
                <i class="bi bi-grid-fill me-2.5"></i>
                <span>Danh mục</span>
            </a>
            <a href="admin/orders" class="{nav_class('orders')}">
                <i class="bi bi-bag-check-fill me-2.5"></i>
                <span>Đơn hàng</span>
            </a>
            <a href="admin/payments" class="{nav_class('payments')}">
                <i class="bi bi-credit-card-2-front-fill me-2.5"></i>
                <span>Thanh toán</span>
                <span class="badge bg-warning text-dark rounded-pill ms-auto fw-bold" style="font-size: 0.65rem;" title="2 thanh toán chờ duyệt">2</span>
            </a>
            <a href="admin/invoices" class="{nav_class('invoices')}">
                <i class="bi bi-receipt-cutoff me-2.5"></i>
                <span>Hóa đơn</span>
            </a>
            <a href="admin/inventory" class="{nav_class('inventory')}">
                <i class="bi bi-boxes me-2.5"></i>
                <span>Kho &amp; Tồn kho</span>
            </a>
            <a href="admin/discounts" class="{nav_class('discounts')}">
                <i class="bi bi-ticket-perforated-fill me-2.5"></i>
                <span>Mã giảm giá</span>
            </a>

            <div class="sidebar-nav-group-title text-secondary text-uppercase fw-bold px-2 pt-3 pb-1" style="font-size: 0.65rem; letter-spacing: 0.08em;">Dịch Vụ Cầu Lông &amp; Hậu Mãi</div>
            <a href="admin/stringing" class="{nav_class('stringing')}">
                <i class="bi bi-tools me-2.5"></i>
                <span>Căng cước đan vợt</span>
            </a>
            <a href="admin/warranty" class="{nav_class('warranty')}">
                <i class="bi bi-shield-check me-2.5"></i>
                <span>Bảo hành Serial Laser</span>
            </a>
            <a href="admin/customers" class="{nav_class('customers')}">
                <i class="bi bi-person-bounding-box me-2.5"></i>
                <span>Khách hàng 360</span>
            </a>
            <a href="admin/rewards" class="{nav_class('rewards')}">
                <i class="bi bi-gem me-2.5"></i>
                <span>Điểm thưởng &amp; VIP</span>
            </a>

            <div class="sidebar-nav-group-title text-secondary text-uppercase fw-bold px-2 pt-3 pb-1" style="font-size: 0.65rem; letter-spacing: 0.08em;">Hệ Thống &amp; Phân Quyền</div>
            <a href="admin/users" class="{nav_class('users')}">
                <i class="bi bi-people-fill me-2.5"></i>
                <span>Người dùng</span>
            </a>
            <a href="admin/logs" class="{nav_class('logs')}">
                <i class="bi bi-journal-text me-2.5"></i>
                <span>Nhật ký hệ thống</span>
            </a>
        </div>

        <!-- Sidebar Bottom User Card & Logout -->
        <div class="sidebar-bottom p-3 border-top border-secondary border-opacity-25" style="background: rgba(0,0,0,0.25);">
            <div class="d-flex align-items-center gap-2 mb-2.5">
                <div class="avatar-circle rounded-circle bg-emerald text-white fw-bold d-flex align-items-center justify-content-center" style="width: 36px; height: 36px; background: #059669; font-size: 0.85rem;">QM</div>
                <div class="text-truncate">
                    <div class="fw-bold text-white small text-truncate" style="font-size: 0.8rem;">Quản Trị Viên (Admin Master)</div>
                    <div class="text-secondary" style="font-size: 0.68rem; color: #94a3b8;">admin@badminton.com</div>
                </div>
            </div>
            <div class="d-flex align-items-center gap-2">
                <span class="badge bg-primary-subtle text-primary border border-primary-subtle px-2 py-1 small" style="font-size: 0.68rem;">APEX 4.0</span>
                <a href="logout" class="btn btn-outline-danger btn-sm ms-auto py-0.5 px-2.5 d-flex align-items-center gap-1" style="font-size: 0.75rem; border-radius: 6px;">
                    <i class="bi bi-box-arrow-right"></i> Đăng xuất
                </a>
            </div>
        </div>
    </aside>
    """

# 2. Header Generator
def generate_admin_header():
    return """
    <header class="admin-topbar d-flex align-items-center justify-content-between px-4 py-2.5 border-bottom" style="background: #ffffff; border-color: #e2e8f0 !important; height: 60px;">
        <div class="d-flex align-items-center gap-3">
            <span class="badge bg-success-subtle text-success border border-success-subtle px-2.5 py-1 fw-bold" style="font-size: 0.75rem;">
                <i class="bi bi-lightning-charge-fill me-1"></i> VIP ADMIN PANEL - APEX 4.0
            </span>
            <span class="text-muted small">/ BadmintonShop <span class="badge bg-secondary-subtle text-secondary font-mono">ENTERPRISE 2026</span></span>
        </div>
        <div class="d-flex align-items-center gap-3">
            <button class="btn btn-sm btn-outline-secondary rounded-pill px-3 py-1 d-flex align-items-center gap-1.5" style="font-size: 0.78rem;">
                <i class="bi bi-plus-circle"></i> Tạo Nhanh
            </button>
            <div class="position-relative">
                <i class="bi bi-bell fs-5 text-secondary"></i>
                <span class="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger" style="font-size: 0.6rem;">22</span>
            </div>
            <div class="btn-group btn-group-sm" role="group">
                <button type="button" class="btn btn-success active px-2.5 py-0.5 fw-bold" style="font-size: 0.72rem;"><i class="bi bi-check2"></i> V1 Classic</button>
                <button type="button" class="btn btn-outline-secondary px-2.5 py-0.5" style="font-size: 0.72rem;">V2 Cyber</button>
            </div>
            <div class="d-flex align-items-center gap-2 ps-2 border-start border-secondary border-opacity-25">
                <div class="rounded-circle bg-emerald text-white fw-bold d-flex align-items-center justify-content-center" style="width: 32px; height: 32px; background: #059669; font-size: 0.8rem;">QM</div>
                <div class="d-none d-md-block text-start lh-1">
                    <div class="fw-bold text-dark" style="font-size: 0.78rem;">Quản Trị Viên (Admin)</div>
                    <span class="badge bg-danger-subtle text-danger" style="font-size: 0.6rem;">ADMIN PRO</span>
                </div>
            </div>
            <a href="admin/dashboard" class="btn btn-sm btn-outline-secondary px-2.5 py-1" style="font-size: 0.78rem;" title="Về Dashboard">
                <i class="bi bi-speedometer2"></i> Dashboard
            </a>
            <a href="logout" class="btn btn-sm btn-outline-danger px-2.5 py-1" style="font-size: 0.78rem;" title="Đăng xuất">
                <i class="bi bi-power"></i> Đăng xuất
            </a>
        </div>
    </header>
    """

# 3. Base Template Assembly
ADMIN_GLOBAL_CSS = """
<style>
  :root {
    --bs-primary: #059669;
    --bs-primary-rgb: 5, 150, 105;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0 !important;
    padding: 0 !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    background: #0b1329 !important;
    color: #0f172a;
    width: 100% !important;
    min-height: 100vh !important;
  }
  .admin-shell {
    display: flex !important;
    flex-direction: row !important;
    align-items: stretch !important;
    width: 100% !important;
    min-height: 100vh !important;
    background: #0b1329 !important;
  }
  /* Left Sidebar Enforced */
  .admin-sidebar {
    width: 260px !important;
    min-width: 260px !important;
    max-width: 260px !important;
    flex: 0 0 260px !important;
    background: linear-gradient(180deg, #0b1329 0%, #0f172a 60%, #090e1a 100%) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
    display: flex !important;
    flex-direction: column !important;
    min-height: 100% !important;
    position: relative !important;
    z-index: 100 !important;
  }
  .sidebar-nav-link {
    display: flex !important;
    align-items: center !important;
    padding: 0.55rem 0.85rem !important;
    color: #94a3b8 !important;
    text-decoration: none !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    border-radius: 8px !important;
    margin-bottom: 2px !important;
    transition: all 0.15s ease !important;
  }
  .sidebar-nav-link:hover {
    color: #ffffff !important;
    background: rgba(255, 255, 255, 0.06) !important;
  }
  .sidebar-nav-link.active {
    color: #ffffff !important;
    background: linear-gradient(135deg, #059669, #10b981) !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 14px rgba(5, 150, 105, 0.35) !important;
  }
  .sidebar-nav-link.active i {
    color: #ffffff !important;
  }
  .sidebar-nav-link i {
    font-size: 1rem !important;
    color: #64748b;
  }
  /* Main Right Wrap */
  .admin-main-wrap {
    width: calc(100% - 260px) !important;
    flex: 1 1 calc(100% - 260px) !important;
    display: flex !important;
    flex-direction: column !important;
    background: #f8fafc !important;
    min-height: 100vh !important;
  }
  .admin-main-content {
    flex: 1 0 auto !important;
    padding: 1.5rem !important;
  }
  .admin-footer {
    padding: 1rem 1.5rem !important;
    background: #ffffff !important;
    border-top: 1px solid #e2e8f0 !important;
    font-size: 0.78rem !important;
    color: #64748b !important;
  }
  /* Hero Banner */
  .admin-hero-banner {
    background: linear-gradient(135deg, #0b1329 0%, #1e293b 100%) !important;
    border-radius: 16px !important;
    padding: 1.5rem 1.75rem !important;
    margin-bottom: 1.5rem !important;
    color: #ffffff !important;
    box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.15) !important;
  }
  .vip-hologram-tag {
    background: rgba(16, 185, 129, 0.15);
    color: #34d399;
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    font-size: 0.68rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-family: 'JetBrains Mono', monospace;
  }
  .badge-pulse-success {
    background: rgba(16, 185, 129, 0.15);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    font-size: 0.68rem;
    font-weight: 600;
  }
  .vip-shimmer-text-gold {
    color: #fbbf24;
    text-shadow: 0 0 12px rgba(251, 191, 36, 0.4);
  }
  /* Card Apex */
  .card-apex {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 16px !important;
    box-shadow: 0 4px 15px -2px rgba(15, 23, 42, 0.04) !important;
    overflow: hidden !important;
    margin-bottom: 1.25rem !important;
  }
  .table-apex th {
    font-size: 0.74rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
    color: #64748b !important;
    background: #f8fafc !important;
    border-bottom: 2px solid #e2e8f0 !important;
    padding: 0.85rem 1rem !important;
  }
  .table-apex td {
    padding: 0.9rem 1rem !important;
    vertical-align: middle !important;
    border-bottom: 1px solid #f1f5f9 !important;
    font-size: 0.86rem !important;
  }
  .table-apex tbody tr:hover { background-color: #f8fafc !important; }
  .font-mono { font-family: 'JetBrains Mono', monospace !important; }
  ::-webkit-scrollbar { display: none !important; }
</style>
"""

def wrap_admin_page(sidebar_active_id, main_content_html):
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Panel - Badminton Shop Enterprise</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
    {ADMIN_GLOBAL_CSS}
</head>
<body>
<div class="admin-shell">
    {generate_sidebar_html(sidebar_active_id)}
    <div class="admin-main-wrap">
        {generate_admin_header()}
        <main class="admin-main-content">
            {main_content_html}
        </main>
        <footer class="admin-footer d-flex justify-content-between align-items-center">
            <div>&copy; 2026 <strong>Badminton Shop</strong> - Hệ Thống APEX 4.0 Pro | Quản Trị Hệ Thống Doanh Nghiệp</div>
            <div>Trực tuyến 100% CSDL SQL Server | Thời gian máy chủ: 16/11/2026 14:30:00</div>
        </footer>
    </div>
</div>
</body>
</html>"""

print("Generator functions ready.")

# ---------------------------------------------------------------------------
# 4 SCREEN CONTENT DEFINITIONS
# ---------------------------------------------------------------------------

def content_hinh_43():
    """Giao diện Admin Dashboard (Hình 43)"""
    return """
    <!-- Hero Banner -->
    <div class="admin-hero-banner d-flex justify-content-between align-items-center flex-wrap gap-3">
        <div>
            <div class="d-flex align-items-center gap-2 mb-1.5 flex-wrap">
                <span class="vip-hologram-tag"><i class="bi bi-broadcast"></i> APEX ENTERPRISE 4.0 VIP PRO</span>
                <span class="badge-pulse-success"><i class="bi bi-check-circle-fill"></i> Trực Tuyến Thời Gian Thực 100% DB</span>
            </div>
            <h2 class="admin-hero-title mb-1 text-white fw-bold" style="font-size: 1.65rem;">
                Dashboard Quản Trị &amp; Báo Cáo <span class="vip-shimmer-text-gold">(Executive Cockpit)</span>
            </h2>
            <p class="text-white-50 mb-0 small" style="font-size: 0.85rem;">
                Trung tâm chỉ huy vận hành bán lẻ vợt cầu lông toàn diện: thống kê doanh thu, lưu lượng đơn hàng, xuất hóa đơn VAT và đối soát VietQR.
            </p>
        </div>
        <div class="d-flex align-items-center gap-2">
            <button class="btn btn-outline-light btn-sm px-3 py-1.5 rounded-pill"><i class="bi bi-download"></i> Xuất Báo Cáo</button>
            <button class="btn btn-success btn-sm px-3.5 py-1.5 rounded-pill fw-bold" style="background: #10b981; border: none;"><i class="bi bi-arrow-repeat"></i> Làm Mới Dữ Liệu</button>
        </div>
    </div>

    <!-- 4 KPI Stat Cards -->
    <div class="row g-3 mb-4">
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm position-relative overflow-hidden" style="background: linear-gradient(135deg, #059669 0%, #10b981 100%);">
                <div class="d-flex justify-content-between align-items-start mb-2">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem; letter-spacing: 0.05em;">DOANH THU THỰC TẾ</span>
                    <i class="bi bi-cash-stack fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white mb-1" style="font-size: 1.85rem;">128.500.000 ₫</div>
                <div class="small text-white text-opacity-75" style="font-size: 0.75rem;"><i class="bi bi-arrow-up-right me-1 text-warning fw-bold"></i>+18.5% so với tháng trước</div>
            </div>
        </div>
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm position-relative overflow-hidden" style="background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%);">
                <div class="d-flex justify-content-between align-items-start mb-2">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem; letter-spacing: 0.05em;">TỔNG ĐƠN HÀNG</span>
                    <i class="bi bi-bag-check-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white mb-1" style="font-size: 1.85rem;">142 đơn</div>
                <div class="small text-white text-opacity-75" style="font-size: 0.75rem;"><i class="bi bi-check-circle me-1 text-white"></i>+12 đơn mới hôm nay (Tỷ lệ 98.2%)</div>
            </div>
        </div>
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm position-relative overflow-hidden" style="background: linear-gradient(135deg, #0891b2 0%, #06b6d4 100%);">
                <div class="d-flex justify-content-between align-items-start mb-2">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem; letter-spacing: 0.05em;">KHÁCH HÀNG</span>
                    <i class="bi bi-people-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white mb-1" style="font-size: 1.85rem;">89 thành viên</div>
                <div class="small text-white text-opacity-75" style="font-size: 0.75rem;"><i class="bi bi-gem me-1 text-warning"></i>+6 thành viên VIP hạng Diamond</div>
            </div>
        </div>
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm position-relative overflow-hidden" style="background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%);">
                <div class="d-flex justify-content-between align-items-start mb-2">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem; letter-spacing: 0.05em;">TỒN KHO KHẢ DỤNG</span>
                    <i class="bi bi-box-seam-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white mb-1" style="font-size: 1.85rem;">324 sản phẩm</div>
                <div class="small text-white text-opacity-75" style="font-size: 0.75rem;"><i class="bi bi-shield-check me-1"></i>100% mẫu vợt sẵn sàng giao hàng</div>
            </div>
        </div>
    </div>

    <!-- Charts Row -->
    <div class="row g-3 mb-4">
        <!-- Revenue Bar Chart -->
        <div class="col-lg-8">
            <div class="card-apex p-3.5 h-100">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <div>
                        <h5 class="fw-bold mb-0 text-dark" style="font-size: 1rem;"><i class="bi bi-bar-chart-fill text-success me-2"></i>Doanh Thu Bán Hàng 7 Ngày Gần Nhất (VNĐ)</h5>
                        <div class="text-muted small" style="font-size: 0.75rem;">Dữ liệu tự động đồng bộ từ đơn hàng đã hoàn thành và đối soát VietQR</div>
                    </div>
                    <span class="badge bg-success-subtle text-success px-2.5 py-1 font-mono fw-bold">Tổng 7 ngày: 128.5M</span>
                </div>
                <!-- Clean SVG Bar Chart -->
                <div class="chart-container" style="height: 220px; width: 100%;">
                    <svg viewBox="0 0 650 200" style="width: 100%; height: 100%;" preserveAspectRatio="none">
                        <!-- Horizontal Grid Lines -->
                        <line x1="50" y1="20" x2="630" y2="20" stroke="#f1f5f9" stroke-width="1"/>
                        <text x="40" y="24" fill="#94a3b8" font-size="10" text-anchor="end" font-family="JetBrains Mono">25M</text>
                        <line x1="50" y1="65" x2="630" y2="65" stroke="#f1f5f9" stroke-width="1"/>
                        <text x="40" y="69" fill="#94a3b8" font-size="10" text-anchor="end" font-family="JetBrains Mono">20M</text>
                        <line x1="50" y1="110" x2="630" y2="110" stroke="#f1f5f9" stroke-width="1"/>
                        <text x="40" y="114" fill="#94a3b8" font-size="10" text-anchor="end" font-family="JetBrains Mono">15M</text>
                        <line x1="50" y1="155" x2="630" y2="155" stroke="#f1f5f9" stroke-width="1"/>
                        <text x="40" y="159" fill="#94a3b8" font-size="10" text-anchor="end" font-family="JetBrains Mono">10M</text>
                        <line x1="50" y1="175" x2="630" y2="175" stroke="#cbd5e1" stroke-width="1.5"/>

                        <!-- Bars: T2: 14.5M, T3: 18.2M, T4: 21.0M, T5: 16.8M, T6: 24.5M, T7: 19.8M, CN: 13.7M -->
                        <!-- Bar T2 (14.5M -> height 108 -> y=67) -->
                        <rect x="80" y="70" width="36" height="105" rx="6" fill="#10b981"/>
                        <text x="98" y="62" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">14.5M</text>
                        <text x="98" y="190" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">T2 (10/11)</text>

                        <!-- Bar T3 (18.2M -> height 135 -> y=40) -->
                        <rect x="160" y="45" width="36" height="130" rx="6" fill="#10b981"/>
                        <text x="178" y="37" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">18.2M</text>
                        <text x="178" y="190" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">T3 (11/11)</text>

                        <!-- Bar T4 (21.0M -> height 155 -> y=20) -->
                        <rect x="240" y="25" width="36" height="150" rx="6" fill="#059669"/>
                        <text x="258" y="18" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">21.0M</text>
                        <text x="258" y="190" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">T4 (12/11)</text>

                        <!-- Bar T5 (16.8M) -->
                        <rect x="320" y="55" width="36" height="120" rx="6" fill="#10b981"/>
                        <text x="338" y="47" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">16.8M</text>
                        <text x="338" y="190" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">T5 (13/11)</text>

                        <!-- Bar T6 (24.5M - Peak) -->
                        <rect x="400" y="10" width="36" height="165" rx="6" fill="#047857"/>
                        <text x="418" y="7" fill="#065f46" font-size="10" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">24.5M ★</text>
                        <text x="418" y="190" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">T6 (14/11)</text>

                        <!-- Bar T7 (19.8M) -->
                        <rect x="480" y="35" width="36" height="140" rx="6" fill="#10b981"/>
                        <text x="498" y="27" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">19.8M</text>
                        <text x="498" y="190" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">T7 (15/11)</text>

                        <!-- Bar CN (13.7M) -->
                        <rect x="560" y="76" width="36" height="99" rx="6" fill="#34d399"/>
                        <text x="578" y="68" fill="#065f46" font-size="10" font-weight="700" text-anchor="middle" font-family="JetBrains Mono">13.7M</text>
                        <text x="578" y="190" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">CN (16/11)</text>
                    </svg>
                </div>
            </div>
        </div>

        <!-- Order Status Doughnut -->
        <div class="col-lg-4">
            <div class="card-apex p-3.5 h-100">
                <h5 class="fw-bold mb-1 text-dark" style="font-size: 1rem;"><i class="bi bi-pie-chart-fill text-primary me-2"></i>Tỷ Lệ Xử Lý Đơn Hàng</h5>
                <div class="text-muted small mb-3" style="font-size: 0.75rem;">Phân loại theo quy trình State Machine</div>
                <div class="d-flex align-items-center justify-content-center my-2" style="height: 140px;">
                    <svg viewBox="0 0 160 160" width="130" height="130">
                        <circle cx="80" cy="80" r="55" fill="none" stroke="#f1f5f9" stroke-width="22"/>
                        <!-- Hoàn thành 67% (059669) -->
                        <circle cx="80" cy="80" r="55" fill="none" stroke="#059669" stroke-width="22" stroke-dasharray="231 345" stroke-dashoffset="0"/>
                        <!-- Đang giao 17% (2563eb) -->
                        <circle cx="80" cy="80" r="55" fill="none" stroke="#2563eb" stroke-width="22" stroke-dasharray="58 345" stroke-dashoffset="-231"/>
                        <!-- Chờ duyệt 8% (d97706) -->
                        <circle cx="80" cy="80" r="55" fill="none" stroke="#f59e0b" stroke-width="22" stroke-dasharray="28 345" stroke-dashoffset="-289"/>
                        <!-- Đang xử lý 6% (0891b2) -->
                        <circle cx="80" cy="80" r="55" fill="none" stroke="#06b6d4" stroke-width="22" stroke-dasharray="20 345" stroke-dashoffset="-317"/>
                        <text x="80" y="78" text-anchor="middle" font-size="18" font-weight="800" fill="#0f172a" font-family="JetBrains Mono">142</text>
                        <text x="80" y="93" text-anchor="middle" font-size="9" font-weight="600" fill="#64748b">TỔNG ĐƠN</text>
                    </svg>
                </div>
                <div class="row g-2 pt-2 border-top text-center" style="font-size: 0.72rem;">
                    <div class="col-6 text-start"><span class="badge bg-success rounded-circle p-1 me-1"></span> Hoàn thành: <strong>95</strong> (67%)</div>
                    <div class="col-6 text-start"><span class="badge bg-primary rounded-circle p-1 me-1"></span> Đang giao: <strong>24</strong> (17%)</div>
                    <div class="col-6 text-start"><span class="badge bg-warning rounded-circle p-1 me-1"></span> Chờ duyệt: <strong>12</strong> (8%)</div>
                    <div class="col-6 text-start"><span class="badge bg-info rounded-circle p-1 me-1"></span> Đang xử lý: <strong>8</strong> (6%)</div>
                </div>
            </div>
        </div>
    </div>

    <!-- Top 5 Best-Selling Products Table -->
    <div class="card-apex p-3.5 mb-2">
        <div class="d-flex justify-content-between align-items-center mb-3">
            <div>
                <h5 class="fw-bold mb-0 text-dark" style="font-size: 1rem;"><i class="bi bi-trophy-fill text-warning me-2"></i>Top 5 Cây Vợt Bán Chạy Nhất (Tháng 11/2026)</h5>
                <div class="text-muted small" style="font-size: 0.75rem;">Xếp hạng tự động dựa trên số lượng đơn hàng chốt thành công trong CSDL</div>
            </div>
            <a href="admin/products" class="btn btn-sm btn-outline-success rounded-pill px-3 py-1 fw-bold" style="font-size: 0.78rem;">Xem toàn bộ 100 sản phẩm <i class="bi bi-arrow-right"></i></a>
        </div>
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0 table-apex">
                <thead>
                    <tr>
                        <th style="width: 60px;" class="text-center">Hạng</th>
                        <th>Tên Vợt &amp; Thông Số</th>
                        <th>Hãng Sản Xuất</th>
                        <th class="text-center">Số Lượng Bán</th>
                        <th class="text-end font-mono">Doanh Thu Thu Được</th>
                        <th class="text-center">Tồn Kho</th>
                        <th class="text-center">Trạng Thái</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td class="text-center"><span class="badge bg-warning text-dark font-mono fw-black px-2 py-1 rounded-3">#1</span></td>
                        <td>
                            <div class="fw-bold text-dark">Yonex Astrox 88D Pro 2026</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Trọng lượng: 4U (83g) | Lực căng: 28-31 lbs | Chuyên công smash</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Yonex Japan</span></td>
                        <td class="text-center fw-bold font-mono text-success fs-6">48 cây</td>
                        <td class="text-end fw-bold font-mono text-dark">215.520.000 ₫</td>
                        <td class="text-center font-mono">12 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Sẵn hàng</span></td>
                    </tr>
                    <tr>
                        <td class="text-center"><span class="badge bg-secondary-subtle text-secondary font-mono fw-bold px-2 py-1 rounded-3">#2</span></td>
                        <td>
                            <div class="fw-bold text-dark">Lining Axforce 80 Chen Long Edition</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Trọng lượng: 4U (84g) | Cán mỏng G5 | Vợt thi đấu thế vận hội</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Li-Ning</span></td>
                        <td class="text-center fw-bold font-mono text-success fs-6">35 cây</td>
                        <td class="text-end fw-bold font-mono text-dark">143.150.000 ₫</td>
                        <td class="text-center font-mono">8 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Sẵn hàng</span></td>
                    </tr>
                    <tr>
                        <td class="text-center"><span class="badge bg-secondary-subtle text-secondary font-mono fw-bold px-2 py-1 rounded-3">#3</span></td>
                        <td>
                            <div class="fw-bold text-dark">Victor Thruster Ryuga II (Rồng Lửa)</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Thân cứng Pyrofil | Đập cầu cắm sân | Chữ ký Lee Zii Jia</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Victor Taiwan</span></td>
                        <td class="text-center fw-bold font-mono text-success fs-6">29 cây</td>
                        <td class="text-end fw-bold font-mono text-dark">115.710.000 ₫</td>
                        <td class="text-center font-mono">15 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Sẵn hàng</span></td>
                    </tr>
                    <tr>
                        <td class="text-center"><span class="badge bg-secondary-subtle text-secondary font-mono fw-bold px-2 py-1 rounded-3">#4</span></td>
                        <td>
                            <div class="fw-bold text-dark">Mizuno Fortius 11 Quick Pro</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Khung khí động học Aero Hexagram | Tốc độ phản tạt thần tốc</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Mizuno Japan</span></td>
                        <td class="text-center fw-bold font-mono text-success fs-6">22 cây</td>
                        <td class="text-end fw-bold font-mono text-dark">92.400.000 ₫</td>
                        <td class="text-center font-mono">6 cây</td>
                        <td class="text-center"><span class="badge bg-warning-subtle text-warning border border-warning">Sắp hết</span></td>
                    </tr>
                    <tr>
                        <td class="text-center"><span class="badge bg-secondary-subtle text-secondary font-mono fw-bold px-2 py-1 rounded-3">#5</span></td>
                        <td>
                            <div class="fw-bold text-dark">Apacs Z Ziggler Quốc Dân</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Khung Compact Quad Voltaic siêu bền chịu căng tới 38 lbs</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Apacs</span></td>
                        <td class="text-center fw-bold font-mono text-success fs-6">19 cây</td>
                        <td class="text-end fw-bold font-mono text-dark">31.350.000 ₫</td>
                        <td class="text-center font-mono">25 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Sẵn hàng</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
    """

def content_hinh_44():
    """Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá (Hình 44)"""
    return """
    <!-- Hero Banner -->
    <div class="admin-hero-banner d-flex justify-content-between align-items-center flex-wrap gap-3">
        <div>
            <div class="d-flex align-items-center gap-2 mb-1.5 flex-wrap">
                <span class="vip-hologram-tag"><i class="bi bi-box-seam"></i> CATALOG &amp; INVENTORY APEX 2026</span>
                <span class="badge-pulse-success"><i class="bi bi-database-check"></i> 100 Mẫu Vợt Sẵn Sàng Giao Dịch</span>
            </div>
            <h2 class="admin-hero-title mb-1 text-white fw-bold" style="font-size: 1.65rem;">
                Quản Trị Sản Phẩm &amp; Danh Mục Hàng Hóa <span class="vip-shimmer-text-gold">(Catalog Management)</span>
            </h2>
            <p class="text-white-50 mb-0 small" style="font-size: 0.85rem;">
                Quản lý kho 100 mẫu vợt, cập nhật bảng giá niêm yết/khuyến mãi, kiểm soát số lượng tồn và cấu hình voucher giảm giá tự động.
            </p>
        </div>
        <div class="d-flex align-items-center gap-2">
            <button class="btn btn-outline-light btn-sm px-3 py-1.5 rounded-pill"><i class="bi bi-file-earmark-excel"></i> Xuất Excel</button>
            <button class="btn btn-success btn-sm px-3.5 py-1.5 rounded-pill fw-bold" style="background: #10b981; border: none;"><i class="bi bi-plus-lg"></i> + Thêm Sản Phẩm Mới</button>
        </div>
    </div>

    <!-- Filter & Search Toolbar Card -->
    <div class="card-apex p-3 mb-3">
        <div class="row g-2 align-items-center">
            <div class="col-md-5">
                <div class="input-group">
                    <span class="input-group-text bg-white border-end-0 text-muted"><i class="bi bi-search"></i></span>
                    <input type="text" class="form-control border-start-0 ps-0 shadow-none" placeholder="Tìm theo tên vợt, mã sản phẩm, thương hiệu..." value="Astrox">
                </div>
            </div>
            <div class="col-md-3">
                <select class="form-select shadow-none">
                    <option selected>-- Tất cả thương hiệu (5 hãng) --</option>
                    <option>Yonex (Japan)</option>
                    <option>Li-Ning (China)</option>
                    <option>Victor (Taiwan)</option>
                    <option>Mizuno (Japan)</option>
                    <option>Apacs (Malaysia)</option>
                </select>
            </div>
            <div class="col-md-2">
                <select class="form-select shadow-none">
                    <option selected>-- Trạng thái tồn --</option>
                    <option>Còn hàng (&gt;0)</option>
                    <option>Cảnh báo thấp (&lt;10)</option>
                    <option>Hết hàng (0)</option>
                </select>
            </div>
            <div class="col-md-2 text-end">
                <button class="btn btn-outline-secondary w-100"><i class="bi bi-funnel"></i> Đặt lại bộ lọc</button>
            </div>
        </div>
    </div>

    <!-- Products Table -->
    <div class="card-apex p-3.5 mb-2">
        <div class="d-flex justify-content-between align-items-center mb-2.5">
            <div class="fw-bold text-dark" style="font-size: 0.95rem;">
                Danh Sách 100 Vợt Cầu Lông Đang Kinh Doanh <span class="badge bg-success-subtle text-success ms-1">Hiển thị 5/100 mẫu</span>
            </div>
            <div class="text-muted small" style="font-size: 0.78rem;">Tổng giá trị tồn kho: <strong class="text-dark font-mono">1.185.000.000 ₫</strong></div>
        </div>
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0 table-apex">
                <thead>
                    <tr>
                        <th style="width: 80px;" class="font-mono text-center">Mã SP</th>
                        <th>Hình Ảnh</th>
                        <th>Tên Vợt &amp; Dòng Thi Đấu</th>
                        <th>Danh Mục Hãng</th>
                        <th class="text-end font-mono">Giá Niêm Yết</th>
                        <th class="text-end font-mono">Giá Khuyến Mãi</th>
                        <th class="text-center font-mono">Số Lượng Tồn</th>
                        <th class="text-center">Trạng Thái</th>
                        <th class="text-center" style="width: 140px;">Thao Tác</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">SP01</td>
                        <td>
                            <div class="rounded-3 bg-light p-1 border d-inline-flex align-items-center justify-content-center" style="width: 44px; height: 44px;">
                                <i class="bi bi-circle-square fs-4 text-emerald" style="color: #059669;"></i>
                            </div>
                        </td>
                        <td>
                            <div class="fw-bold text-dark">Yonex Astrox 100ZZ Kurenai</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Cây vợt tấn công đỉnh cao số 1 thế giới của Viktor Axelsen</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Vợt Yonex</span></td>
                        <td class="text-end font-mono text-muted text-decoration-line-through">4.490.000 ₫</td>
                        <td class="text-end font-mono fw-bold text-danger">4.290.000 ₫</td>
                        <td class="text-center font-mono fw-bold text-success">15 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Đang kinh doanh</span></td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1" title="Sửa"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1" title="Kho"><i class="bi bi-boxes"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2" title="Xóa"><i class="bi bi-trash"></i></button>
                        </td>
                    </tr>
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">SP02</td>
                        <td>
                            <div class="rounded-3 bg-light p-1 border d-inline-flex align-items-center justify-content-center" style="width: 44px; height: 44px;">
                                <i class="bi bi-circle-square fs-4 text-primary" style="color: #2563eb;"></i>
                            </div>
                        </td>
                        <td>
                            <div class="fw-bold text-dark">Lining Axforce 100 Qilin (Kỳ Lân)</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Sợi Carbon M50 siêu đàn hồi, tối ưu uy lực đập cầu sấm sét</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Vợt Li-Ning</span></td>
                        <td class="text-end font-mono text-muted text-decoration-line-through">4.850.000 ₫</td>
                        <td class="text-end font-mono fw-bold text-danger">4.600.000 ₫</td>
                        <td class="text-center font-mono fw-bold text-success">8 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Đang kinh doanh</span></td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1"><i class="bi bi-boxes"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2"><i class="bi bi-trash"></i></button>
                        </td>
                    </tr>
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">SP03</td>
                        <td>
                            <div class="rounded-3 bg-light p-1 border d-inline-flex align-items-center justify-content-center" style="width: 44px; height: 44px;">
                                <i class="bi bi-circle-square fs-4 text-warning" style="color: #d97706;"></i>
                            </div>
                        </td>
                        <td>
                            <div class="fw-bold text-dark">Victor Thruster F Claw Tai Tzu Ying</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Phiên bản đặc biệt móng vuốt chim ưng kiểm soát và gài cầu tinh tế</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Vợt Victor</span></td>
                        <td class="text-end font-mono text-muted text-decoration-line-through">3.950.000 ₫</td>
                        <td class="text-end font-mono fw-bold text-danger">3.750.000 ₫</td>
                        <td class="text-center font-mono fw-bold text-success">12 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Đang kinh doanh</span></td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1"><i class="bi bi-boxes"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2"><i class="bi bi-trash"></i></button>
                        </td>
                    </tr>
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">SP04</td>
                        <td>
                            <div class="rounded-3 bg-light p-1 border d-inline-flex align-items-center justify-content-center" style="width: 44px; height: 44px;">
                                <i class="bi bi-circle-square fs-4 text-info" style="color: #0891b2;"></i>
                            </div>
                        </td>
                        <td>
                            <div class="fw-bold text-dark">Mizuno JPX 8.5 Đẳng Cấp Nhật Bản</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Khung vợt xoắn kép Aero Hexagram tăng độ linh hoạt khi thủ cầu</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Vợt Mizuno</span></td>
                        <td class="text-end font-mono text-muted text-decoration-line-through">2.800.000 ₫</td>
                        <td class="text-end font-mono fw-bold text-danger">2.650.000 ₫</td>
                        <td class="text-center font-mono fw-bold text-warning">5 cây</td>
                        <td class="text-center"><span class="badge bg-warning-subtle text-warning border border-warning">Cảnh báo thấp</span></td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1"><i class="bi bi-boxes"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2"><i class="bi bi-trash"></i></button>
                        </td>
                    </tr>
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">SP05</td>
                        <td>
                            <div class="rounded-3 bg-light p-1 border d-inline-flex align-items-center justify-content-center" style="width: 44px; height: 44px;">
                                <i class="bi bi-circle-square fs-4 text-secondary"></i>
                            </div>
                        </td>
                        <td>
                            <div class="fw-bold text-dark">Apacs Z Ziggler Quốc Dân Giá Rẻ</div>
                            <div class="text-muted small" style="font-size: 0.72rem;">Cây vợt bền bỉ chịu căng 38 lbs cho học sinh, sinh viên và phong trào</div>
                        </td>
                        <td><span class="badge bg-light text-dark border">Vợt Apacs</span></td>
                        <td class="text-end font-mono text-muted text-decoration-line-through">1.650.000 ₫</td>
                        <td class="text-end font-mono fw-bold text-danger">1.500.000 ₫</td>
                        <td class="text-center font-mono fw-bold text-success">20 cây</td>
                        <td class="text-center"><span class="badge bg-success-subtle text-success border border-success">Đang kinh doanh</span></td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1"><i class="bi bi-boxes"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2"><i class="bi bi-trash"></i></button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
    """

def content_hinh_45():
    """Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR (Hình 45)"""
    return """
    <!-- Hero Banner -->
    <div class="admin-hero-banner d-flex justify-content-between align-items-center flex-wrap gap-3">
        <div>
            <div class="d-flex align-items-center gap-2 mb-1.5 flex-wrap">
                <span class="vip-hologram-tag"><i class="bi bi-qr-code-scan"></i> ORDER LOGISTICS APEX 2026</span>
                <span class="badge-pulse-success"><i class="bi bi-shield-check"></i> Hỗ Trợ 1-Click Chốt Đơn Tức Thì</span>
            </div>
            <h2 class="admin-hero-title mb-1 text-white fw-bold" style="font-size: 1.65rem;">
                Quản Lý Đơn Hàng &amp; Đối Soát Thanh Toán VietQR <span class="vip-shimmer-text-gold">(Orders &amp; Fintech)</span>
            </h2>
            <p class="text-white-50 mb-0 small" style="font-size: 0.85rem;">
                Điều phối đơn hàng State Machine, phê duyệt giao dịch chuyển khoản ngân hàng VietQR NAPAS 24/7 và tự động phát hành hóa đơn VAT .DOCX.
            </p>
        </div>
        <div class="d-flex align-items-center gap-2">
            <button class="btn btn-outline-light btn-sm px-3 py-1.5 rounded-pill"><i class="bi bi-file-earmark-excel"></i> Xuất File Excel</button>
            <a href="admin/dashboard" class="btn btn-success btn-sm px-3.5 py-1.5 rounded-pill fw-bold" style="background: #10b981; border: none;"><i class="bi bi-speedometer2"></i> Dashboard</a>
        </div>
    </div>

    <!-- 4 KPI Stat Cards for Orders -->
    <div class="row g-3 mb-4">
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #1e293b 0%, #334155 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">TỔNG ĐƠN HÀNG</span>
                    <i class="bi bi-bag-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">142</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Toàn bộ lịch sử đặt hàng</div>
            </div>
        </div>
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">CHỜ XÁC NHẬN</span>
                    <i class="bi bi-hourglass-split fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">12</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Cần kiểm tra và đóng gói</div>
            </div>
        </div>
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #0891b2 0%, #06b6d4 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">ĐỐI SOÁT VIETQR</span>
                    <i class="bi bi-qr-code fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">2</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Chuyển khoản đang chờ khớp</div>
            </div>
        </div>
        <div class="col-xl-3 col-sm-6">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #059669 0%, #10b981 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">ĐÃ HOÀN THÀNH</span>
                    <i class="bi bi-check-circle-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">122</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Giao hàng thành công 100%</div>
            </div>
        </div>
    </div>

    <!-- Filter and Tabs Toolbar -->
    <div class="card-apex p-3 mb-3">
        <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
            <div class="btn-group btn-group-sm" role="group">
                <button type="button" class="btn btn-success active fw-bold px-3 py-1.5"><i class="bi bi-collection me-1"></i> Tất cả đơn (142)</button>
                <button type="button" class="btn btn-outline-secondary px-3 py-1.5">Chờ xác nhận (12)</button>
                <button type="button" class="btn btn-outline-warning text-dark px-3 py-1.5 fw-bold"><i class="bi bi-qr-code me-1"></i> Đối soát VietQR (2)</button>
                <button type="button" class="btn btn-outline-secondary px-3 py-1.5">Đang giao (6)</button>
                <button type="button" class="btn btn-outline-secondary px-3 py-1.5">Đã hoàn thành (122)</button>
            </div>
            <div class="d-flex align-items-center gap-2">
                <div class="input-group input-group-sm" style="width: 280px;">
                    <span class="input-group-text bg-white border-end-0 text-muted"><i class="bi bi-search"></i></span>
                    <input type="text" class="form-control border-start-0 ps-0 shadow-none" placeholder="Tìm theo mã đơn, SĐT...">
                </div>
                <select class="form-select form-select-sm shadow-none" style="width: 170px;">
                    <option selected>Mới nhất trước</option>
                    <option>Giá trị cao nhất</option>
                </select>
            </div>
        </div>
    </div>

    <!-- Realistic Orders Table -->
    <div class="card-apex p-3.5 mb-2">
        <div class="d-flex justify-content-between align-items-center mb-2.5">
            <div class="fw-bold text-dark" style="font-size: 0.95rem;">
                Danh Sách Đơn Đặt Hàng &amp; Bản Ghi Giao Dịch VietQR
            </div>
            <span class="badge bg-light text-muted border font-mono">Hiển thị 3 đơn hàng thực chiến tiêu biểu</span>
        </div>
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0 table-apex">
                <thead>
                    <tr>
                        <th class="font-mono text-center" style="width: 105px;">Mã Đơn</th>
                        <th style="min-width: 220px;">Khách Hàng &amp; Liên Hệ</th>
                        <th class="font-mono text-center" style="width: 150px;">Thời Gian Đặt</th>
                        <th class="font-mono text-end" style="width: 145px;">Tổng Tiền</th>
                        <th class="text-center" style="min-width: 190px;">Thanh Toán &amp; Đối Soát</th>
                        <th class="text-center" style="width: 145px;">Trạng Thái</th>
                        <th class="text-end" style="min-width: 260px;">Thao Tác &amp; State Machine</th>
                    </tr>
                </thead>
                <tbody>
                    <!-- Row 1: VietQR Payment Pending Confirmation -->
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">
                            <span class="badge bg-light text-primary border font-mono px-2 py-1">#DH-10028</span>
                        </td>
                        <td>
                            <div class="d-flex align-items-center gap-2">
                                <div class="avatar-circle rounded-circle bg-emerald text-white fw-bold d-flex align-items-center justify-content-center" style="width: 38px; height: 38px; background: #059669; font-size: 0.85rem;">Đ</div>
                                <div>
                                    <div class="fw-bold text-dark">Nguyễn Tiến Đạt <span class="badge bg-warning text-dark small" style="font-size: 0.62rem;">VIP DIAMOND</span></div>
                                    <div class="text-muted small font-mono" style="font-size: 0.72rem;"><i class="bi bi-telephone me-1"></i>0914.340.309 | datnguyen632009@gmail.com</div>
                                </div>
                            </div>
                        </td>
                        <td class="text-center font-mono text-muted small">
                            <div>16/11/2026</div>
                            <div class="fw-bold text-dark">14:30:15</div>
                        </td>
                        <td class="text-end font-mono fw-black text-danger fs-6">4.490.000 ₫</td>
                        <td class="text-center">
                            <span class="badge bg-success-subtle text-success border border-success px-2 py-1.5 fw-bold" style="font-size: 0.75rem;">
                                <i class="bi bi-qr-code me-1"></i> VietQR Đã Chuyển (Khớp 100%)
                            </span>
                            <div class="text-muted small font-mono mt-0.5" style="font-size: 0.68rem;">Mã GD: MB-882914-OK</div>
                        </td>
                        <td class="text-center">
                            <span class="badge bg-warning text-dark px-2.5 py-1 fw-bold" style="font-size: 0.75rem;">
                                <i class="bi bi-hourglass-split me-1"></i> Chờ xác nhận
                            </span>
                        </td>
                        <td class="text-end">
                            <button class="btn btn-sm btn-success fw-bold px-2.5 py-1 me-1" style="font-size: 0.78rem;">
                                <i class="bi bi-check-lg"></i> Xác Nhận Đơn
                            </button>
                            <button class="btn btn-sm btn-outline-primary px-2 py-1 me-1" style="font-size: 0.78rem;">
                                <i class="bi bi-eye"></i> Chi tiết
                            </button>
                            <button class="btn btn-sm btn-outline-secondary px-2 py-1" style="font-size: 0.78rem;" title="Xuất hóa đơn điện tử">
                                <i class="bi bi-file-earmark-word"></i> Hóa đơn VAT
                            </button>
                        </td>
                    </tr>

                    <!-- Row 2: COD Payment Shipping -->
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">
                            <span class="badge bg-light text-primary border font-mono px-2 py-1">#DH-10027</span>
                        </td>
                        <td>
                            <div class="d-flex align-items-center gap-2">
                                <div class="avatar-circle rounded-circle bg-primary text-white fw-bold d-flex align-items-center justify-content-center" style="width: 38px; height: 38px; background: #2563eb; font-size: 0.85rem;">N</div>
                                <div>
                                    <div class="fw-bold text-dark">Trần Hoàng Nam</div>
                                    <div class="text-muted small font-mono" style="font-size: 0.72rem;"><i class="bi bi-telephone me-1"></i>0905.123.456 | hoangnam@gmail.com</div>
                                </div>
                            </div>
                        </td>
                        <td class="text-center font-mono text-muted small">
                            <div>16/11/2026</div>
                            <div class="fw-bold text-dark">11:15:42</div>
                        </td>
                        <td class="text-end font-mono fw-black text-dark fs-6">1.650.000 ₫</td>
                        <td class="text-center">
                            <span class="badge bg-primary-subtle text-primary border border-primary px-2 py-1.5 fw-bold" style="font-size: 0.75rem;">
                                <i class="bi bi-cash me-1"></i> COD Tiền Mặt (Thu Hộ)
                            </span>
                            <div class="text-muted small font-mono mt-0.5" style="font-size: 0.68rem;">Giao Siêu Tốc 2H</div>
                        </td>
                        <td class="text-center">
                            <span class="badge bg-info text-white px-2.5 py-1 fw-bold" style="font-size: 0.75rem;">
                                <i class="bi bi-truck me-1"></i> Đang giao hàng
                            </span>
                        </td>
                        <td class="text-end">
                            <button class="btn btn-sm btn-success fw-bold px-2.5 py-1 me-1" style="font-size: 0.78rem;">
                                <i class="bi bi-check2-circle"></i> Đã Giao
                            </button>
                            <button class="btn btn-sm btn-outline-primary px-2 py-1 me-1" style="font-size: 0.78rem;">
                                <i class="bi bi-eye"></i> Chi tiết
                            </button>
                            <button class="btn btn-sm btn-outline-secondary px-2 py-1" style="font-size: 0.78rem;" title="In phiếu đóng gói">
                                <i class="bi bi-printer"></i> In đơn
                            </button>
                        </td>
                    </tr>

                    <!-- Row 3: Completed Order with VAT Invoice -->
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">
                            <span class="badge bg-light text-primary border font-mono px-2 py-1">#DH-10026</span>
                        </td>
                        <td>
                            <div class="d-flex align-items-center gap-2">
                                <div class="avatar-circle rounded-circle bg-secondary text-white fw-bold d-flex align-items-center justify-content-center" style="width: 38px; height: 38px; background: #64748b; font-size: 0.85rem;">T</div>
                                <div>
                                    <div class="fw-bold text-dark">Lê Văn Thịnh</div>
                                    <div class="text-muted small font-mono" style="font-size: 0.72rem;"><i class="bi bi-telephone me-1"></i>0932.888.999 | thinhle@gmail.com</div>
                                </div>
                            </div>
                        </td>
                        <td class="text-center font-mono text-muted small">
                            <div>15/11/2026</div>
                            <div class="fw-bold text-dark">09:45:10</div>
                        </td>
                        <td class="text-end font-mono fw-black text-dark fs-6">3.200.000 ₫</td>
                        <td class="text-center">
                            <span class="badge bg-success-subtle text-success border border-success px-2 py-1.5 fw-bold" style="font-size: 0.75rem;">
                                <i class="bi bi-shield-check me-1"></i> VietQR Đã Đối Soát (PAID)
                            </span>
                            <div class="text-muted small font-mono mt-0.5" style="font-size: 0.68rem;">Đã khớp sổ phụ ngân hàng</div>
                        </td>
                        <td class="text-center">
                            <span class="badge bg-success text-white px-2.5 py-1 fw-bold" style="font-size: 0.75rem;">
                                <i class="bi bi-check-circle-fill me-1"></i> Hoàn thành
                            </span>
                        </td>
                        <td class="text-end">
                            <span class="badge bg-secondary-subtle text-secondary me-2 py-1 px-2" style="font-size: 0.75rem;">Đã chốt sổ sách</span>
                            <button class="btn btn-sm btn-outline-primary px-2 py-1 me-1" style="font-size: 0.78rem;">
                                <i class="bi bi-eye"></i> Chi tiết
                            </button>
                            <button class="btn btn-sm btn-outline-success px-2 py-1 fw-bold" style="font-size: 0.78rem;" title="Tải hóa đơn Word chuẩn OpenXML">
                                <i class="bi bi-file-earmark-word-fill"></i> Hóa đơn .DOCX
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
    """

def content_hinh_46():
    """Quản trị người dùng, Phân quyền & Nhật ký Audit Logs (Hình 46)"""
    return """
    <!-- Hero Banner -->
    <div class="admin-hero-banner d-flex justify-content-between align-items-center flex-wrap gap-3">
        <div>
            <div class="d-flex align-items-center gap-2 mb-1.5 flex-wrap">
                <span class="vip-hologram-tag"><i class="bi bi-shield-shaded"></i> SECURITY &amp; AUDIT APEX 2026</span>
                <span class="badge-pulse-success"><i class="bi bi-key-fill"></i> Bảo Mật Dữ Liệu Khách Hàng Chuẩn PBKDF2</span>
            </div>
            <h2 class="admin-hero-title mb-1 text-white fw-bold" style="font-size: 1.65rem;">
                Quản Lý Hệ Thống Người Dùng &amp; Phân Quyền <span class="vip-shimmer-text-gold">(User Access Control)</span>
            </h2>
            <p class="text-white-50 mb-0 small" style="font-size: 0.85rem;">
                Kiểm soát tài khoản thành viên, phân quyền đa vai trò (Admin, Customer, Kỹ thuật viên), định danh CCCD/MST và ghi nhận Audit Log.
            </p>
        </div>
        <div class="d-flex align-items-center gap-2">
            <button class="btn btn-outline-light btn-sm px-3 py-1.5 rounded-pill"><i class="bi bi-journal-text"></i> Xem Audit Logs</button>
            <button class="btn btn-success btn-sm px-3.5 py-1.5 rounded-pill fw-bold" style="background: #10b981; border: none;"><i class="bi bi-person-plus-fill"></i> + Thêm Người Dùng Mới</button>
        </div>
    </div>

    <!-- 3 Mini KPI Cards for Users -->
    <div class="row g-3 mb-4">
        <div class="col-md-4">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #1e293b 0%, #334155 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">TỔNG THÀNH VIÊN</span>
                    <i class="bi bi-people-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">2</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Tài khoản đăng ký thực tế trên hệ thống</div>
            </div>
        </div>
        <div class="col-md-4">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">QUẢN TRỊ VIÊN (ADMIN)</span>
                    <i class="bi bi-shield-lock-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">1</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Toàn quyền quản trị hệ sinh thái</div>
            </div>
        </div>
        <div class="col-md-4">
            <div class="p-3.5 rounded-4 text-white shadow-sm" style="background: linear-gradient(135deg, #059669 0%, #10b981 100%);">
                <div class="d-flex justify-content-between align-items-start mb-1">
                    <span class="text-uppercase fw-bold text-white-50" style="font-size: 0.72rem;">KHÁCH HÀNG (CUSTOMER)</span>
                    <i class="bi bi-person-check-fill fs-4 text-white-50"></i>
                </div>
                <div class="font-mono fw-black text-white" style="font-size: 1.85rem;">1</div>
                <div class="small text-white-50" style="font-size: 0.75rem;">Độ tuổi &gt;= 18 &amp; đã xác thực CCCD/MST</div>
            </div>
        </div>
    </div>

    <!-- Filter Bar -->
    <div class="card-apex p-3 mb-3">
        <div class="row g-2 align-items-center">
            <div class="col-md-6">
                <div class="input-group">
                    <span class="input-group-text bg-white border-end-0 text-muted"><i class="bi bi-search"></i></span>
                    <input type="text" class="form-control border-start-0 ps-0 shadow-none" placeholder="Tìm kiếm nhanh theo Tên hoặc Email người dùng...">
                </div>
            </div>
            <div class="col-md-3">
                <select class="form-select shadow-none">
                    <option selected>-- Tất cả vai trò --</option>
                    <option>Admin (Quản trị viên)</option>
                    <option>Customer (Khách hàng)</option>
                    <option>Technician (Kỹ thuật viên)</option>
                </select>
            </div>
            <div class="col-md-3 text-end">
                <button class="btn btn-outline-secondary w-100"><i class="bi bi-arrow-counterclockwise"></i> Xóa Lọc</button>
            </div>
        </div>
    </div>

    <!-- Users Table -->
    <div class="card-apex p-3.5 mb-2">
        <div class="d-flex justify-content-between align-items-center mb-2.5">
            <div class="fw-bold text-dark" style="font-size: 0.95rem;">
                Danh Sách Tài Khoản Trong Cơ Sở Dữ Liệu
            </div>
            <span class="badge bg-light text-muted border font-mono">2 tài khoản hoạt động</span>
        </div>
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0 table-apex">
                <thead>
                    <tr>
                        <th class="font-mono text-center" style="width: 70px;">ID</th>
                        <th style="min-width: 200px;">NGƯỜI DÙNG</th>
                        <th style="min-width: 170px;">LIÊN HỆ &amp; CCCD</th>
                        <th style="min-width: 250px;">ĐỊA CHỈ</th>
                        <th class="text-center" style="width: 180px;">MẬT KHẨU</th>
                        <th class="text-center" style="width: 130px;">VAI TRÒ</th>
                        <th class="text-center" style="width: 140px;">THAO TÁC</th>
                    </tr>
                </thead>
                <tbody>
                    <!-- Admin User -->
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">#1</td>
                        <td>
                            <div class="d-flex align-items-center gap-2">
                                <div class="avatar-circle rounded-circle bg-emerald text-white fw-bold d-flex align-items-center justify-content-center" style="width: 38px; height: 38px; background: #059669; font-size: 0.85rem;">QM</div>
                                <div>
                                    <div class="fw-bold text-dark">Quản Trị Viên (Admin Master)</div>
                                    <div class="text-muted small font-mono" style="font-size: 0.72rem;">admin@badminton.com</div>
                                </div>
                            </div>
                        </td>
                        <td>
                            <div class="font-mono small text-dark"><i class="bi bi-telephone me-1 text-muted"></i>0914340309</div>
                            <div class="font-mono text-muted small" style="font-size: 0.7rem;">CCCD: 048095000001</div>
                            <div class="font-mono text-success small" style="font-size: 0.7rem;">MST: 0318999888</div>
                        </td>
                        <td class="small">
                            <i class="bi bi-geo-alt-fill text-danger me-1"></i>498/6 Nguyễn Tri Phương, Phường Hòa Cường Bắc, Quận Hải Châu, Thành Phố Đà Nẵng
                        </td>
                        <td class="text-center">
                            <span class="badge bg-success-subtle text-success border border-success font-mono px-2 py-1" style="font-size: 0.72rem;">
                                PBKDF2 - Đã Băm Bảo Mật
                            </span>
                        </td>
                        <td class="text-center">
                            <span class="badge bg-danger px-2.5 py-1 fw-bold" style="font-size: 0.75rem;">ADMIN</span>
                        </td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1" title="Sửa"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1" title="Phân quyền"><i class="bi bi-shield-lock"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2" title="Khóa" disabled><i class="bi bi-slash-circle"></i></button>
                        </td>
                    </tr>

                    <!-- Customer User -->
                    <tr>
                        <td class="font-mono fw-bold text-primary text-center">#2</td>
                        <td>
                            <div class="d-flex align-items-center gap-2">
                                <div class="avatar-circle rounded-circle bg-primary text-white fw-bold d-flex align-items-center justify-content-center" style="width: 38px; height: 38px; background: #2563eb; font-size: 0.85rem;">Đ</div>
                                <div>
                                    <div class="fw-bold text-dark">Nguyễn Tiến Đạt</div>
                                    <div class="text-muted small font-mono" style="font-size: 0.72rem;">datnguyen632009@gmail.com</div>
                                </div>
                            </div>
                        </td>
                        <td>
                            <div class="font-mono small text-dark"><i class="bi bi-telephone me-1 text-muted"></i>0914340309</div>
                            <div class="font-mono text-muted small" style="font-size: 0.7rem;">CCCD: 048209002281</div>
                            <div class="font-mono text-success small" style="font-size: 0.7rem;">MST: 048209002281</div>
                        </td>
                        <td class="small">
                            <i class="bi bi-geo-alt-fill text-danger me-1"></i>498/6 Nguyễn Tri Phương, Phường Hòa Cường Bắc, Quận Hải Châu, Thành Phố Đà Nẵng
                        </td>
                        <td class="text-center">
                            <span class="badge bg-success-subtle text-success border border-success font-mono px-2 py-1" style="font-size: 0.72rem;">
                                PBKDF2 - Đã Băm Bảo Mật
                            </span>
                        </td>
                        <td class="text-center">
                            <span class="badge bg-primary px-2.5 py-1 fw-bold" style="font-size: 0.75rem;">CUSTOMER</span>
                        </td>
                        <td class="text-center">
                            <button class="btn btn-sm btn-outline-primary py-0.5 px-2 me-1" title="Sửa"><i class="bi bi-pencil-square"></i></button>
                            <button class="btn btn-sm btn-outline-secondary py-0.5 px-2 me-1" title="Hồ sơ"><i class="bi bi-person-lines-fill"></i></button>
                            <button class="btn btn-sm btn-outline-danger py-0.5 px-2" title="Khóa"><i class="bi bi-slash-circle"></i></button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
    """

# ---------------------------------------------------------------------------
# MAIN EXECUTION: CAPTURE ALL 4 SCREENS WITH PLAYWRIGHT
# ---------------------------------------------------------------------------

SCREENS = [
    {
        "id": 43,
        "fig_file": "hinh_43_ui_admin_cockpit.png",
        "active_menu": "dashboard",
        "content_func": content_hinh_43,
        "title": "Giao diện Admin Dashboard"
    },
    {
        "id": 44,
        "fig_file": "hinh_44_ui_admin_catalog.png",
        "active_menu": "products",
        "content_func": content_hinh_44,
        "title": "Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá"
    },
    {
        "id": 45,
        "fig_file": "hinh_45_ui_admin_orders.png",
        "active_menu": "orders",
        "content_func": content_hinh_45,
        "title": "Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR"
    },
    {
        "id": 46,
        "fig_file": "hinh_46_ui_admin_users.png",
        "active_menu": "users",
        "content_func": content_hinh_46,
        "title": "Quản trị người dùng, Phân quyền & Nhật ký Audit Logs"
    },
]

def render_and_capture():
    temp_html = os.path.join(REPO_ROOT, "scratch", "_admin_perfect.html")
    print("Launching Chromium for 4 Perfect Admin Figures...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        # Viewport 1280 * 1.5 = 1920 width
        context = browser.new_context(
            viewport={"width": 1280, "height": 920},
            device_scale_factor=1.5
        )
        page = context.new_page()

        for s in SCREENS:
            print(f"\\n--- Capturing Hình {s['id']}: {s['title']} ---")
            full_html = wrap_admin_page(s["active_menu"], s["content_func"]())
            
            with open(temp_html, "w", encoding="utf-8") as f:
                f.write(full_html)
                
            page.goto(f"file:///{temp_html.replace(os.sep, '/')}", wait_until="domcontentloaded")
            page.wait_for_timeout(800)
            
            raw_png = os.path.join(REPO_ROOT, "scratch", f"_raw_perfect_{s['id']}.png")
            page.screenshot(path=raw_png, full_page=True)
            
            im = Image.open(raw_png)
            w, h = im.size
            print(f"Captured fullpage size: {w}x{h} (H/W ratio: {h/w:.2f})")
            
            # Ensure width is exactly 1920
            target_w = 1920
            target_h = int(round(target_w * (h / w)))
            final_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
            
            fig_path = os.path.join(FIG_DIR, s["fig_file"])
            ui_path = os.path.join(UI_DIR, s["fig_file"])
            final_im.save(fig_path, format="PNG")
            final_im.save(ui_path, format="PNG")
            print(f"-> Saved Figure: {fig_path} ({final_im.size[0]}x{final_im.size[1]})")
            print(f"-> Saved UI Screenshot: {ui_path}")
            
            if os.path.exists(raw_png):
                try: os.remove(raw_png)
                except: pass

        browser.close()

    if os.path.exists(temp_html):
        try: os.remove(temp_html)
        except: pass

    print("\\n=== ALL 4 PERFECT ADMIN SCREENS PRODUCED SUCCESSFULLY! ===")

if __name__ == "__main__":
    render_and_capture()
