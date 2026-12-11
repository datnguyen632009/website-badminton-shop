<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
            <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
                <!DOCTYPE html>
                <html lang="vi">

                <head>
                    <meta charset="UTF-8">
                    <meta name="viewport" content="width=device-width, initial-scale=1.0">
                    <meta name="description" content="Dashboard V35 Quản Trị & Báo Cáo Doanh Thu - Badminton Shop">
                    <title>Dashboard V35 Quản Trị &amp; Báo Cáo - Badminton Shop</title>
                    <link rel="icon" type="image/svg+xml"
                        href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#x1F3F8;</text></svg>">
                    <!-- Bootstrap 5.3.3 CSS -->
                    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
                        rel="stylesheet" crossorigin="anonymous">
                    <!-- Bootstrap Icons -->
                    <link rel="stylesheet"
                        href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css"
                        crossorigin="anonymous">
                    <!-- Google Fonts Inter, Roboto & JetBrains Mono -->
                    <link rel="preconnect" href="https://fonts.googleapis.com" />
                    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
                    <link
                        href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Montserrat:wght@600;700;800;900&family=Roboto:wght@300;400;500;700;900&family=JetBrains+Mono:wght@400;500;600;700;800&display=swap"
                        rel="stylesheet">
                    <!-- Admin Premium CSS -->
                    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/admin.css">
                    <link rel="stylesheet"
                        href="${pageContext.request.contextPath}/assets/css/admin-modern.css?v=20261118_v35_fix2">
                    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/animations.css">
                    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/components.css">
                    <link rel="stylesheet"
                        href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css?v=20261118_v35_fix2">
                    <!-- Dashboard V35 White & Emerald Green Glassmorphism Theme -->
                    <link rel="stylesheet"
                        href="${pageContext.request.contextPath}/assets/css/dashboard-v35-emerald.css?v=20261118_v35_color">
                    <style>
                        :root {
                            --bs-primary: #059669;
                            --bs-primary-rgb: 5, 150, 105;
                        }

                        body {
                            font-family: 'Inter', 'Roboto', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                            color: #0f172a;
                        }

                        .font-mono {
                            font-family: 'JetBrains Mono', monospace;
                        }

                        .rank-badge {
                            font-family: 'JetBrains Mono', monospace;
                            width: 28px;
                            height: 28px;
                            border-radius: 8px;
                            display: inline-flex;
                            align-items: center;
                            justify-content: center;
                            font-weight: 800;
                            font-size: 0.8rem;
                        }
                    </style>
                </head>

                <body class="v35-emerald-theme">
                    <div class="admin-shell">
                        <jsp:include page="/views/layout/sidebar_admin_v1.jsp" />
                        <div class="admin-main-wrap">
                            <jsp:include page="/views/layout/admin_header_v1.jsp" />
                            <main class="admin-main-content">

                                <c:set var="safeTotalOrders"
                                    value="${empty stats.TongDonHang ? 0 : stats.TongDonHang}" />
                                <c:set var="safeCompletedOrders"
                                    value="${empty stats.DonHoanThanh ? 0 : stats.DonHoanThanh}" />
                                <c:set var="completionRate"
                                    value="${safeTotalOrders > 0 ? (safeCompletedOrders * 100 / safeTotalOrders) : 0}" />

                                <!-- 💎 Dashboard V35 Hero Banner (White & Emerald Glassmorphism) -->
                                <div
                                    class="v35-hero-banner d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
                                    <div class="position-relative" style="z-index: 2;">
                                        <div class="d-flex align-items-center gap-2 mb-2 flex-wrap">
                                            <span class="v35-badge-version">
                                                <i class="bi bi-gem"></i>
                                                <span>DASHBOARD V35 &bull; EMERALD GLASS</span>
                                            </span>
                                            <span class="v35-badge-live">
                                                <span class="v35-live-dot"></span>
                                                <span>Trực Tuyến Thời Gian Thực 100% DB</span>
                                            </span>
                                        </div>
                                        <h2 class="v35-hero-title mb-1">
                                            Dashboard Quản Trị &amp; Báo Cáo <span
                                                class="v35-hero-title-accent">(Executive Cockpit V35)</span>
                                        </h2>
                                        <p class="v35-hero-sub mb-0">
                                            <i class="bi bi-database-check text-success me-1"></i>Hệ thống đồng bộ 100%
                                            dữ liệu thực từ CSDL &bull; Phân tích bán hàng tương tác &bull; Quản lý
                                            khách hàng &amp; doanh thu toàn diện.
                                        </p>
                                    </div>
                                    <div class="d-flex align-items-center gap-2 flex-wrap position-relative"
                                        style="z-index: 2;">
                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                            class="v35-btn-primary">
                                            <i class="bi bi-bag-check-fill"></i> Quản Lý Đơn Hàng
                                        </a>
                                        <a href="${pageContext.request.contextPath}/admin/users" class="v35-btn-glass">
                                            <i class="bi bi-people-fill"></i> Khách Hàng
                                        </a>
                                        <a href="${pageContext.request.contextPath}/admin/export?type=revenue"
                                            class="v35-btn-glass">
                                            <i class="bi bi-file-earmark-spreadsheet"></i> Xuất Báo Cáo
                                        </a>
                                    </div>
                                </div>

                                <!-- 🔍 Date Filter Bar V35 (Glassmorphism + Full-width Date Pickers) -->
                                <div class="card border-0 p-3 mb-4 v35-filter-bar">
                                    <div class="d-flex flex-wrap justify-content-between align-items-center gap-3">
                                        <div class="d-flex flex-wrap align-items-center gap-2">
                                            <span class="small fw-bold text-uppercase me-1"
                                                style="color: #047857; letter-spacing: 0.6px;">
                                                <i class="bi bi-funnel-fill me-1 text-success"></i>Kỳ báo cáo:
                                            </span>
                                            <a href="${pageContext.request.contextPath}/admin/dashboard?filter=today"
                                                class="filter-btn ${filter == 'today' ? 'active' : ''}">Hôm nay</a>
                                            <a href="${pageContext.request.contextPath}/admin/dashboard?filter=yesterday"
                                                class="filter-btn ${filter == 'yesterday' ? 'active' : ''}">Hôm qua</a>
                                            <a href="${pageContext.request.contextPath}/admin/dashboard?filter=7days"
                                                class="filter-btn ${filter == '7days' ? 'active' : ''}">7 ngày qua</a>
                                            <a href="${pageContext.request.contextPath}/admin/dashboard?filter=30days"
                                                class="filter-btn ${filter == '30days' ? 'active' : ''}">30 ngày qua</a>
                                            <a href="${pageContext.request.contextPath}/admin/dashboard?filter=thismonth"
                                                class="filter-btn ${filter == 'thismonth' ? 'active' : ''}">Tháng
                                                này</a>
                                            <a href="${pageContext.request.contextPath}/admin/dashboard?filter=all"
                                                class="filter-btn ${filter == 'all' ? 'active' : ''}">Tất cả</a>
                                        </div>

                                        <!-- Custom Date Range Form (Fixed width so dd/mm/yyyy never clips) -->
                                        <form action="${pageContext.request.contextPath}/admin/dashboard" method="GET"
                                            class="d-flex flex-wrap align-items-center gap-2 m-0">
                                            <input type="hidden" name="filter" value="custom" />
                                            <div class="d-flex align-items-center gap-1.5">
                                                <i class="bi bi-calendar3 text-success"></i>
                                                <input type="date" name="startDate" value="${fn:escapeXml(startDate)}"
                                                    class="form-control form-control-sm v35-date-input" required
                                                    title="Từ ngày" />
                                            </div>
                                            <span class="text-muted small fw-semibold">đến</span>
                                            <div>
                                                <input type="date" name="endDate" value="${fn:escapeXml(endDate)}"
                                                    class="form-control form-control-sm v35-date-input" required
                                                    title="Đến ngày" />
                                            </div>
                                            <button type="submit" class="v35-btn-primary py-1.5 px-3"
                                                style="font-size: 0.8rem;">
                                                <i class="bi bi-search"></i> Lọc
                                            </button>
                                        </form>
                                    </div>
                                </div>

                                <!-- 💰 Tổng Quan Doanh Thu & Doanh Số — KPI Cards V35 (White & Emerald Glass) -->
                                <div class="row g-4 mb-4">
                                    <!-- Card 1: Doanh Thu Thuần (Featured Radiant Emerald) -->
                                    <div class="col-xl-3 col-md-6">
                                        <div class="card border-0 h-100 v35-kpi-card v35-kpi-featured">
                                            <div class="v35-kpi-orb"></div>
                                            <div class="card-body p-4 position-relative" style="z-index: 2;">
                                                <div class="d-flex justify-content-between align-items-start gap-2">
                                                    <div class="min-w-0">
                                                        <p class="v35-kpi-label mb-1">Doanh Thu Thuần</p>
                                                        <div class="v35-kpi-value">
                                                            <span class="counter-val"
                                                                data-count="${empty stats.TongDoanhThu ? 0 : stats.TongDoanhThu}"
                                                                data-suffix=" đồng">
                                                                <fmt:formatNumber
                                                                    value="${empty stats.TongDoanhThu ? 0 : stats.TongDoanhThu}"
                                                                    type="number" maxFractionDigits="0" /> đồng
                                                            </span>
                                                        </div>
                                                        <div class="v35-kpi-sub d-flex align-items-center gap-1">
                                                            <i class="bi bi-graph-up-arrow"></i>
                                                            <span>Đơn hàng Hoàn thành</span>
                                                        </div>
                                                    </div>
                                                    <div class="v35-kpi-icon">
                                                        <i class="bi bi-cash-coin"></i>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Card 2: Đơn Hoàn Thành (Ocean Sapphire Glass) -->
                                    <div class="col-xl-3 col-md-6">
                                        <div class="card border-0 h-100 v35-kpi-card v35-kpi-sapphire">
                                            <div class="v35-kpi-orb"></div>
                                            <div class="card-body p-4 position-relative" style="z-index: 2;">
                                                <div class="d-flex justify-content-between align-items-start gap-2">
                                                    <div class="min-w-0 flex-grow-1">
                                                        <p class="v35-kpi-label mb-1">Đơn Hoàn Thành</p>
                                                        <div class="v35-kpi-value">
                                                            <span class="counter-val"
                                                                data-count="${safeCompletedOrders}">${safeCompletedOrders}</span>
                                                            <span class="v35-kpi-unit"
                                                                style="font-size:0.98rem;font-weight:700;">/
                                                                ${safeTotalOrders} đơn</span>
                                                        </div>
                                                        <div
                                                            class="v35-kpi-sub d-flex align-items-center justify-content-between">
                                                            <span><i class="bi bi-check-circle-fill me-1"></i>Tỷ lệ hoàn
                                                                tất</span>
                                                            <span class="font-mono fw-bold">
                                                                <fmt:formatNumber value="${completionRate}"
                                                                    maxFractionDigits="1" />%
                                                            </span>
                                                        </div>
                                                        <div class="v35-mini-progress">
                                                            <div class="v35-mini-progress-bar"
                                                                data-progress="${completionRate > 100 ? 100 : completionRate}">
                                                            </div>
                                                        </div>
                                                    </div>
                                                    <div class="v35-kpi-icon">
                                                        <i class="bi bi-bag-check-fill"></i>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Card 3: Giá Trị Đơn Trung Bình (Royal Amber Gold Glass) -->
                                    <div class="col-xl-3 col-md-6">
                                        <div class="card border-0 h-100 v35-kpi-card v35-kpi-amber">
                                            <div class="v35-kpi-orb"></div>
                                            <div class="card-body p-4 position-relative" style="z-index: 2;">
                                                <div class="d-flex justify-content-between align-items-start gap-2">
                                                    <div class="min-w-0">
                                                        <p class="v35-kpi-label mb-1">Giá Trị TB / Đơn (AOV)</p>
                                                        <div class="v35-kpi-value">
                                                            <span class="counter-val"
                                                                data-count="${empty stats.GiaTriDonTrungBinh ? 0 : stats.GiaTriDonTrungBinh}"
                                                                data-suffix=" đồng">
                                                                <fmt:formatNumber
                                                                    value="${empty stats.GiaTriDonTrungBinh ? 0 : stats.GiaTriDonTrungBinh}"
                                                                    type="number" maxFractionDigits="0" /> đồng
                                                            </span>
                                                        </div>
                                                        <div class="v35-kpi-sub">
                                                            <i class="bi bi-receipt-cutoff me-1"></i>Average Order Value
                                                        </div>
                                                    </div>
                                                    <div class="v35-kpi-icon">
                                                        <i class="bi bi-bar-chart-line-fill"></i>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Card 4: Khách Hàng Mới & Tồn Kho (Royal Violet Indigo Glass) -->
                                    <div class="col-xl-3 col-md-6">
                                        <div class="card border-0 h-100 v35-kpi-card v35-kpi-violet">
                                            <div class="v35-kpi-orb"></div>
                                            <div class="card-body p-4 position-relative" style="z-index: 2;">
                                                <div class="d-flex justify-content-between align-items-start gap-2">
                                                    <div class="min-w-0">
                                                        <p class="v35-kpi-label mb-1">Khách Mới &amp; Tồn Kho</p>
                                                        <div class="v35-kpi-value">
                                                            +<span class="counter-val"
                                                                data-count="${empty stats.TongKhachHangMoi ? 0 : stats.TongKhachHangMoi}">${empty
                                                                stats.TongKhachHangMoi ? 0 :
                                                                stats.TongKhachHangMoi}</span>
                                                            <span class="v35-kpi-unit"
                                                                style="font-size:0.9rem;font-weight:700;">khách
                                                                mới</span>
                                                        </div>
                                                        <div class="v35-kpi-sub">
                                                            <c:choose>
                                                                <c:when test="${stats.SoLuongTonThap > 0}">
                                                                    <a href="${pageContext.request.contextPath}/admin/inventory"
                                                                        class="badge rounded-pill px-2.5 py-1 text-decoration-none fw-bold"
                                                                        style="background:#fef3c7; color:#92400e; border: 1px solid #fde68a; box-shadow: 0 2px 8px rgba(0,0,0,0.16);">
                                                                        <i
                                                                            class="bi bi-exclamation-triangle-fill me-1"></i>${stats.SoLuongTonThap}
                                                                        SP sắp hết
                                                                    </a>
                                                                </c:when>
                                                                <c:otherwise>
                                                                    <span class="v35-safe-stock"><i
                                                                            class="bi bi-shield-check me-1"></i>Tồn kho
                                                                        an toàn (${empty stats.TongSanPham ? 0 :
                                                                        stats.TongSanPham} SP)</span>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </div>
                                                    </div>
                                                    <div class="v35-kpi-icon">
                                                        <i class="bi bi-people-fill"></i>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- 📊 Chi Tiết Đơn Hàng Theo Trạng Thái Trong Kỳ (5 Semantic Glass Color Tiles) -->
                                <div class="row g-4 mb-4">
                                    <div class="col-12">
                                        <div class="card border-0 v35-glass-card">
                                            <div
                                                class="card-header d-flex justify-content-between align-items-center flex-wrap gap-2">
                                                <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                    <i class="bi bi-list-check text-success me-2"></i>Chi Tiết Đơn Hàng
                                                    Theo Trạng Thái Trong Kỳ
                                                </h6>
                                                <span class="badge rounded-pill px-3 py-1.5 font-mono"
                                                    style="background: #ecfdf5; color: #047857; border: 1px solid rgba(16,185,129,0.28);">
                                                    Tổng: ${safeTotalOrders} đơn
                                                </span>
                                            </div>
                                            <div class="card-body p-4">
                                                <div class="row g-3">
                                                    <div class="col-6 col-md col-xl">
                                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                                            class="order-status-metric-tile v35-status-tile v35-status-pending text-center">
                                                            <div class="v35-status-count font-mono">${empty
                                                                stats.DonChoXacNhan ? 0 : stats.DonChoXacNhan}</div>
                                                            <div class="v35-status-label"><i
                                                                    class="bi bi-clock-history me-1"></i>Chờ xác nhận
                                                            </div>
                                                        </a>
                                                    </div>
                                                    <div class="col-6 col-md col-xl">
                                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                                            class="order-status-metric-tile v35-status-tile v35-status-processing text-center">
                                                            <div class="v35-status-count font-mono">${empty
                                                                stats.DonDangXuLy ? 0 : stats.DonDangXuLy}</div>
                                                            <div class="v35-status-label"><i
                                                                    class="bi bi-gear-fill me-1"></i>Đang xử lý</div>
                                                        </a>
                                                    </div>
                                                    <div class="col-6 col-md col-xl">
                                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                                            class="order-status-metric-tile v35-status-tile v35-status-shipping text-center">
                                                            <div class="v35-status-count font-mono">${empty
                                                                stats.DonDangGiao ? 0 : stats.DonDangGiao}</div>
                                                            <div class="v35-status-label"><i
                                                                    class="bi bi-truck me-1"></i>Đang giao hàng</div>
                                                        </a>
                                                    </div>
                                                    <div class="col-6 col-md col-xl">
                                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                                            class="order-status-metric-tile v35-status-tile v35-status-completed text-center">
                                                            <div class="v35-status-count font-mono">
                                                                ${safeCompletedOrders}</div>
                                                            <div class="v35-status-label"><i
                                                                    class="bi bi-check2-circle me-1"></i>Hoàn thành
                                                            </div>
                                                        </a>
                                                    </div>
                                                    <div class="col-6 col-md col-xl">
                                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                                            class="order-status-metric-tile v35-status-tile v35-status-cancelled text-center">
                                                            <div class="v35-status-count font-mono">${empty
                                                                stats.DonDaHuy ? 0 : stats.DonDaHuy}</div>
                                                            <div class="v35-status-label"><i
                                                                    class="bi bi-x-circle me-1"></i>Đã hủy</div>
                                                        </a>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- 📈 Bảng Phân Tích Bán Hàng Tương Tác (Interactive Charts Row) -->
                                <div class="row g-4 mb-4">
                                    <!-- Interactive Area / Bar Revenue Chart -->
                                    <div class="col-xl-8 col-md-12">
                                        <div class="card border-0 v35-glass-card h-100">
                                            <div
                                                class="card-header d-flex align-items-center justify-content-between flex-wrap gap-2">
                                                <div class="d-flex align-items-center gap-2">
                                                    <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                        <i class="bi bi-graph-up-arrow text-success me-2"></i>Phân Tích
                                                        Bán Hàng &amp; Doanh Thu Tương Tác
                                                    </h6>
                                                    <span class="badge rounded-pill px-2.5 py-1"
                                                        style="background:#ecfdf5; color:#047857; font-size:0.72rem; font-weight:700; border: 1px solid rgba(16,185,129,0.22);">
                                                        <c:choose>
                                                            <c:when test="${byDay}">Theo ngày</c:when>
                                                            <c:otherwise>Theo tháng</c:otherwise>
                                                        </c:choose>
                                                    </span>
                                                </div>
                                                <div class="v35-chart-switcher" role="group"
                                                    aria-label="Chọn kiểu biểu đồ">
                                                    <button type="button" class="v35-chart-tab active"
                                                        data-chart-mode="area">
                                                        <i class="bi bi-activity me-1"></i>Biểu đồ Vùng
                                                    </button>
                                                    <button type="button" class="v35-chart-tab" data-chart-mode="bar">
                                                        <i class="bi bi-bar-chart-fill me-1"></i>Biểu đồ Cột
                                                    </button>
                                                </div>
                                            </div>
                                            <div class="card-body p-4" style="position:relative;min-height:330px;">
                                                <c:choose>
                                                    <c:when test="${empty revenueOverTime}">
                                                        <div
                                                            class="d-flex flex-column align-items-center justify-content-center h-100 text-muted py-5">
                                                            <div class="v35-kpi-icon mb-3"
                                                                style="width:58px;height:58px;font-size:1.6rem;">
                                                                <i class="bi bi-bar-chart-line"></i>
                                                            </div>
                                                            <div class="fw-bold text-dark mb-1">Chưa có doanh thu phát
                                                                sinh trong kỳ lọc này</div>
                                                            <small class="text-muted">Chọn kỳ "Tất cả" hoặc chờ đơn hàng
                                                                hoàn thành để xem biểu đồ tương tác.</small>
                                                        </div>
                                                    </c:when>
                                                    <c:otherwise>
                                                        <canvas id="revenueChart" style="max-height:305px;"></canvas>
                                                    </c:otherwise>
                                                </c:choose>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Doughnut: Order Status Ratio -->
                                    <div class="col-xl-4 col-md-12">
                                        <div class="card border-0 v35-glass-card h-100">
                                            <div class="card-header d-flex align-items-center justify-content-between">
                                                <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                    <i class="bi bi-pie-chart-fill text-success me-2"></i>Tỷ Trọng Đơn
                                                    Hàng
                                                </h6>
                                                <span class="small fw-semibold text-muted font-mono">${safeTotalOrders}
                                                    đơn</span>
                                            </div>
                                            <div class="card-body d-flex justify-content-center align-items-center p-4"
                                                style="position:relative;min-height:330px;">
                                                <c:choose>
                                                    <c:when test="${safeTotalOrders == 0}">
                                                        <div class="text-center text-muted py-5">
                                                            <div class="v35-kpi-icon mb-3 mx-auto"
                                                                style="width:58px;height:58px;font-size:1.6rem;">
                                                                <i class="bi bi-pie-chart"></i>
                                                            </div>
                                                            <div class="fw-bold text-dark mb-1">Chưa có đơn hàng trong
                                                                kỳ</div>
                                                            <small class="text-muted">Tỷ trọng trạng thái sẽ tự động cập
                                                                nhật khi có đơn mới.</small>
                                                        </div>
                                                    </c:when>
                                                    <c:otherwise>
                                                        <canvas id="orderStatusChart"
                                                            style="max-height:285px;"></canvas>
                                                    </c:otherwise>
                                                </c:choose>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- 👥 Quản Lý Người Dùng & Khách Hàng (Real DB Interactive Widget V35) -->
                                <div class="row g-4 mb-4">
                                    <div class="col-12">
                                        <div class="card border-0 v35-glass-card">
                                            <div
                                                class="card-header d-flex flex-wrap align-items-center justify-content-between gap-3">
                                                <div class="d-flex align-items-center gap-2 flex-wrap">
                                                    <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                        <i class="bi bi-people-fill text-success me-2"></i>Quản Lý Người
                                                        Dùng &amp; Khách Hàng
                                                    </h6>
                                                    <span class="badge rounded-pill px-2.5 py-1 font-mono"
                                                        style="background:#ecfdf5; color:#047857; border:1px solid rgba(16,185,129,0.25);">
                                                        Tổng: ${empty totalUsersCount ? 0 : totalUsersCount} tài khoản
                                                    </span>
                                                    <span class="badge rounded-pill px-2.5 py-1 font-mono"
                                                        style="background:#ffffff; color:#065f46; border:1px solid rgba(16,185,129,0.22);">
                                                        Khách hàng: ${empty totalCustomersCount ? 0 :
                                                        totalCustomersCount}
                                                    </span>
                                                    <span class="badge rounded-pill px-2.5 py-1 font-mono"
                                                        style="background:#ffffff; color:#475569; border:1px solid #e2e8f0;">
                                                        Quản trị: ${empty totalStaffCount ? 0 : totalStaffCount}
                                                    </span>
                                                </div>
                                                <div class="d-flex align-items-center gap-2 flex-wrap">
                                                    <div class="position-relative">
                                                        <i class="bi bi-search position-absolute text-success"
                                                            style="left: 12px; top: 50%; transform: translateY(-50%); font-size: 0.8rem;"></i>
                                                        <input type="text" id="v35UserSearch" class="v35-search-input"
                                                            placeholder="Tìm tên, email, mã KH..." autocomplete="off" />
                                                    </div>
                                                    <a href="${pageContext.request.contextPath}/admin/users"
                                                        class="v35-btn-primary py-1.5 px-3" style="font-size: 0.78rem;">
                                                        <i class="bi bi-person-gear"></i> Quản lý tất cả
                                                    </a>
                                                </div>
                                            </div>
                                            <div class="card-body p-0">
                                                <div class="table-responsive">
                                                    <table class="table align-middle mb-0 v35-table"
                                                        id="v35CustomerTable" style="min-width: 720px;">
                                                        <thead>
                                                            <tr>
                                                                <th style="width: 110px;">Mã KH</th>
                                                                <th>Người Dùng / Khách Hàng</th>
                                                                <th>Liên Hệ</th>
                                                                <th class="text-center" style="width: 120px;">Vai Trò
                                                                </th>
                                                                <th class="text-center" style="width: 120px;">Điểm
                                                                    Thưởng</th>
                                                                <th class="text-center" style="width: 130px;">Trạng Thái
                                                                </th>
                                                                <th class="text-end" style="width: 150px;">Thao Tác</th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <c:choose>
                                                                <c:when test="${not empty allUsers}">
                                                                    <c:forEach var="u" items="${allUsers}"
                                                                        varStatus="uLoop">
                                                                        <c:if test="${uLoop.index < 8}">
                                                                            <tr class="v35-user-row">
                                                                                <td class="font-mono fw-bold"
                                                                                    style="color: #059669;">
                                                                                    <c:out value="${u.maKhachHang}" />
                                                                                </td>
                                                                                <td>
                                                                                    <div
                                                                                        class="d-flex align-items-center gap-2.5">
                                                                                        <c:set var="uAvatar" value="" />
                                                                                        <c:choose>
                                                                                            <c:when
                                                                                                test="${not empty u.hinhAnh}">
                                                                                                <c:set var="uAvatar"
                                                                                                    value="${fn:startsWith(u.hinhAnh, 'http') ? u.hinhAnh : pageContext.request.contextPath.concat('/').concat(u.hinhAnh)}" />
                                                                                            </c:when>
                                                                                            <c:when
                                                                                                test="${not empty u.avatarUrl and not fn:endsWith(u.avatarUrl, 'default-avatar.svg')}">
                                                                                                <c:set var="uAvatar"
                                                                                                    value="${fn:startsWith(u.avatarUrl, 'http') ? u.avatarUrl : pageContext.request.contextPath.concat('/').concat(u.avatarUrl)}" />
                                                                                            </c:when>
                                                                                            <c:when
                                                                                                test="${not empty u.username}">
                                                                                                <c:set var="uAvatar"
                                                                                                    value="${pageContext.request.contextPath}/assets/img/profile/${u.maNguoiDung}_${u.username}.jpg" />
                                                                                            </c:when>
                                                                                        </c:choose>
                                                                                        <c:set var="uInitials"
                                                                                            value="${fn:substring(fn:toUpperCase(not empty u.hoTen ? u.hoTen : 'U'), 0, 2)}" />
                                                                                        <div class="flex-shrink-0" style="width: 38px; height: 38px;">
                                                                                            <c:choose>
                                                                                                <c:when
                                                                                                    test="${not empty uAvatar}">
                                                                                                    <img src="${uAvatar}"
                                                                                                        class="rounded-circle shadow-sm border"
                                                                                                        width="38"
                                                                                                        height="38"
                                                                                                        style="width: 38px !important; height: 38px !important; object-fit: cover !important; aspect-ratio: 1/1 !important;"
                                                                                                        alt="${fn:escapeXml(u.hoTen)}"
                                                                                                        onerror="this.outerHTML='<div class=\'v35-user-avatar\'>${uInitials}</div>';">
                                                                                                </c:when>
                                                                                                <c:otherwise>
                                                                                                    <div
                                                                                                        class="v35-user-avatar">
                                                                                                        ${uInitials}
                                                                                                    </div>
                                                                                                </c:otherwise>
                                                                                            </c:choose>
                                                                                        </div>
                                                                                        <div class="min-w-0">
                                                                                            <div class="fw-bold text-dark text-truncate"
                                                                                                style="max-width: 220px;" title="${fn:escapeXml(u.hoTen)}">
                                                                                                <c:out
                                                                                                    value="${not empty u.hoTen ? u.hoTen : (u.admin ? 'Quản Trị Viên (Admin Master)' : 'Khách Hàng')}" />
                                                                                            </div>
                                                                                            <small
                                                                                                class="text-muted font-mono d-block"
                                                                                                style="font-size: 0.78rem;">@<c:out
                                                                                                    value="${not empty u.username ? u.username : (not empty u.email ? fn:substringBefore(u.email, '@') : 'user')}" />
                                                                                            </small>
                                                                                        </div>
                                                                                    </div>
                                                                                </td>
                                                                                <td>
                                                                                    <div
                                                                                        class="small fw-semibold text-dark">
                                                                                        <c:out value="${u.email}" />
                                                                                    </div>
                                                                                    <small class="text-muted font-mono">
                                                                                        <c:out
                                                                                            value="${not empty u.soDienThoai ? u.soDienThoai : 'Chưa cập nhật SĐT'}" />
                                                                                    </small>
                                                                                </td>
                                                                                <td class="text-center">
                                                                                    <c:choose>
                                                                                        <c:when test="${u.admin}">
                                                                                            <span
                                                                                                class="badge rounded-pill px-2.5 py-1"
                                                                                                style="background: linear-gradient(135deg,#059669,#10b981); color:#fff;">Admin</span>
                                                                                        </c:when>
                                                                                        <c:otherwise>
                                                                                            <span
                                                                                                class="badge rounded-pill px-2.5 py-1"
                                                                                                style="background:#ecfdf5; color:#047857; border:1px solid rgba(16,185,129,0.28);">Khách
                                                                                                hàng</span>
                                                                                        </c:otherwise>
                                                                                    </c:choose>
                                                                                </td>
                                                                                <td class="text-center font-mono fw-bold"
                                                                                    style="color: #065f46;">
                                                                                    <fmt:formatNumber
                                                                                        value="${u.diemThuong}"
                                                                                        type="number"
                                                                                        maxFractionDigits="0" /> đ
                                                                                </td>
                                                                                <td class="text-center">
                                                                                    <c:choose>
                                                                                        <c:when
                                                                                            test="${u.trangThai == 'BiKhoa' || u.trangThai == 'Bị khóa' || u.trangThai == 'Locked'}">
                                                                                            <span
                                                                                                class="badge rounded-pill px-2.5 py-1 bg-danger-subtle text-danger border border-danger-subtle">Bị
                                                                                                khóa</span>
                                                                                        </c:when>
                                                                                        <c:otherwise>
                                                                                            <span
                                                                                                class="badge rounded-pill px-2.5 py-1"
                                                                                                style="background:#dcfce7; color:#15803d; border:1px solid #bbf7d0;">Hoạt
                                                                                                động</span>
                                                                                        </c:otherwise>
                                                                                    </c:choose>
                                                                                </td>
                                                                                <td class="text-end text-nowrap">
                                                                                    <a href="${pageContext.request.contextPath}/admin/customer360?searchBy=id&amp;keyword=${u.maNguoiDung}"
                                                                                        class="btn btn-sm rounded-pill px-2.5 py-1 fw-semibold"
                                                                                        style="background:#ecfdf5; color:#047857; border:1px solid rgba(16,185,129,0.3); font-size:0.75rem;">
                                                                                        <i
                                                                                            class="bi bi-person-vcard me-1"></i>360°
                                                                                    </a>
                                                                                    <a href="${pageContext.request.contextPath}/admin/users"
                                                                                        class="btn btn-sm btn-outline-success rounded-pill px-2.5 py-1 ms-1"
                                                                                        style="font-size:0.75rem;"
                                                                                        title="Chi tiết tài khoản">
                                                                                        <i
                                                                                            class="bi bi-arrow-right"></i>
                                                                                    </a>
                                                                                </td>
                                                                            </tr>
                                                                        </c:if>
                                                                    </c:forEach>
                                                                </c:when>
                                                                <c:otherwise>
                                                                    <tr>
                                                                        <td colspan="7"
                                                                            class="text-center text-muted py-4">Chưa có
                                                                            dữ liệu người dùng trong hệ thống.</td>
                                                                    </tr>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </tbody>
                                                    </table>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- 🏆 Two Columns: Top Selling & Low Stock Alerts -->
                                <div class="row g-4 mb-4">
                                    <!-- Top Products -->
                                    <div class="col-xl-7 col-md-12">
                                        <div class="card border-0 v35-glass-card h-100">
                                            <div class="card-header d-flex align-items-center justify-content-between">
                                                <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                    <i class="bi bi-trophy-fill text-warning me-2"></i>Top Sản Phẩm Bán
                                                    Chạy Trong Kỳ
                                                </h6>
                                                <a href="${pageContext.request.contextPath}/admin/products"
                                                    class="v35-btn-glass py-1 px-3" style="font-size:0.78rem;">Xem tất
                                                    cả</a>
                                            </div>
                                            <div class="card-body p-0">
                                                <div class="table-responsive">
                                                    <table class="table align-middle mb-0 v35-table"
                                                        style="min-width: 480px;">
                                                        <thead>
                                                            <tr>
                                                                <th style="width:60px;" class="text-center text-nowrap">Hạng</th>
                                                                <th>Sản Phẩm</th>
                                                                <th class="text-center text-nowrap"
                                                                    style="width: 110px;">Đã Bán</th>
                                                                <th class="text-end text-nowrap" style="width: 150px;">
                                                                    Tổng Doanh Thu</th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <c:choose>
                                                                <c:when test="${not empty topProducts}">
                                                                    <c:forEach var="p" items="${topProducts}"
                                                                        varStatus="loop">
                                                                        <tr>
                                                                            <td class="text-nowrap">
                                                                                <c:choose>
                                                                                    <c:when test="${loop.index == 0}">
                                                                                        <span
                                                                                            class="rank-badge rank-badge-1st"
                                                                                            title="Hạng 1 Doanh Thu">1</span>
                                                                                    </c:when>
                                                                                    <c:when test="${loop.index == 1}">
                                                                                        <span
                                                                                            class="rank-badge rank-badge-2nd"
                                                                                            title="Hạng 2 Doanh Thu">2</span>
                                                                                    </c:when>
                                                                                    <c:when test="${loop.index == 2}">
                                                                                        <span
                                                                                            class="rank-badge rank-badge-3rd"
                                                                                            title="Hạng 3 Doanh Thu">3</span>
                                                                                    </c:when>
                                                                                    <c:otherwise><span
                                                                                            class="rank-badge rank-badge-other">${loop.index
                                                                                            + 1}</span></c:otherwise>
                                                                                </c:choose>
                                                                            </td>
                                                                            <td>
                                                                                <div class="fw-semibold text-dark mb-0"
                                                                                    style="max-width:320px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;"
                                                                                    title="${fn:escapeXml(p.TenSanPham)}">
                                                                                    <c:out value="${p.TenSanPham}" />
                                                                                </div>
                                                                                <small class="text-muted font-mono">Mã:
                                                                                    #${p.MaSanPham}</small>
                                                                            </td>
                                                                            <td class="text-center text-nowrap">
                                                                                <span
                                                                                    class="badge rounded-pill px-3 py-1.5 font-mono"
                                                                                    style="background:#ecfdf5;color:#047857;border:1px solid rgba(16,185,129,0.25);font-size:0.8rem;font-weight:700;">${p.TongBan}
                                                                                    SP</span>
                                                                            </td>
                                                                            <td class="text-end fw-bold font-mono text-nowrap"
                                                                                style="color:#059669; font-size: 0.92rem;">
                                                                                <fmt:formatNumber value="${p.DoanhThu}"
                                                                                    type="number"
                                                                                    maxFractionDigits="0" />&nbsp;đồng
                                                                            </td>
                                                                        </tr>
                                                                    </c:forEach>
                                                                </c:when>
                                                                <c:otherwise>
                                                                    <tr>
                                                                        <td colspan="4"
                                                                            class="text-center text-muted py-5">
                                                                            <i
                                                                                class="bi bi-inbox fs-2 d-block mb-2 text-success opacity-50"></i>Chưa
                                                                            có sản phẩm nào hoàn thành đơn trong kỳ này.
                                                                        </td>
                                                                    </tr>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </tbody>
                                                    </table>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Low Stock Products -->
                                    <div class="col-xl-5 col-md-12">
                                        <div class="card border-0 v35-glass-card h-100">
                                            <div class="card-header d-flex align-items-center justify-content-between">
                                                <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                    <i class="bi bi-exclamation-octagon-fill text-danger me-2"></i>Cảnh
                                                    Báo Tồn Kho Thấp (&le; 10)
                                                </h6>
                                                <a href="${pageContext.request.contextPath}/admin/inventory"
                                                    class="btn btn-sm btn-outline-danger rounded-pill px-3 fw-semibold"
                                                    style="font-size:0.78rem;">Nhập hàng</a>
                                            </div>
                                            <div class="card-body p-0">
                                                <div class="table-responsive">
                                                    <table class="table align-middle mb-0 v35-table"
                                                        style="min-width: 420px;">
                                                        <thead>
                                                            <tr>
                                                                <th class="text-center font-mono" style="width: 80px;">Mã</th>
                                                                <th>Tên Sản Phẩm</th>
                                                                <th class="text-center text-nowrap" style="width: 120px;">Tồn Kho</th>
                                                                <th class="text-center text-nowrap" style="width: 140px;">Thao Tác</th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <c:choose>
                                                                <c:when test="${not empty lowStockProducts}">
                                                                    <c:forEach var="lp" items="${lowStockProducts}">
                                                                        <tr>
                                                                            <td class="text-center font-mono text-muted">
                                                                                #${lp.MaSanPham}
                                                                            </td>
                                                                            <td>
                                                                                <div class="fw-semibold text-dark mb-0"
                                                                                    style="max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;"
                                                                                    title="${fn:escapeXml(lp.TenSanPham)}">
                                                                                    <c:out value="${lp.TenSanPham}" />
                                                                                </div>
                                                                                <small class="text-muted">
                                                                                    <c:out value="${lp.ThuongHieu}" />
                                                                                </small>
                                                                            </td>
                                                                            <td class="text-center text-nowrap">
                                                                                <c:choose>
                                                                                    <c:when test="${lp.SoLuongTon == 0}">
                                                                                        <span class="badge bg-danger rounded-pill px-2.5 py-1 font-mono">Hết hàng (0)</span>
                                                                                    </c:when>
                                                                                    <c:otherwise>
                                                                                        <span class="badge rounded-pill px-2.5 py-1 font-mono"
                                                                                            style="background:#fef3c7;color:#b45309;border:1px solid #fde68a;">Còn ${lp.SoLuongTon}</span>
                                                                                    </c:otherwise>
                                                                                </c:choose>
                                                                            </td>
                                                                            <td class="text-center text-nowrap">
                                                                                <a href="${pageContext.request.contextPath}/admin/inventory"
                                                                                    class="v35-btn-glass py-1 px-3 text-nowrap" style="font-size: 0.75rem;">
                                                                                    <i class="bi bi-boxes me-1"></i>Kiểm Tra Kho
                                                                                </a>
                                                                            </td>
                                                                        </tr>
                                                                    </c:forEach>
                                                                </c:when>
                                                                <c:otherwise>
                                                                    <tr>
                                                                        <td colspan="4" class="text-center text-muted py-5">
                                                                            <i class="bi bi-check2-all fs-2 d-block mb-2 text-success"></i>Tất cả sản phẩm đều đủ tồn kho an toàn!
                                                                        </td>
                                                                    </tr>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </tbody>
                                                    </table>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- 🕒 Recent Orders Table Full Width V1 -->
                                <div class="card border-0 v35-glass-card mb-4">
                                    <div class="card-header d-flex align-items-center justify-content-between p-3.5 px-4">
                                        <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                            <i class="bi bi-clock-history text-success me-2"></i>Đơn Hàng Gần Đây Cần Xử Lý
                                        </h6>
                                        <a href="${pageContext.request.contextPath}/admin/orders"
                                            class="v35-btn-glass py-1 px-3" style="font-size:0.78rem;">
                                            Quản lý toàn bộ đơn <i class="bi bi-arrow-right ms-1"></i>
                                        </a>
                                    </div>
                                    <div class="card-body p-0">
                                        <div class="table-responsive">
                                            <table class="table align-middle mb-0 v35-table">
                                                <thead>
                                                    <tr>
                                                        <th class="text-center font-mono" style="width: 100px;">Mã Đơn</th>
                                                        <th class="text-center">Khách Hàng</th>
                                                        <th class="text-center">Ngày Đặt</th>
                                                        <th class="text-center">Tổng Tiền</th>
                                                        <th class="text-center">Trạng Thái</th>
                                                        <th class="text-center" style="width: 120px;">Chi Tiết</th>
                                                    </tr>
                                                </thead>
                                                <tbody>
                                                    <c:choose>
                                                        <c:when test="${not empty recentOrders}">
                                                            <c:forEach var="ro" items="${recentOrders}">
                                                                <tr>
                                                                    <td class="text-center font-mono fw-bold text-primary">
                                                                        #${ro.MaDonHang}
                                                                    </td>
                                                                    <td class="text-center">
                                                                        <c:set var="custAvatar" value="" />
                                                                        <c:choose>
                                                                            <c:when test="${not empty ro.HinhAnh}">
                                                                                <c:set var="custAvatar" value="${fn:startsWith(ro.HinhAnh, 'http') ? ro.HinhAnh : pageContext.request.contextPath.concat('/').concat(ro.HinhAnh)}" />
                                                                            </c:when>
                                                                            <c:when test="${not empty ro.MaNguoiDung and not empty ro.Username}">
                                                                                <c:set var="custAvatar" value="${pageContext.request.contextPath}/assets/img/profile/${ro.MaNguoiDung}_${ro.Username}.jpg" />
                                                                            </c:when>
                                                                        </c:choose>
                                                                        <c:set var="custFallback" value="https://ui-avatars.com/api/?name=${fn:escapeXml(not empty ro.KhachHang ? ro.KhachHang : 'Khach')}&background=059669&color=fff&bold=true" />
                                                                        <div class="d-flex align-items-center justify-content-center gap-2.5">
                                                                            <div class="avatar-circle rounded-circle overflow-hidden flex-shrink-0 shadow-sm" style="width: 32px; height: 32px; min-width: 32px; min-height: 32px; border: 1.5px solid rgba(16, 185, 129, 0.4);">
                                                                                <img src="${not empty custAvatar ? custAvatar : custFallback}"
                                                                                     class="rounded-circle"
                                                                                     style="width: 100% !important; height: 100% !important; object-fit: cover !important;"
                                                                                     alt="avatar"
                                                                                     onerror="this.onerror=null;this.src='${custFallback}';">
                                                                            </div>
                                                                            <div class="text-start">
                                                                                <div class="fw-bold text-dark">
                                                                                    <c:out value="${not empty ro.KhachHang ? ro.KhachHang : (not empty ro.HoTen ? ro.HoTen : 'Khách vãng lai')}" />
                                                                                </div>
                                                                                <small class="text-muted font-mono">
                                                                                    <c:out value="${not empty ro.SoDienThoai ? ro.SoDienThoai : '--'}" />
                                                                                </small>
                                                                            </div>
                                                                        </div>
                                                                    </td>
                                                                    <td class="text-center">
                                                                        <span class="small font-mono text-muted">
                                                                            <c:choose>
                                                                                <c:when test="${not empty ro.NgayDat}">
                                                                                    <c:catch var="fmtErr">
                                                                                        <fmt:formatDate value="${ro.NgayDat}" pattern="dd/MM/yyyy HH:mm" />
                                                                                    </c:catch>
                                                                                    <c:if test="${not empty fmtErr}">
                                                                                        <c:out value="${ro.NgayDat}" />
                                                                                    </c:if>
                                                                                </c:when>
                                                                                <c:otherwise>--</c:otherwise>
                                                                            </c:choose>
                                                                        </span>
                                                                    </td>
                                                                    <td class="text-center font-mono fw-bold text-success text-nowrap">
                                                                        <fmt:formatNumber value="${ro.TongTien}" type="number" maxFractionDigits="0" />&nbsp;đồng
                                                                    </td>
                                                                    <td class="text-center">
                                                                        <c:set var="roStatus" value="${not empty ro.TrangThaiDonHang ? ro.TrangThaiDonHang : ro.TrangThai}" />
                                                                        <span class="badge rounded-pill ${roStatus == 'Đã giao' || roStatus == 'Hoàn thành' ? 'bg-success text-white' : (roStatus == 'Đã hủy' ? 'bg-danger text-white' : 'bg-warning text-dark')} px-2.5 py-1">
                                                                            <c:out value="${not empty roStatus ? roStatus : 'Chờ xử lý'}" />
                                                                        </span>
                                                                    </td>
                                                                    <td class="text-center">
                                                                        <a href="${pageContext.request.contextPath}/admin/orders?action=viewDetail&amp;id=${ro.MaDonHang}"
                                                                            class="v35-btn-glass py-1 px-3 text-nowrap" style="font-size: 0.75rem;">
                                                                            Xem <i class="bi bi-eye ms-1"></i>
                                                                        </a>
                                                                    </td>
                                                                </tr>
                                                            </c:forEach>
                                                        </c:when>
                                                        <c:otherwise>
                                                            <tr>
                                                                <td colspan="6" class="text-center text-muted py-4">Chưa có đơn hàng nào cần xử lý</td>
                                                            </tr>
                                                        </c:otherwise>
                                                    </c:choose>
                                                </tbody>
                                            </table>
                                        </div>
                                    </div>
                                </div>

                                <!-- 💳 Bottom Row: Payment Methods, Coupons & Invoices -->
                                <div class="row g-4 mb-4">
                                    <!-- Payment Methods -->
                                    <div class="col-xl-6 col-md-12">
                                        <div class="card border-0 v35-glass-card h-100">
                                            <div class="card-header d-flex align-items-center justify-content-between">
                                                <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                    <i
                                                        class="bi bi-credit-card-2-front-fill text-success me-2"></i>Thống
                                                    Kê Phương Thức Thanh Toán
                                                </h6>
                                                <a href="${pageContext.request.contextPath}/admin/payments"
                                                    class="v35-btn-glass py-1 px-3" style="font-size:0.75rem;">Chi
                                                    tiết</a>
                                            </div>
                                            <div class="card-body p-0">
                                                <div class="table-responsive">
                                                    <table class="table align-middle mb-0 v35-table"
                                                        style="min-width: 450px;">
                                                        <thead>
                                                            <tr>
                                                                <th>Phương Thức</th>
                                                                <th class="text-center text-nowrap"
                                                                    style="width: 90px;">Số Đơn</th>
                                                                <th class="text-center text-nowrap"
                                                                    style="width: 90px;">Đã Thu</th>
                                                                <th class="text-end text-nowrap" style="width: 140px;">
                                                                    Tổng Giá Trị</th>
                                                            </tr>
                                                        </thead>
                                                        <tbody>
                                                            <c:choose>
                                                                <c:when test="${not empty paymentStats}">
                                                                    <c:forEach var="pay" items="${paymentStats}">
                                                                        <tr>
                                                                            <td
                                                                                class="fw-semibold text-dark text-nowrap">
                                                                                <i
                                                                                    class="bi bi-wallet2 me-2 text-success"></i>
                                                                                <c:out value="${pay.PhuongThuc}" />
                                                                            </td>
                                                                            <td
                                                                                class="text-center font-mono text-nowrap">
                                                                                ${pay.SoDon}</td>
                                                                            <td class="text-center text-nowrap">
                                                                                <span
                                                                                    class="badge rounded-pill px-2.5 font-mono"
                                                                                    style="background:#ecfdf5;color:#047857;border:1px solid rgba(16,185,129,0.25);">${pay.SoDonDaThanhToan}</span>
                                                                            </td>
                                                                            <td class="text-end fw-bold font-mono text-nowrap"
                                                                                style="color: #064e3b;">
                                                                                <fmt:formatNumber
                                                                                    value="${pay.TongGiaTri}"
                                                                                    type="number"
                                                                                    maxFractionDigits="0" />&nbsp;đồng
                                                                            </td>
                                                                        </tr>
                                                                    </c:forEach>
                                                                </c:when>
                                                                <c:otherwise>
                                                                    <tr>
                                                                        <td colspan="4"
                                                                            class="text-center text-muted py-4">Chưa có
                                                                            dữ liệu thanh toán trong kỳ</td>
                                                                    </tr>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </tbody>
                                                    </table>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Coupon & Invoice Summary -->
                                    <div class="col-xl-6 col-md-12">
                                        <div class="card border-0 v35-glass-card h-100">
                                            <div class="card-header d-flex align-items-center justify-content-between">
                                                <h6 class="mb-0 fw-bold" style="color: #064e3b;">
                                                    <i class="bi bi-receipt-cutoff text-success me-2"></i>Thống Kê
                                                    Khuyến Mãi &amp; Hóa Đơn Điện Tử
                                                </h6>
                                                <a href="${pageContext.request.contextPath}/admin/invoices"
                                                    class="v35-btn-glass py-1 px-3" style="font-size:0.75rem;">Hóa
                                                    đơn</a>
                                            </div>
                                            <div class="card-body p-4">
                                                <div class="row g-3">
                                                    <!-- Coupon stat -->
                                                    <div class="col-md-6">
                                                        <div class="v35-soft-pill-card h-100">
                                                            <div class="d-flex align-items-center gap-2 mb-2">
                                                                <i
                                                                    class="bi bi-ticket-perforated-fill text-success fs-5"></i>
                                                                <span class="fw-bold small text-uppercase"
                                                                    style="color:#065f46;letter-spacing:0.6px;">Mã Giảm
                                                                    Giá</span>
                                                            </div>
                                                            <div class="h5 fw-bold mb-1 font-mono"
                                                                style="color:#064e3b;">${empty couponStats.SoDonCoCoupon
                                                                ? 0 : couponStats.SoDonCoCoupon} đơn áp dụng</div>
                                                            <div class="text-muted small mb-2">${empty
                                                                couponStats.SoMaDaDung ? 0 : couponStats.SoMaDaDung} mã
                                                                khác nhau</div>
                                                            <div class="small fw-bold font-mono" style="color:#d97706;">
                                                                Tiết kiệm KH:
                                                                <fmt:formatNumber
                                                                    value="${empty couponStats.TongTienGiam ? 0 : couponStats.TongTienGiam}"
                                                                    type="number" maxFractionDigits="0" /> đồng
                                                            </div>
                                                        </div>
                                                    </div>

                                                    <!-- Invoice stat -->
                                                    <div class="col-md-6">
                                                        <div class="v35-soft-pill-card h-100">
                                                            <div class="d-flex align-items-center gap-2 mb-2">
                                                                <i
                                                                    class="bi bi-file-earmark-text-fill text-success fs-5"></i>
                                                                <span class="fw-bold small text-uppercase"
                                                                    style="color:#065f46;letter-spacing:0.6px;">Hóa Đơn
                                                                    Bán Hàng</span>
                                                            </div>
                                                            <div class="h5 fw-bold mb-1 font-mono"
                                                                style="color:#064e3b;">${empty invoiceStats.TongHoaDon ?
                                                                0 : invoiceStats.TongHoaDon} hóa đơn</div>
                                                            <div class="text-muted small mb-2">Phát hành: ${empty
                                                                invoiceStats.DaPhatHanh ? 0 : invoiceStats.DaPhatHanh} |
                                                                Hủy: ${empty invoiceStats.DaHuy ? 0 :
                                                                invoiceStats.DaHuy}</div>
                                                            <div class="text-success small fw-bold font-mono">
                                                                Tổng tiền HĐ:
                                                                <fmt:formatNumber
                                                                    value="${empty invoiceStats.TongGiaTriHoaDon ? 0 : invoiceStats.TongGiaTriHoaDon}"
                                                                    type="number" maxFractionDigits="0" /> đồng
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                                <jsp:include page="/views/layout/admin_workspace_hub.jsp">
                                    <jsp:param name="themeVariant" value="v1" />
                                </jsp:include>
                            </main>
                            <jsp:include page="/views/layout/footer_v1.jsp" />
                        </div>
                    </div>

                    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
                        crossorigin="anonymous"></script>
                    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"
                        crossorigin="anonymous"></script>

                    <script>
                        (function () {
                            'use strict';

                            // ── Safe Data Extraction from Server ──
                            var _statChoXacNhan = parseInt('<c:out value="${empty stats.DonChoXacNhan ? 0 : stats.DonChoXacNhan}"/>') || 0;
                            var _statDangXuLy = parseInt('<c:out value="${empty stats.DonDangXuLy ? 0 : stats.DonDangXuLy}"/>') || 0;
                            var _statDangGiao = parseInt('<c:out value="${empty stats.DonDangGiao ? 0 : stats.DonDangGiao}"/>') || 0;
                            var _statHoanThanh = parseInt('<c:out value="${empty stats.DonHoanThanh ? 0 : stats.DonHoanThanh}"/>') || 0;
                            var _statDaHuy = parseInt('<c:out value="${empty stats.DonDaHuy ? 0 : stats.DonDaHuy}"/>') || 0;

                            var _revenueLabels = [];
                            var _revenueValues = [];

                            <c:forEach var="row" items="${revenueOverTime}">
                                _revenueLabels.push('<c:out value="${row.ThoiGian}" />');
                                _revenueValues.push(parseFloat('<c:out value="${row.DoanhThu}" />') || 0);
                            </c:forEach>

                            // ── 1. Interactive Sales Analytics Chart (Area Gradient <-> Bar Toggle) ──
                            var ctxR = document.getElementById('revenueChart');
                            var revenueChartInstance = null;

                            function buildRevenueChart(mode) {
                                if (!ctxR || _revenueLabels.length === 0) return;
                                if (revenueChartInstance) {
                                    revenueChartInstance.destroy();
                                }
                                var ctx2d = ctxR.getContext('2d');
                                var gradientFill = ctx2d.createLinearGradient(0, 0, 0, 300);
                                gradientFill.addColorStop(0, 'rgba(16, 185, 129, 0.34)');
                                gradientFill.addColorStop(0.65, 'rgba(52, 211, 153, 0.10)');
                                gradientFill.addColorStop(1, 'rgba(255, 255, 255, 0.0)');

                                var isArea = mode === 'area';
                                revenueChartInstance = new Chart(ctx2d, {
                                    type: isArea ? 'line' : 'bar',
                                    data: {
                                        labels: _revenueLabels,
                                        datasets: [{
                                            label: 'Doanh thu',
                                            data: _revenueValues,
                                            fill: isArea,
                                            tension: isArea ? 0.38 : 0,
                                            backgroundColor: isArea ? gradientFill : 'rgba(5, 150, 105, 0.78)',
                                            hoverBackgroundColor: '#059669',
                                            borderColor: '#059669',
                                            borderWidth: isArea ? 3 : 0,
                                            borderRadius: isArea ? 0 : 10,
                                            borderSkipped: false,
                                            pointBackgroundColor: '#ffffff',
                                            pointBorderColor: '#059669',
                                            pointBorderWidth: 2.5,
                                            pointRadius: isArea ? 4.5 : 0,
                                            pointHoverRadius: isArea ? 7 : 0,
                                            pointHoverBackgroundColor: '#10b981'
                                        }]
                                    },
                                    options: {
                                        responsive: true,
                                        maintainAspectRatio: false,
                                        interaction: { mode: 'index', intersect: false },
                                        scales: {
                                            x: {
                                                grid: { display: false },
                                                ticks: { color: '#475569', font: { size: 11, weight: 600 } }
                                            },
                                            y: {
                                                beginAtZero: true,
                                                grid: { color: 'rgba(16, 185, 129, 0.08)' },
                                                ticks: {
                                                    color: '#64748b',
                                                    font: { size: 11, weight: 600 },
                                                    callback: function (v) {
                                                        return v >= 1e6 ? (v / 1e6).toFixed(1) + 'M' : v >= 1e3 ? (v / 1e3).toFixed(0) + 'K' : v;
                                                    }
                                                }
                                            }
                                        },
                                        plugins: {
                                            legend: { display: false },
                                            tooltip: {
                                                backgroundColor: 'rgba(255, 255, 255, 0.96)',
                                                titleColor: '#064e3b',
                                                bodyColor: '#0f172a',
                                                borderColor: 'rgba(16, 185, 129, 0.35)',
                                                borderWidth: 1,
                                                padding: 12,
                                                cornerRadius: 12,
                                                callbacks: {
                                                    label: function (c) {
                                                        return ' Doanh thu: ' + Number(c.parsed.y).toLocaleString('vi-VN') + ' đồng';
                                                    }
                                                }
                                            }
                                        }
                                    }
                                });
                            }

                            buildRevenueChart('area');

                            var chartTabs = document.querySelectorAll('.v35-chart-tab');
                            chartTabs.forEach(function (btn) {
                                btn.addEventListener('click', function () {
                                    chartTabs.forEach(function (b) { b.classList.remove('active'); });
                                    btn.classList.add('active');
                                    buildRevenueChart(btn.getAttribute('data-chart-mode') || 'area');
                                });
                            });

                            // ── 2. Order Status Doughnut Chart ──
                            var ctxD = document.getElementById('orderStatusChart');
                            if (ctxD && (_statChoXacNhan + _statDangXuLy + _statDangGiao + _statHoanThanh + _statDaHuy) > 0) {
                                new Chart(ctxD.getContext('2d'), {
                                    type: 'doughnut',
                                    data: {
                                        labels: ['Chờ xác nhận', 'Đang xử lý', 'Đang giao', 'Hoàn thành', 'Đã hủy'],
                                        datasets: [{
                                            data: [_statChoXacNhan, _statDangXuLy, _statDangGiao, _statHoanThanh, _statDaHuy],
                                            backgroundColor: ['#f59e0b', '#06b6d4', '#14b8a6', '#059669', '#f43f5e'],
                                            borderColor: '#ffffff',
                                            borderWidth: 3,
                                            hoverOffset: 8
                                        }]
                                    },
                                    options: {
                                        responsive: true,
                                        maintainAspectRatio: false,
                                        cutout: '70%',
                                        plugins: {
                                            legend: {
                                                position: 'bottom',
                                                labels: {
                                                    padding: 14,
                                                    usePointStyle: true,
                                                    pointStyle: 'circle',
                                                    color: '#334155',
                                                    font: { size: 12, weight: 600 }
                                                }
                                            },
                                            tooltip: {
                                                backgroundColor: 'rgba(255, 255, 255, 0.96)',
                                                titleColor: '#064e3b',
                                                bodyColor: '#0f172a',
                                                borderColor: 'rgba(16, 185, 129, 0.35)',
                                                borderWidth: 1,
                                                padding: 10,
                                                cornerRadius: 10
                                            }
                                        }
                                    }
                                });
                            }

                            // ── 0. Apply Dynamic Progress Bar Widths Safely (Zero Inline CSS EL Lint Issues) ──
                            document.querySelectorAll('.v35-mini-progress-bar[data-progress]').forEach(function (bar) {
                                var rawPct = parseFloat(bar.getAttribute('data-progress')) || 0;
                                var clampedPct = Math.max(0, Math.min(100, rawPct));
                                bar.style.width = clampedPct + '%';
                            });

                            // ── 3. Live Customer Search Filter inside Dashboard V35 ──
                            var userSearchInput = document.getElementById('v35UserSearch');
                            if (userSearchInput) {
                                userSearchInput.addEventListener('input', function () {
                                    var q = this.value.trim().toLowerCase();
                                    var rows = document.querySelectorAll('#v35CustomerTable tbody tr.v35-user-row');
                                    rows.forEach(function (row) {
                                        var text = row.textContent.toLowerCase();
                                        row.style.display = (!q || text.indexOf(q) !== -1) ? '' : 'none';
                                    });
                                });
                            }
                        })();
                    </script>
                    <script src="${pageContext.request.contextPath}/Javascript/admin/admin-workspace.js?v=20261202" defer></script>
                </body>

                </html>