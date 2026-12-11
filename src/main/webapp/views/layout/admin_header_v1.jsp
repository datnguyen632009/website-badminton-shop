<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
            <%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
                <c:if test="${empty adminUnreadCount}">
                    <c:set var="adminUnreadCount" value="0" scope="request" />
                </c:if>

                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css?v=20261118_v35_fix2">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/modern-experience.css">
                <link rel="stylesheet"
                    href="${pageContext.request.contextPath}/assets/css/fullscreen-responsive-2026.css">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/admin-v1-v35-unified.css?v=20261118_v35_all2">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/ux-polish-2026.css">
                <style id="admin-global-fullscreen-engine">
                    html,
                    body {
                        margin: 0 !important;
                        padding: 0 !important;
                        overflow-x: hidden !important;
                        max-width: 100vw !important;
                        width: 100% !important;
                        background: #f4fbf7 !important;
                    }

                    .admin-shell {
                        display: flex !important;
                        flex-direction: row !important;
                        align-items: stretch !important;
                        width: 100% !important;
                        max-width: 100vw !important;
                        min-height: 100vh !important;
                        background: #f4fbf7 !important;
                        position: relative !important;
                        margin: 0 !important;
                        padding: 0 !important;
                    }

                    @media (min-width: 992px) {
                        .admin-sidebar {
                            position: sticky !important;
                            top: 0 !important;
                            bottom: 0 !important;
                            left: 0 !important;
                            width: 260px !important;
                            min-width: 260px !important;
                            max-width: 260px !important;
                            flex: 0 0 260px !important;
                            height: 100vh !important;
                            max-height: 100vh !important;
                            overflow-y: auto !important;
                            overflow-x: hidden !important;
                            overscroll-behavior: contain !important;
                            overscroll-behavior-y: contain !important;
                            z-index: 1030 !important;
                            padding: 0 !important;
                            margin: 0 !important;
                            border-right: 1px solid rgba(16, 185, 129, 0.18) !important;
                            box-shadow: 4px 0 26px -6px rgba(5, 150, 105, 0.12) !important;
                            background: linear-gradient(180deg, rgba(255, 255, 255, 0.96) 0%, rgba(244, 252, 248, 0.98) 60%, rgba(236, 253, 245, 0.99) 100%) !important;
                            backdrop-filter: blur(20px) saturate(160%) !important;
                            -webkit-backdrop-filter: blur(20px) saturate(160%) !important;
                            display: flex !important;
                            flex-direction: column !important;
                            scrollbar-width: thin !important;
                            scrollbar-color: rgba(16, 185, 129, 0.35) transparent !important;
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
                            margin-left: 0 !important;
                            width: calc(100% - 260px) !important;
                            max-width: calc(100% - 260px) !important;
                            min-width: 0 !important;
                            height: 100vh !important;
                            max-height: 100vh !important;
                            overflow-y: auto !important;
                            overflow-x: hidden !important;
                            overscroll-behavior: contain !important;
                            overscroll-behavior-y: contain !important;
                            display: flex !important;
                            flex-direction: column !important;
                            background: linear-gradient(180deg, #f6fcf9 0%, #ffffff 55%, #f2fbf6 100%) !important;
                            flex: 1 1 calc(100% - 260px) !important;
                            margin-top: 0 !important;
                            margin-right: 0 !important;
                            margin-bottom: 0 !important;
                            padding: 0 !important;
                            box-sizing: border-box !important;
                            scroll-behavior: smooth !important;
                            scrollbar-width: thin !important;
                            scrollbar-color: rgba(16, 185, 129, 0.4) rgba(236, 253, 245, 0.8) !important;
                        }

                        .navbar-admin-vip {
                            position: sticky !important;
                            top: 0 !important;
                            z-index: 1025 !important;
                            background: rgba(255, 255, 255, 0.86) !important;
                            backdrop-filter: blur(18px) saturate(160%) !important;
                            -webkit-backdrop-filter: blur(18px) saturate(160%) !important;
                            border-bottom: 1px solid rgba(16, 185, 129, 0.16) !important;
                        }
                    }

                    @media (max-width: 991.98px) {
                        .admin-sidebar {
                            position: fixed !important;
                            left: -280px !important;
                            top: 0 !important;
                            bottom: 0 !important;
                            width: 260px !important;
                            height: 100vh !important;
                            overflow-y: auto !important;
                            overflow-x: hidden !important;
                            z-index: 1060 !important;
                            transition: left 0.3s ease !important;
                            padding: 0 !important;
                            margin: 0 !important;
                            box-shadow: 8px 0 30px rgba(0, 0, 0, 0.45) !important;
                        }

                        .admin-sidebar.show {
                            left: 0 !important;
                        }

                        .admin-main-wrap {
                            margin-left: 0 !important;
                            width: 100% !important;
                            max-width: 100% !important;
                            min-width: 0 !important;
                            display: flex !important;
                            flex-direction: column !important;
                            min-height: 100vh !important;
                            background: #f8fafc !important;
                            overflow-x: clip !important;
                            margin: 0 !important;
                            padding: 0 !important;
                        }
                    }

                    .admin-main-content {
                        flex: 1 0 auto !important;
                        width: 100% !important;
                        min-width: 0 !important;
                        padding: 1.5rem 2rem !important;
                        box-sizing: border-box !important;
                    }

                    @media (max-width: 767.98px) {
                        .admin-main-content {
                            padding: 1rem !important;
                        }
                    }

                    .admin-main-wrap>.bs-footer {
                        margin-top: auto !important;
                        width: 100% !important;
                        min-width: 0 !important;
                        display: block !important;
                    }

                    .container,
                    .container-fluid,
                    .container-sm,
                    .container-md,
                    .container-lg,
                    .container-xl,
                    .container-xxl,
                    [class*="container"]:not(.modal-dialog):not(.modal-content):not(.dropdown-menu):not(.tooltip):not(.popover) {
                        width: 100% !important;
                        max-width: 100% !important;
                        box-sizing: border-box !important;
                    }

                    /* ========================================================
       VIP ADMIN HEADER & CONTROLS LUXURY UPGRADE
       ======================================================== */
                    .navbar-admin-vip {
                        background: rgba(255, 255, 255, 0.95) !important;
                        backdrop-filter: blur(16px) !important;
                        -webkit-backdrop-filter: blur(16px) !important;
                        border-bottom: 1px solid rgba(226, 232, 240, 0.9) !important;
                        box-shadow: 0 4px 20px -5px rgba(15, 23, 42, 0.08) !important;
                    }

                    .version-switcher-capsule {
                        display: inline-flex !important;
                        align-items: center !important;
                        background: #0f172a !important;
                        border: 1.5px solid rgba(16, 185, 129, 0.4) !important;
                        border-radius: 9999px !important;
                        padding: 3px 5px !important;
                        gap: 3px !important;
                        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25) !important;
                    }

                    .version-switcher-capsule a.capsule-btn {
                        display: inline-flex !important;
                        align-items: center !important;
                        gap: 6px !important;
                        padding: 0.35rem 0.95rem !important;
                        border-radius: 9999px !important;
                        font-size: 0.76rem !important;
                        font-weight: 700 !important;
                        letter-spacing: 0.3px !important;
                        text-decoration: none !important;
                        color: #94a3b8 !important;
                        background: transparent !important;
                        border: none !important;
                        transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1) !important;
                    }

                    .version-switcher-capsule a.capsule-btn:hover {
                        color: #ffffff !important;
                        background: rgba(255, 255, 255, 0.12) !important;
                        text-decoration: none !important;
                    }

                    .version-switcher-capsule a.capsule-btn.active {
                        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
                        color: #ffffff !important;
                        font-weight: 800 !important;
                        box-shadow: 0 2px 10px rgba(16, 185, 129, 0.5) !important;
                        text-decoration: none !important;
                    }

                    .admin-bell-btn {
                        position: relative !important;
                        display: inline-flex !important;
                        align-items: center !important;
                        justify-content: center !important;
                        width: 38px !important;
                        height: 38px !important;
                        border-radius: 50% !important;
                        background: #ffffff !important;
                        border: 1px solid #e2e8f0 !important;
                        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05) !important;
                        color: #475569 !important;
                        transition: all 0.2s ease !important;
                        cursor: pointer !important;
                        padding: 0 !important;
                    }

                    .admin-bell-btn:hover {
                        background: #f8fafc !important;
                        border-color: #cbd5e1 !important;
                        transform: translateY(-1px) !important;
                        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08) !important;
                    }

                    .admin-bell-badge {
                        position: absolute !important;
                        top: -4px !important;
                        right: -6px !important;
                        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
                        color: #ffffff !important;
                        font-size: 0.65rem !important;
                        font-weight: 800 !important;
                        padding: 0.2rem 0.45rem !important;
                        border-radius: 9999px !important;
                        border: 2px solid #ffffff !important;
                        box-shadow: 0 2px 8px rgba(220, 38, 38, 0.5) !important;
                        line-height: 1 !important;
                    }
                </style>

                <nav class="navbar navbar-admin-vip border-bottom px-3 px-md-4 py-2.5"
                    style="position: sticky; top:0; z-index:1020;">
                    <div class="d-flex align-items-center gap-3">
                        <button class="btn btn-sm btn-outline-secondary d-inline-block d-lg-none rounded-3"
                            id="sidebarToggle" type="button" aria-label="Toggle Sidebar">
                            <i class="bi bi-list fs-5"></i>
                        </button>
                        <div class="d-flex align-items-center gap-2">
                            <div class="brand-logo-square-badge shadow-sm"
                                style="width:38px;height:38px;min-width:38px;font-size:1.15rem;border-radius:10px;background:linear-gradient(135deg,#059669,#10b981);color:#fff;display:flex;align-items:center;justify-content:center;">
                                <i class="bi bi-lightning-charge-fill"></i>
                            </div>
                            <span class="system-status-beacon"
                                style="display:inline-flex;align-items:center;gap:6px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.3);border-radius:9999px;padding:4px 12px;font-size:0.78rem;color:#065f46;">
                                <span class="system-status-dot"
                                    style="width:8px;height:8px;border-radius:50%;background:#10b981;box-shadow:0 0 8px #10b981;"></span>
                                <span class="fw-bold">VIP ADMIN PANEL &bull; APEX 4.0</span>
                            </span>
                            <span class="text-muted small fw-semibold d-none d-lg-inline">
                                / BadmintonShop <span
                                    class="badge bg-success-subtle text-success border border-success-subtle rounded-pill px-2.5 py-1"
                                    style="font-size:0.68rem;letter-spacing:0.4px;">ENTERPRISE 2026</span>
                            </span>
                        </div>
                    </div>

                    <div class="ms-auto d-flex align-items-center gap-2 gap-md-2.5">
                        <!-- Quick Action Dropdown -->
                        <div class="dropdown d-none d-sm-block">
                            <button
                                class="btn btn-sm btn-light border rounded-pill px-3 py-1.5 shadow-sm text-secondary bg-white fw-semibold d-inline-flex align-items-center gap-1.5"
                                type="button" data-bs-toggle="dropdown" aria-expanded="false"
                                style="font-size: 0.82rem;">
                                <i class="bi bi-plus-circle-fill text-success"></i>
                                <span>Tạo Nhanh</span>
                                <i class="bi bi-chevron-down ms-1" style="font-size: 0.7rem;"></i>
                            </button>
                            <ul class="dropdown-menu dropdown-menu-end dropdown-menu-glass-vip shadow-lg border-0 mt-2"
                                style="min-width: 220px;">
                                <li>
                                    <a class="dropdown-menu-item dropdown-item rounded-3 py-2 d-flex align-items-center gap-2"
                                        href="${pageContext.request.contextPath}/admin/products?action=add">
                                        <i class="bi bi-box-seam text-primary"></i>
                                        <span>Thêm sản phẩm mới</span>
                                    </a>
                                </li>
                                <li>
                                    <a class="dropdown-menu-item dropdown-item rounded-3 py-2 d-flex align-items-center gap-2"
                                        href="${pageContext.request.contextPath}/admin/discounts/add">
                                        <i class="bi bi-ticket-perforated text-warning"></i>
                                        <span>Tạo mã giảm giá</span>
                                    </a>
                                </li>
                                <li>
                                    <a class="dropdown-menu-item dropdown-item rounded-3 py-2 d-flex align-items-center gap-2"
                                        href="${pageContext.request.contextPath}/admin/news?action=add">
                                        <i class="bi bi-newspaper text-info"></i>
                                        <span>Đăng tin tức mới</span>
                                    </a>
                                </li>
                                <li>
                                    <hr class="dropdown-divider my-1">
                                </li>
                                <li>
                                    <a class="dropdown-menu-item dropdown-item rounded-3 py-2 d-flex align-items-center gap-2"
                                        href="${pageContext.request.contextPath}/admin/export?type=revenue">
                                        <i class="bi bi-file-earmark-spreadsheet text-success"></i>
                                        <span>Xuất báo cáo Excel</span>
                                    </a>
                                </li>
                            </ul>
                        </div>

                        <!-- Notification Bell for Admin -->
                        <div class="dropdown">
                            <button class="admin-bell-btn" type="button" data-bs-toggle="dropdown" aria-expanded="false"
                                title="Thông báo hệ thống" data-notif-url="${pageContext.request.contextPath}/notifications?action=unread-count">
                                <i class="bi bi-bell-fill text-warning fs-6"></i>
                                <c:if test="${adminUnreadCount > 0}">
                                    <span class="admin-bell-badge" id="adminNotificationBadge">${adminUnreadCount}</span>
                                </c:if>
                            </button>
                            <div class="dropdown-menu dropdown-menu-end dropdown-menu-glass-vip shadow-lg border-0 mt-2"
                                style="width: 390px; max-height: 490px; overflow-y: auto;">
                                <div
                                    class="px-3.5 py-3 bg-light border-bottom d-flex justify-content-between align-items-center gap-2">
                                    <span class="fw-bold text-dark small"><i
                                            class="bi bi-bell-fill text-warning me-1.5"></i>Thông Báo Hệ Thống</span>
                                    <div class="d-flex align-items-center gap-1.5">
                                        <c:if test="${adminUnreadCount > 0}">
                                            <span class="badge bg-danger rounded-pill">${adminUnreadCount} mới</span>
                                            <form action="${pageContext.request.contextPath}/notifications" method="POST" class="d-inline m-0">
                                                <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                                <input type="hidden" name="action" value="read-all" />
                                                <input type="hidden" name="redirect" value="/admin/dashboard" />
                                                <button type="submit" class="btn btn-link btn-sm p-0 text-decoration-none fw-semibold text-primary" style="font-size: 0.72rem;">Đọc hết</button>
                                            </form>
                                        </c:if>
                                    </div>
                                </div>
                                <div class="p-2">
                                    <c:choose>
                                        <c:when test="${not empty adminNotifications}">
                                            <c:forEach var="notif" items="${adminNotifications}">
                                                <div class="p-2.5 mb-2 rounded-3 border ${notif.daDoc ? 'bg-white' : 'bg-light border-primary-subtle'}"
                                                    style="font-size: 0.82rem;">
                                                    <div class="d-flex justify-content-between align-items-start mb-1">
                                                        <span
                                                            class="badge ${notif.loaiThongBao == 'PAYMENT' ? 'bg-warning text-dark' : (notif.loaiThongBao == 'ORDER' ? 'bg-success text-white' : (notif.loaiThongBao == 'CONTACT' ? 'bg-primary text-white' : 'bg-info text-white'))} rounded-pill"
                                                            style="font-size: 0.65rem;">
                                                            <c:choose>
                                                                <c:when test="${notif.loaiThongBao == 'PAYMENT'}">Xác nhận thanh toán</c:when>
                                                                <c:when test="${notif.loaiThongBao == 'ORDER'}">Đơn hàng</c:when>
                                                                <c:when test="${notif.loaiThongBao == 'CONTACT'}">Liên hệ khách</c:when>
                                                                <c:when test="${notif.loaiThongBao == 'STRINGING' || notif.loaiThongBao == 'STRINGING_NEW'}">Đan vợt</c:when>
                                                                <c:when test="${notif.loaiThongBao == 'WARRANTY' || notif.loaiThongBao == 'ADMIN_ALERT'}">Cảnh báo / Bảo hành</c:when>
                                                                <c:otherwise>${fn:escapeXml(notif.loaiThongBao)}</c:otherwise>
                                                            </c:choose>
                                                        </span>
                                                        <small class="text-muted" style="font-size: 0.7rem;">
                                                            <fmt:formatDate value="${notif.ngayTao}"
                                                                pattern="HH:mm dd/MM" />
                                                        </small>
                                                    </div>
                                                    <div class="fw-bold text-dark mb-1" style="font-size: 0.84rem;">
                                                        ${fn:escapeXml(notif.tieuDe)}</div>
                                                    <p class="text-muted mb-2"
                                                        style="font-size: 0.78rem; line-height: 1.45; white-space: normal;">
                                                        ${fn:escapeXml(notif.noiDung)}
                                                    </p>
                                                    <div class="d-flex gap-1.5 align-items-center">
                                                        <c:if test="${not empty notif.lienKet}">
                                                            <c:set var="resolvedAdminNotifLink"
                                                                value="${fn:startsWith(notif.lienKet, '/') and not fn:startsWith(notif.lienKet, pageContext.request.contextPath) ? pageContext.request.contextPath.concat(notif.lienKet) : notif.lienKet}" />
                                                            <a href="${fn:escapeXml(resolvedAdminNotifLink)}"
                                                                class="btn btn-sm btn-primary py-1 px-2.5 rounded-pill fw-semibold flex-grow-1 d-inline-flex align-items-center justify-content-center gap-1"
                                                                style="font-size: 0.74rem;">
                                                                <i class="bi bi-box-arrow-up-right"></i>
                                                                <span>${notif.loaiThongBao == 'PAYMENT' ? 'Duyệt thanh toán' : (notif.loaiThongBao == 'ORDER' ? 'Xem đơn hàng' : 'Kiểm tra ngay')}</span>
                                                            </a>
                                                        </c:if>
                                                        <c:if test="${!notif.daDoc}">
                                                            <form action="${pageContext.request.contextPath}/notifications" method="POST" class="d-inline m-0">
                                                                <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                                                <input type="hidden" name="action" value="read" />
                                                                <input type="hidden" name="id" value="${notif.maThongBao}" />
                                                                <input type="hidden" name="redirect" value="/admin/dashboard" />
                                                                <button type="submit" class="btn btn-sm btn-outline-secondary py-1 px-2 rounded-pill" title="Đánh dấu đã đọc" style="font-size: 0.74rem;">
                                                                    <i class="bi bi-check2"></i>
                                                                </button>
                                                            </form>
                                                        </c:if>
                                                    </div>
                                                </div>
                                            </c:forEach>
                                        </c:when>
                                        <c:otherwise>
                                            <div class="text-center py-4 text-muted">
                                                <i
                                                    class="bi bi-bell-slash fs-3 d-block mb-1 text-secondary opacity-50"></i>
                                                <span class="small">Chưa có thông báo hệ thống nào</span>
                                            </div>
                                        </c:otherwise>
                                    </c:choose>
                                </div>
                                <div class="p-2 bg-light border-top d-flex justify-content-between align-items-center px-3">
                                    <a href="${pageContext.request.contextPath}/admin/notifications"
                                        class="text-decoration-none small fw-bold text-secondary">
                                        Tất cả thông báo
                                    </a>
                                    <a href="${pageContext.request.contextPath}/admin/payments"
                                        class="text-decoration-none small fw-bold text-primary">
                                        Duyệt thanh toán <i class="bi bi-arrow-right ms-1"></i>
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- Admin Version Switcher Capsule -->
                        <div class="version-switcher-capsule me-2">
                            <a href="javascript:void(0)" onclick="localStorage.setItem('smash_theme', 'light'); document.documentElement.setAttribute('data-theme', 'light'); if(document.body) document.body.setAttribute('data-theme', 'light'); window.location.href='${pageContext.request.contextPath}/switch-version?v=v1&redirect=' + encodeURIComponent(window.location.pathname + window.location.search);"
                                class="capsule-btn ${sessionScope.SITE_VERSION != 'v2' ? 'active' : ''}">
                                <i class="bi bi-lightning-charge-fill text-warning"></i> <span>V1 Classic</span>
                            </a>
                            <a href="javascript:void(0)" onclick="localStorage.setItem('smash_theme', 'dark'); document.documentElement.setAttribute('data-theme', 'dark'); if(document.body) document.body.setAttribute('data-theme', 'dark'); window.location.href='${pageContext.request.contextPath}/switch-version?v=v2&redirect=' + encodeURIComponent(window.location.pathname + window.location.search);"
                                class="capsule-btn ${sessionScope.SITE_VERSION == 'v2' ? 'active' : ''}">
                                <i class="bi bi-rocket-takeoff-fill text-info"></i> <span>V2 Cyber</span>
                            </a>
                        </div>

                        <!-- User profile pill VIP PRO -->
                        <div class="d-flex align-items-center gap-2 border bg-white rounded-pill px-3 py-1 shadow-sm"
                            style="border-color: rgba(16, 185, 129, 0.3) !important;">
                            <div class="position-relative d-inline-flex align-items-center">
                                <c:set var="admAvatar" value="" />
                                <c:choose>
                                    <c:when test="${not empty sessionScope.user.hinhAnh}">
                                        <c:set var="admAvatar"
                                            value="${fn:startsWith(sessionScope.user.hinhAnh, 'http') ? sessionScope.user.hinhAnh : pageContext.request.contextPath.concat('/').concat(sessionScope.user.hinhAnh)}" />
                                    </c:when>
                                    <c:when
                                        test="${not empty sessionScope.user.avatarUrl and not fn:endsWith(sessionScope.user.avatarUrl, 'default-avatar.svg')}">
                                        <c:set var="admAvatar"
                                            value="${fn:startsWith(sessionScope.user.avatarUrl, 'http') ? sessionScope.user.avatarUrl : pageContext.request.contextPath.concat('/').concat(sessionScope.user.avatarUrl)}" />
                                    </c:when>
                                    <c:when test="${not empty sessionScope.user.username}">
                                        <c:set var="admAvatar"
                                            value="${pageContext.request.contextPath}/assets/img/profile/${sessionScope.user.maNguoiDung}_${sessionScope.user.username}.jpg" />
                                    </c:when>
                                </c:choose>
                                <c:set var="admFallback"
                                    value="https://ui-avatars.com/api/?name=${fn:escapeXml(sessionScope.user.hoTen)}&background=059669&color=fff&bold=true" />
                                <div class="avatar-circle rounded-circle overflow-hidden shadow-xs"
                                    style="width:26px;height:26px;border:1.5px solid #10b981;">
                                    <img src="${not empty admAvatar ? admAvatar : admFallback}"
                                        class="avatar-img rounded-circle"
                                        style="width: 100% !important; height: 100% !important; object-fit: cover !important; aspect-ratio: 1/1 !important;"
                                        alt="avatar" onerror="this.onerror=null;this.src='${admFallback}';">
                                </div>
                                <span
                                    class="position-absolute bottom-0 end-0 bg-success border border-white rounded-circle"
                                    style="width: 8px; height: 8px;"></span>
                            </div>
                            <div class="d-flex flex-column" style="line-height: 1.1;">
                                <span class="small text-dark fw-bold text-truncate"
                                    style="max-width: 120px; font-size: 0.8rem;">
                                    <c:out
                                        value="${not empty sessionScope.user.hoTen ? sessionScope.user.hoTen : 'Admin'}" />
                                </span>
                                <span class="text-success fw-bold font-monospace"
                                    style="font-size: 0.62rem; letter-spacing: 0.5px;">ADMIN PRO</span>
                            </div>
                        </div>

                        <a href="${pageContext.request.contextPath}/admin/dashboard"
                            class="btn btn-sm btn-light border rounded-pill px-3 py-1 shadow-sm fw-semibold text-secondary bg-white d-none d-md-inline-flex align-items-center"
                            style="font-size:0.82rem;">
                            <i class="bi bi-speedometer2 text-success me-1"></i>Dashboard
                        </a>
                        <a href="${pageContext.request.contextPath}/logout"
                            class="btn btn-sm btn-outline-danger rounded-pill px-3 py-1 shadow-sm fw-semibold d-inline-flex align-items-center"
                            style="font-size:0.82rem;"
                            onclick="return confirm('Bạn có chắc muốn đăng xuất khỏi hệ thống quản trị?');">
                            <i class="bi bi-box-arrow-right me-1"></i><span class="d-none d-sm-inline">Đăng xuất</span>
                        </a>
                    </div>
                </nav>
                <script src="${pageContext.request.contextPath}/Javascript/core/app-error.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/ui/animations.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/ui/modern-experience.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/models.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/storage.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/events.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/ui/render.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/ui/countdown.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/admin/admin.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/admin/admin-analytics.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/admin/admin-product-ops.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/admin/admin-order-ops.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/network-guardian.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/validator.js" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/app-fullstack-engine.js?v=20261118" defer></script>
                <script src="${pageContext.request.contextPath}/Javascript/ui/ux-polish-2026.js" defer></script>
                <script>
                    document.addEventListener('DOMContentLoaded', function () {
                        const toggleBtn = document.getElementById('sidebarToggle');
                        const sidebar = document.querySelector('.admin-sidebar');
                        const backdrop = document.getElementById('sidebarBackdrop');
                        if (toggleBtn && sidebar) {
                            toggleBtn.addEventListener('click', function (e) {
                                e.stopPropagation();
                                sidebar.classList.toggle('show');
                                if (backdrop) backdrop.classList.toggle('show');
                            });
                        }
                        if (backdrop && sidebar) {
                            backdrop.addEventListener('click', function () {
                                sidebar.classList.remove('show');
                                backdrop.classList.remove('show');
                            });
                        }
                    });
                </script>