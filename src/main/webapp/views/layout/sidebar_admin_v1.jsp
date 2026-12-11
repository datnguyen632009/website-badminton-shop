<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
            <c:if test="${empty pendingPaymentCount}">
                <c:set var="pendingPaymentCount" value="0" scope="request" />
            </c:if>

            <style>
                :root {
                    --apex-sidebar-bg: #ffffff;
                    --apex-sidebar-surface: #f4fbf7;
                    --apex-sidebar-brand: #059669;
                    --apex-sidebar-brand-light: #10b981;
                    --apex-sidebar-text: #334155;
                    --apex-sidebar-text-hover: #064e3b;
                    --apex-sidebar-subtext: #64748b;
                }

                body,
                .admin-sidebar,
                button,
                input,
                select,
                textarea,
                .table,
                p,
                span,
                a {
                    font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, sans-serif;
                }

                h1,
                h2,
                h3,
                h4,
                h5,
                h6,
                .sidebar-brand-text,
                .section-title,
                th {
                    font-family: 'Montserrat', 'Inter', sans-serif;
                }

                .admin-shell {
                    background: #f4fbf7 !important;
                    display: flex !important;
                    flex-direction: row !important;
                    align-items: stretch !important;
                    min-height: 100vh !important;
                    width: 100% !important;
                }

                .admin-sidebar {
                    width: 260px;
                    min-width: 260px;
                    max-width: 260px;
                    flex: 0 0 260px !important;
                    position: sticky !important;
                    top: 0 !important;
                    bottom: 0 !important;
                    left: 0 !important;
                    height: 100vh !important;
                    max-height: 100vh !important;
                    background: linear-gradient(180deg, rgba(255, 255, 255, 0.96) 0%, rgba(244, 252, 248, 0.98) 60%, rgba(236, 253, 245, 0.99) 100%) !important;
                    backdrop-filter: blur(20px) saturate(160%) !important;
                    -webkit-backdrop-filter: blur(20px) saturate(160%) !important;
                    overflow-y: auto !important;
                    overflow-x: hidden !important;
                    overscroll-behavior: contain !important;
                    overscroll-behavior-y: contain !important;
                    display: flex !important;
                    flex-direction: column !important;
                    border-right: 1px solid rgba(16, 185, 129, 0.18) !important;
                    box-shadow: 4px 0 26px -6px rgba(5, 150, 105, 0.12) !important;
                    z-index: 1030 !important;
                    padding: 0;
                    margin: 0;
                }

                .admin-sidebar .sidebar-menu-nav {
                    overflow: visible !important;
                    height: auto !important;
                    max-height: none !important;
                    flex: 1 0 auto !important;
                }

                .admin-sidebar .sidebar-bottom {
                    margin-top: auto !important;
                    padding: 1rem 1rem 1.15rem !important;
                    flex-shrink: 0 !important;
                }

                .admin-sidebar .sidebar-logout {
                    margin-bottom: 0 !important;
                }

                .admin-main-wrap {
                    flex: 1 1 calc(100% - 260px) !important;
                    min-width: 0 !important;
                    width: calc(100% - 260px) !important;
                    max-width: calc(100% - 260px) !important;
                    margin-left: 0 !important;
                    background: linear-gradient(180deg, #f6fcf9 0%, #ffffff 52%, #f2fbf6 100%) !important;
                    display: flex !important;
                    flex-direction: column !important;
                    height: 100vh !important;
                    max-height: 100vh !important;
                    overflow-y: auto !important;
                    overflow-x: hidden !important;
                    overscroll-behavior: contain !important;
                    overscroll-behavior-y: contain !important;
                }

                .admin-sidebar::-webkit-scrollbar {
                    width: 5px;
                }

                .admin-sidebar::-webkit-scrollbar-thumb {
                    background: rgba(16, 185, 129, 0.25);
                    border-radius: 4px;
                }

                .admin-sidebar::-webkit-scrollbar-thumb:hover {
                    background: rgba(5, 150, 105, 0.55);
                }

                @media (max-width: 991.98px) {
                    .admin-sidebar {
                        position: fixed !important;
                        left: -280px !important;
                        top: 0 !important;
                        bottom: 0 !important;
                        z-index: 1060 !important;
                        transition: left 0.35s cubic-bezier(0.16, 1, 0.3, 1) !important;
                        box-shadow: 10px 0 40px rgba(6, 78, 59, 0.22) !important;
                    }

                    .admin-sidebar.show {
                        left: 0 !important;
                    }

                    .admin-sidebar-backdrop {
                        position: fixed;
                        top: 0;
                        left: 0;
                        right: 0;
                        bottom: 0;
                        background: rgba(6, 78, 59, 0.38);
                        backdrop-filter: blur(6px);
                        -webkit-backdrop-filter: blur(6px);
                        z-index: 1055;
                        display: none;
                    }

                    .admin-sidebar-backdrop.show {
                        display: block;
                    }
                }

                /* Brand Header V35 White & Emerald Glass (High-Specificity Shield) */
                #adminSidebar.sidebar-v1-emerald .sidebar-brand {
                    padding: 1.35rem 1.25rem 1.1rem !important;
                    border-bottom: 1px solid rgba(16, 185, 129, 0.16) !important;
                    border-right: none !important;
                    background: radial-gradient(circle at top left, rgba(16, 185, 129, 0.14), rgba(255, 255, 255, 0.92) 75%) !important;
                    position: relative;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-brand > a {
                    background: transparent !important;
                    padding: 0 !important;
                    margin: 0 !important;
                    border: none !important;
                    color: #064e3b !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-brand-logo {
                    width: 44px;
                    height: 44px;
                    background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
                    border-radius: 14px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    color: #ffffff !important;
                    font-size: 1.35rem;
                    box-shadow: 0 8px 20px -4px rgba(16, 185, 129, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.35);
                    border: 1px solid rgba(255, 255, 255, 0.35) !important;
                    flex-shrink: 0;
                    transition: transform 0.3s ease;
                    position: relative;
                    overflow: hidden;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-brand-logo::after {
                    content: '';
                    position: absolute;
                    top: -50%;
                    left: -60%;
                    width: 30%;
                    height: 200%;
                    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.45), transparent);
                    transform: rotate(25deg);
                    animation: btnLightSweep 3.2s infinite;
                    pointer-events: none;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-brand:hover .sidebar-brand-logo {
                    transform: rotate(6deg) scale(1.05);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-brand-text {
                    font-family: 'Montserrat', sans-serif;
                    font-weight: 800;
                    font-size: 1.02rem;
                    color: #064e3b !important;
                    background: transparent !important;
                    border: none !important;
                    -webkit-text-fill-color: #064e3b !important;
                    letter-spacing: -0.3px;
                    line-height: 1.2;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-brand-badge {
                    font-size: 0.62rem;
                    color: #047857 !important;
                    text-transform: uppercase;
                    letter-spacing: 1.2px;
                    font-weight: 800;
                    background: rgba(16, 185, 129, 0.14) !important;
                    padding: 2px 8px;
                    border-radius: 9999px;
                    border: 1px solid rgba(16, 185, 129, 0.28) !important;
                    display: inline-block;
                    margin-top: 3px;
                }

                /* Live Status Badge in Sidebar */
                #adminSidebar.sidebar-v1-emerald .sidebar-live-pill {
                    display: flex;
                    align-items: center;
                    gap: 6px;
                    font-size: 0.7rem;
                    color: #065f46 !important;
                    padding: 0.38rem 0.7rem;
                    background: rgba(255, 255, 255, 0.94) !important;
                    border: 1px solid rgba(16, 185, 129, 0.24) !important;
                    border-radius: 10px;
                    margin-top: 0.7rem;
                    font-weight: 700;
                    box-shadow: 0 2px 8px rgba(5, 150, 105, 0.06);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-live-dot {
                    width: 7px;
                    height: 7px;
                    background: #10b981 !important;
                    border: none !important;
                    border-radius: 50%;
                    box-shadow: 0 0 8px rgba(16, 185, 129, 0.8);
                    animation: livePulseGreen 2s infinite;
                }

                /* Quick Filter Input */
                #adminSidebar.sidebar-v1-emerald .sidebar-search-box {
                    padding: 0.75rem 1rem 0.35rem;
                    background: transparent !important;
                    border: none !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-search-input {
                    width: 100%;
                    background: #ffffff !important;
                    border: 1px solid rgba(16, 185, 129, 0.24) !important;
                    border-radius: 12px;
                    padding: 0.46rem 0.75rem 0.46rem 2.1rem;
                    font-size: 0.78rem;
                    color: #0f172a !important;
                    outline: none;
                    transition: all 0.22s ease;
                    box-shadow: 0 2px 6px rgba(5, 150, 105, 0.05);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-search-input::placeholder {
                    color: #64748b !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-search-input:focus {
                    background: #ffffff !important;
                    border-color: #10b981 !important;
                    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.16) !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-search-icon {
                    position: absolute;
                    left: 1.7rem;
                    top: 1.24rem;
                    color: #059669 !important;
                    background: transparent !important;
                    border: none !important;
                    font-size: 0.82rem;
                    pointer-events: none;
                }

                /* Section Category Labels */
                #adminSidebar.sidebar-v1-emerald .sidebar-section-label {
                    font-size: 0.67rem;
                    font-weight: 800;
                    text-transform: uppercase;
                    letter-spacing: 1.4px;
                    color: #047857 !important;
                    background: transparent !important;
                    border: none !important;
                    padding: 0 1.25rem;
                    margin: 1.15rem 0 0.35rem;
                    display: flex;
                    align-items: center;
                    gap: 6px;
                    opacity: 0.92;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-section-label::after {
                    content: '';
                    flex-grow: 1;
                    height: 1px;
                    background: linear-gradient(90deg, rgba(16, 185, 129, 0.28), transparent);
                }

                /* Navigation Links V35 White & Emerald */
                #adminSidebar.sidebar-v1-emerald .sidebar-nav-link {
                    display: flex !important;
                    align-items: center !important;
                    gap: 0.85rem !important;
                    padding: 0.62rem 1.05rem !important;
                    margin: 3px 0.65rem !important;
                    border-radius: 12px !important;
                    color: #1e293b !important;
                    background: transparent !important;
                    border: 1px solid transparent !important;
                    text-decoration: none !important;
                    font-size: 0.86rem !important;
                    font-weight: 600 !important;
                    transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
                    position: relative;
                    box-shadow: none !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-nav-link:hover {
                    background: rgba(16, 185, 129, 0.12) !important;
                    color: #064e3b !important;
                    border-color: rgba(16, 185, 129, 0.22) !important;
                    transform: translateX(4px) !important;
                    box-shadow: 0 4px 12px -4px rgba(5, 150, 105, 0.14) !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-nav-link:hover .nav-icon {
                    color: #059669 !important;
                    transform: scale(1.12);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-nav-link.active {
                    background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
                    color: #ffffff !important;
                    border-color: transparent !important;
                    font-weight: 700 !important;
                    box-shadow: 0 8px 18px -4px rgba(5, 150, 105, 0.42) !important;
                }

                .sidebar-nav-link.active::before {
                    content: '';
                    position: absolute;
                    left: -8px;
                    top: 6px;
                    bottom: 6px;
                    width: 4px;
                    background: #059669;
                    border-radius: 0 4px 4px 0;
                    box-shadow: 0 0 10px rgba(16, 185, 129, 0.75);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-nav-link.active .nav-icon {
                    color: #ffffff !important;
                    transform: scale(1.08);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-nav-link .nav-icon {
                    width: 22px;
                    text-align: center;
                    font-size: 1.05rem;
                    flex-shrink: 0;
                    color: #059669;
                    transition: all 0.2s ease;
                }

                /* Profile Card Bottom - Kéo xuống đến Đăng xuất là dừng chuẩn xác */
                #adminSidebar.sidebar-v1-emerald .sidebar-bottom {
                    padding: 1rem 1rem 1.15rem !important;
                    margin-top: auto !important;
                    border-top: 1px solid rgba(16, 185, 129, 0.18) !important;
                    border-right: none !important;
                    background: rgba(244, 252, 248, 0.98) !important;
                    backdrop-filter: blur(16px) !important;
                    -webkit-backdrop-filter: blur(16px) !important;
                    flex-shrink: 0 !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-user-card {
                    display: flex;
                    align-items: center;
                    gap: 10px;
                    padding: 0.65rem 0.8rem;
                    border-radius: 14px;
                    background: #ffffff !important;
                    border: 1px solid rgba(16, 185, 129, 0.22) !important;
                    margin-bottom: 0.75rem;
                    box-shadow: 0 4px 12px -4px rgba(5, 150, 105, 0.10);
                    transition: all 0.25s ease;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-user-card:hover {
                    background: #ffffff !important;
                    border-color: rgba(16, 185, 129, 0.48) !important;
                    box-shadow: 0 8px 18px -6px rgba(5, 150, 105, 0.18);
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-user-avatar {
                    width: 36px;
                    height: 36px;
                    border-radius: 10px;
                    background: linear-gradient(135deg, #059669, #10b981) !important;
                    border: none !important;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    color: #ffffff !important;
                    font-weight: 800;
                    font-size: 0.88rem;
                    flex-shrink: 0;
                    box-shadow: 0 4px 12px rgba(5, 150, 105, 0.35);
                    position: relative;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-online-dot {
                    position: absolute;
                    bottom: -2px;
                    right: -2px;
                    width: 9px;
                    height: 9px;
                    background: #10b981 !important;
                    border: 2px solid #ffffff !important;
                    border-radius: 50%;
                    box-shadow: 0 0 6px #10b981;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-user-name {
                    font-size: 0.84rem;
                    font-weight: 700;
                    color: #064e3b !important;
                    background: transparent !important;
                    border: none !important;
                    line-height: 1.2;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-user-role {
                    font-size: 0.68rem;
                    color: #059669 !important;
                    background: transparent !important;
                    border: none !important;
                    font-weight: 700;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-logout {
                    display: flex !important;
                    align-items: center !important;
                    justify-content: center !important;
                    gap: 0.65rem !important;
                    padding: 0.72rem 1rem !important;
                    border-radius: 12px !important;
                    color: #dc2626 !important;
                    text-decoration: none !important;
                    font-size: 0.86rem !important;
                    font-weight: 700 !important;
                    background: #fef2f2 !important;
                    border: 1px solid rgba(239, 68, 68, 0.28) !important;
                    box-shadow: 0 4px 12px -4px rgba(239, 68, 68, 0.14) !important;
                    transition: all 0.25s ease !important;
                    margin-bottom: 0 !important;
                }

                #adminSidebar.sidebar-v1-emerald .sidebar-logout:hover {
                    background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
                    color: #ffffff !important;
                    border-color: #ef4444 !important;
                    box-shadow: 0 8px 20px -4px rgba(239, 68, 68, 0.42) !important;
                    transform: translateY(-2px) !important;
                }

                /* Version Switcher Menu Styling (White & Emerald Glass) */
                #adminSidebar.sidebar-v1-emerald .admin-version-item {
                    background: rgba(255, 255, 255, 0.94) !important;
                    border: 1px solid rgba(16, 185, 129, 0.18) !important;
                    color: #0f172a !important;
                    padding: 0.5rem !important;
                    border-radius: 10px !important;
                    transition: all 0.2s ease !important;
                }

                #adminSidebar.sidebar-v1-emerald .admin-version-item:hover {
                    background: #ecfdf5 !important;
                    border-color: rgba(16, 185, 129, 0.45) !important;
                    color: #064e3b !important;
                    transform: none !important;
                }

                #adminSidebar.sidebar-v1-emerald .admin-version-item.active-version {
                    background: rgba(16, 185, 129, 0.14) !important;
                    border-color: rgba(5, 150, 105, 0.45) !important;
                    color: #064e3b !important;
                }

                .ver-badge {
                    width: 24px;
                    height: 24px;
                    border-radius: 6px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    color: #fff;
                    font-size: 0.72rem;
                    font-weight: 800;
                    flex-shrink: 0;
                }

                .ver-v1 {
                    background: linear-gradient(135deg, #059669, #10b981);
                }

                .ver-v2 {
                    background: linear-gradient(135deg, #0ea5e9, #0284c7);
                }

                .ver-title {
                    font-size: 0.82rem;
                    font-weight: 700;
                    color: #0f172a;
                    line-height: 1.2;
                }

                .ver-sub {
                    font-size: 0.67rem;
                    font-weight: 600;
                }
            </style>

            <div class="admin-sidebar sidebar-v1-emerald" id="adminSidebar">
                <!-- Brand -->
                <div class="sidebar-brand">
                    <a href="${pageContext.request.contextPath}/admin/dashboard"
                        class="d-flex align-items-center gap-2.5 text-decoration-none">
                        <div class="sidebar-brand-logo">
                            <i class="bi bi-shield-shaded"></i>
                        </div>
                        <div>
                            <div class="sidebar-brand-text">BADMINTON SHOP</div>
                            <span class="sidebar-brand-badge"><i class="bi bi-patch-check-fill me-1"></i>APEX 4.0
                                PRO</span>
                        </div>
                    </a>
                    <div class="sidebar-live-pill">
                        <span class="sidebar-live-dot live-beacon-pulse"></span>
                        <span>Hệ thống: Trực tuyến 100% DB</span>
                    </div>
                </div>

                <!-- Quick Filter Input -->
                <div class="sidebar-search-box position-relative">
                    <i class="bi bi-search sidebar-search-icon"></i>
                    <input type="text" id="adminMenuFilter" class="sidebar-search-input"
                        placeholder="Tìm nhanh menu (Ctrl+/)..." autocomplete="off" />
                </div>

                <!-- Navigation Groups -->
                <div class="flex-grow-1 py-1" id="sidebarMenuNav">
                    <!-- GROUP 1: OVERVIEW -->
                    <div class="sidebar-section-label">Tổng Quan &amp; Báo Cáo</div>
                    <a href="${pageContext.request.contextPath}/admin/dashboard"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('dashboard') ? 'active' : ''}">
                        <i class="bi bi-speedometer2 nav-icon"></i>
                        <span>Dashboard</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/financial-pnl"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('financial') ? 'active' : ''}">
                        <i class="bi bi-graph-up-arrow nav-icon text-success"></i>
                        <span>Báo cáo Lãi/Lỗ P&amp;L</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/export?type=revenue" class="sidebar-nav-link">
                        <i class="bi bi-file-earmark-spreadsheet nav-icon"></i>
                        <span>Xuất báo cáo</span>
                    </a>

                    <!-- GROUP 2: COMMERCE -->
                    <div class="sidebar-section-label">Kinh Doanh &amp; Đơn Hàng</div>
                    <a href="${pageContext.request.contextPath}/admin/products"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('product') ? 'active' : ''}">
                        <i class="bi bi-box-seam nav-icon"></i>
                        <span>Sản phẩm</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/categories"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('categor') ? 'active' : ''}">
                        <i class="bi bi-grid-3x3-gap-fill nav-icon"></i>
                        <span>Danh mục</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/orders"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('order') ? 'active' : ''}">
                        <i class="bi bi-bag-check-fill nav-icon"></i>
                        <span>Đơn hàng</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/payments"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('payment') ? 'active' : ''}">
                        <i class="bi bi-credit-card-2-front-fill nav-icon"></i>
                        <span>Thanh toán</span>
                        <c:if test="${pendingPaymentCount > 0}">
                            <span class="badge bg-warning text-dark rounded-pill ms-auto fw-bold"
                                style="font-size: 0.65rem;"
                                title="${pendingPaymentCount} thanh toán chờ duyệt">${pendingPaymentCount}</span>
                        </c:if>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/invoices"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('invoice') ? 'active' : ''}">
                        <i class="bi bi-receipt-cutoff nav-icon"></i>
                        <span>Hóa đơn</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/inventory"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('inventory') ? 'active' : ''}">
                        <i class="bi bi-boxes nav-icon"></i>
                        <span>Kho &amp; Tồn kho</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/discounts"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('discount') ? 'active' : ''}">
                        <i class="bi bi-ticket-perforated-fill nav-icon"></i>
                        <span>Mã giảm giá</span>
                    </a>

                    <!-- GROUP 2.5: SERVICES -->
                    <div class="sidebar-section-label">Dịch Vụ Cầu Lông &amp; Hậu Mãi</div>
                    <a href="${pageContext.request.contextPath}/admin/stringing"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('stringing') ? 'active' : ''}">
                        <i class="bi bi-tools nav-icon text-warning"></i>
                        <span>Căng cước đan vợt</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/warranty"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('warranty') ? 'active' : ''}">
                        <i class="bi bi-patch-check-fill nav-icon text-info"></i>
                        <span>Bảo hành điện tử</span>
                    </a>

                    <!-- GROUP 3: CUSTOMERS -->
                    <div class="sidebar-section-label">Quản Lý Người Dùng &amp; Thành Viên</div>
                    <a href="${pageContext.request.contextPath}/admin/users"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('user') ? 'active' : ''}">
                        <i class="bi bi-people-fill nav-icon"></i>
                        <span>Người dùng &amp; Phân quyền</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/customer360"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('customer360') ? 'active' : ''}">
                        <i class="bi bi-person-bounding-box nav-icon"></i>
                        <span>Customer 360&#x00B0;</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/reviews"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('review') ? 'active' : ''}">
                        <i class="bi bi-star-half nav-icon"></i>
                        <span>Đánh giá &amp; Feedback</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/wishlists"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('wishlist') ? 'active' : ''}">
                        <i class="bi bi-heart-fill nav-icon"></i>
                        <span>Yêu thích</span>
                    </a>

                    <!-- GROUP 4: CONTENT & MARKETING -->
                    <div class="sidebar-section-label">Nội Dung &amp; Truyền Thông</div>
                    <a href="${pageContext.request.contextPath}/admin/news"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('news') ? 'active' : ''}">
                        <i class="bi bi-newspaper nav-icon"></i>
                        <span>Tin tức &amp; Bài viết</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/banners"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('banner') ? 'active' : ''}">
                        <i class="bi bi-images nav-icon"></i>
                        <span>Banners Quảng Cáo</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/contacts"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('contact') ? 'active' : ''}">
                        <i class="bi bi-chat-dots-fill nav-icon"></i>
                        <span>Liên hệ phản hồi</span>
                    </a>

                    <!-- GROUP 5: SYSTEM -->
                    <div class="sidebar-section-label">Hệ Thống &amp; Cửa Hàng</div>

                    <a href="${pageContext.request.contextPath}/admin/suppliers"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('supplier') ? 'active' : ''}">
                        <i class="bi bi-truck nav-icon text-primary"></i>
                        <span>Nhà cung cấp</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/shifts"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('shift') ? 'active' : ''}">
                        <i class="bi bi-clock-history nav-icon text-warning"></i>
                        <span>Ca làm việc POS</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/system-config"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('system_config') ? 'active' : ''}">
                        <i class="bi bi-sliders2 nav-icon text-info"></i>
                        <span>Cấu hình hệ thống</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/rewards"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('reward') ? 'active' : ''}">
                        <i class="bi bi-award-fill nav-icon"></i>
                        <span>Điểm thưởng thành viên</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/notifications"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('notifications') ? 'active' : ''}">
                        <i class="bi bi-bell-fill nav-icon text-warning"></i>
                        <span>Hộp thư thông báo</span>
                        <c:if test="${not empty adminUnreadCount && adminUnreadCount > 0}">
                            <span class="badge bg-danger rounded-pill ms-auto">${adminUnreadCount}</span>
                        </c:if>
                    </a>

                    <a href="${pageContext.request.contextPath}/admin/logs"
                        class="sidebar-nav-link ${pageContext.request.servletPath.contains('log') ? 'active' : ''}">
                        <i class="bi bi-shield-check nav-icon"></i>
                        <span>Nhật ký (Logs)</span>
                    </a>

                    <a href="${pageContext.request.contextPath}/home" target="_blank" class="sidebar-nav-link">
                        <i class="bi bi-globe2 nav-icon"></i>
                        <span>Xem trang bán hàng</span>
                        <i class="bi bi-arrow-up-right-circle ms-auto" style="font-size: 0.75rem; opacity: 0.7;"></i>
                    </a>

                </div>

                <!-- Bottom: User Card + Logout (Cuộn dài xuống đến Đăng xuất là dừng) -->
                <div class="sidebar-bottom">
                    <c:if test="${not empty sessionScope.user}">
                        <div class="sidebar-user-card" id="adminUserCard" onclick="toggleAdminPanelVersions()"
                            style="cursor: pointer;" title="Nhấn để chọn phiên bản Admin (V1 / V2 React)">
                            <div class="sidebar-user-avatar position-relative" style="overflow: visible;">
                                <c:set var="admSideAvatar" value="" />
                                <c:choose>
                                    <c:when test="${not empty sessionScope.user.hinhAnh}">
                                        <c:set var="admSideAvatar"
                                            value="${fn:startsWith(sessionScope.user.hinhAnh, 'http') ? sessionScope.user.hinhAnh : pageContext.request.contextPath.concat('/').concat(sessionScope.user.hinhAnh)}" />
                                    </c:when>
                                    <c:when
                                        test="${not empty sessionScope.user.avatarUrl and not fn:endsWith(sessionScope.user.avatarUrl, 'default-avatar.svg')}">
                                        <c:set var="admSideAvatar"
                                            value="${fn:startsWith(sessionScope.user.avatarUrl, 'http') ? sessionScope.user.avatarUrl : pageContext.request.contextPath.concat('/').concat(sessionScope.user.avatarUrl)}" />
                                    </c:when>
                                    <c:when test="${not empty sessionScope.user.username}">
                                        <c:set var="admSideAvatar"
                                            value="${pageContext.request.contextPath}/assets/img/profile/${sessionScope.user.maNguoiDung}_${sessionScope.user.username}.jpg" />
                                    </c:when>
                                </c:choose>
                                <c:choose>
                                    <c:when test="${not empty admSideAvatar}">
                                        <img src="${admSideAvatar}" alt="Avatar" class="rounded-2 shadow-xs"
                                            style="width: 100%; height: 100%; object-fit: cover; border-radius: 10px;"
                                            onerror="this.style.display='none';this.nextElementSibling.style.display='flex';">
                                        <span class="w-100 h-100 align-items-center justify-content-center"
                                            style="display: none;">${fn:substring(fn:toUpperCase(sessionScope.user.hoTen),
                                            0, 2)}</span>
                                    </c:when>
                                    <c:otherwise>
                                        <span>${fn:substring(fn:toUpperCase(sessionScope.user.hoTen), 0, 2)}</span>
                                    </c:otherwise>
                                </c:choose>
                                <span class="sidebar-online-dot"></span>
                            </div>
                            <div class="min-w-0 flex-grow-1">
                                <div class="sidebar-user-name text-truncate">${fn:escapeXml(sessionScope.user.hoTen)}
                                </div>
                                <div class="sidebar-user-role d-flex align-items-center justify-content-between">
                                    <span><i class="bi bi-shield-fill-check me-1"></i>${not empty
                                        sessionScope.user.vaiTro ? sessionScope.user.vaiTro : 'Admin'}</span>
                                    <i id="adminVersionChevron" class="bi bi-chevron-down ms-1"
                                        style="font-size: 0.72rem; transition: transform 0.25s ease;"></i>
                                </div>
                            </div>
                        </div>

                        <!-- 2 Phiên Bản Admin (Dropdown mở ra khi click Quản Trị Viên) -->
                        <div id="adminVersionMenu"
                            style="display: none; margin-bottom: 0.85rem; padding: 8px; background: rgba(255, 255, 255, 0.96); border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 14px; backdrop-filter: blur(14px); box-shadow: 0 12px 28px -6px rgba(5, 150, 105, 0.18);">
                            <div
                                style="font-size: 0.65rem; color: #047857; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; padding: 2px 6px 8px;">
                                <i class="bi bi-layers-fill text-success me-1"></i>Chọn phiên bản quản trị:
                            </div>

                            <!-- Phiên bản 1: APEX 4.0 PRO (Hiện tại) -->
                            <a href="${pageContext.request.contextPath}/admin/dashboard/V1"
                                class="admin-version-item d-flex align-items-center gap-2 p-2 rounded-3 text-decoration-none mb-1.5 ${not pageContext.request.requestURI.endsWith('/V2') ? 'active-version' : ''}">
                                <div class="ver-badge ver-v1">V1</div>
                                <div class="flex-grow-1 min-w-0">
                                    <div class="ver-title">Phiên bản hiện tại</div>
                                    <div class="ver-sub text-success">APEX 4.0 PRO</div>
                                </div>
                                <c:if test="${not pageContext.request.requestURI.endsWith('/V2')}">
                                    <span class="badge bg-success text-white rounded-pill px-1.5 py-0.5"
                                        style="font-size: 0.58rem;">ĐANG DÙNG</span>
                                </c:if>
                            </a>

                            <!-- Phiên bản 2: REACT ENTERPRISE (V2) -->
                            <a href="${pageContext.request.contextPath}/admin/dashboard/V2"
                                class="admin-version-item d-flex align-items-center gap-2 p-2 rounded-3 text-decoration-none ${pageContext.request.requestURI.endsWith('/V2') ? 'active-version' : ''}">
                                <div class="ver-badge ver-v2">V2</div>
                                <div class="flex-grow-1 min-w-0">
                                    <div class="ver-title">Phiên bản Admin React</div>
                                    <div class="ver-sub text-info">React 18 SPA Engine</div>
                                </div>
                                <c:if test="${pageContext.request.requestURI.endsWith('/V2')}">
                                    <span class="badge bg-info text-white rounded-pill px-1.5 py-0.5"
                                        style="font-size: 0.58rem;">ĐANG DÙNG</span>
                                </c:if>
                                <c:if test="${not pageContext.request.requestURI.endsWith('/V2')}">
                                    <i class="bi bi-box-arrow-up-right text-info" style="font-size: 0.72rem;"></i>
                                </c:if>
                            </a>
                        </div>
                    </c:if>
                    <a href="${pageContext.request.contextPath}/logout" class="sidebar-logout"
                        onclick="return confirm('Bạn có chắc chắn muốn đăng xuất khỏi hệ thống quản trị BadmintonShop?');">
                        <i class="bi bi-box-arrow-right"></i>
                        <span>Đăng xuất</span>
                    </a>
                </div>
            </div>
            <div class="admin-sidebar-backdrop" id="sidebarBackdrop"></div>

            <script>
                // Live Search Filter for Sidebar Menu Items
                (function () {
                    const filterInput = document.getElementById('adminMenuFilter');
                    const navContainer = document.getElementById('sidebarMenuNav');
                    if (!filterInput || !navContainer) return;

                    // Shortcut Ctrl+/ to focus search
                    document.addEventListener('keydown', function (e) {
                        if ((e.ctrlKey || e.metaKey) && e.key === '/') {
                            e.preventDefault();
                            filterInput.focus();
                        }
                    });

                    filterInput.addEventListener('input', function () {
                        const query = this.value.trim().toLowerCase();
                        const links = navContainer.querySelectorAll('.sidebar-nav-link');
                        const labels = navContainer.querySelectorAll('.sidebar-section-label');

                        links.forEach(link => {
                            const text = link.textContent.toLowerCase();
                            if (!query || text.includes(query)) {
                                link.style.display = 'flex';
                            } else {
                                link.style.display = 'none';
                            }
                        });

                        // Hide section labels if all its links are hidden
                        labels.forEach(label => {
                            let nextEl = label.nextElementSibling;
                            let hasVisible = false;
                            while (nextEl && !nextEl.classList.contains('sidebar-section-label')) {
                                if (nextEl.classList.contains('sidebar-nav-link') && nextEl.style.display !== 'none') {
                                    hasVisible = true;
                                    break;
                                }
                                nextEl = nextEl.nextElementSibling;
                            }
                            label.style.display = (!query || hasVisible) ? 'flex' : 'none';
                        });
                    });
                })();

                // Toggle Version Switcher on clicking Quản Trị Viên
                function toggleAdminPanelVersions() {
                    const menu = document.getElementById('adminVersionMenu');
                    const chevron = document.getElementById('adminVersionChevron');
                    if (!menu) return;
                    const isHidden = menu.style.display === 'none' || !menu.style.display;
                    menu.style.display = isHidden ? 'block' : 'none';
                    if (chevron) {
                        chevron.style.transform = isHidden ? 'rotate(180deg)' : 'rotate(0deg)';
                    }
                }

                // Auto open version menu if on V2
                document.addEventListener('DOMContentLoaded', function () {
                    if (window.location.pathname.endsWith('/V2')) {
                        const menu = document.getElementById('adminVersionMenu');
                        const chevron = document.getElementById('adminVersionChevron');
                        if (menu) menu.style.display = 'block';
                        if (chevron) chevron.style.transform = 'rotate(180deg)';
                    }
                });
            </script>