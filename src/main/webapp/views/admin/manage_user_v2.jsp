<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
            <!DOCTYPE html>
            <html lang="vi">

            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Quản Lý Khách Hàng - Apex Enterprise Admin</title>
                <!-- Bootstrap 5.3.3 CSS -->
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
                <!-- Bootstrap Icons -->
                <link rel="stylesheet"
                    href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
                <!-- Google Fonts Plus Jakarta Sans & Outfit & JetBrains Mono -->
                <link
                    href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Open+Sans:ital,wght@0,300..800;1,300..800&family=Roboto:wght@300;400;500;700;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap"
                    rel="stylesheet">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/admin.css">
                <link rel="stylesheet"
                    href="${pageContext.request.contextPath}/assets/css/admin-modern.css?v=20260923_v5">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css">

                <style>
                    :root {
                        --bs-primary: #059669;
                        --bs-primary-rgb: 5, 150, 105;
                        --primary-gradient: linear-gradient(135deg, #059669 0%, #10b981 100%);
                        --card-glass: rgba(255, 255, 255, 0.98);
                        --border-color: #e2e8f0;
                        --bg-body: #f8fafc;
                    }

                    body {
                        font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                        background-color: var(--bg-body);
                        color: #f8fafc;
                        letter-spacing: -0.01em;
                        -webkit-font-smoothing: antialiased;
                    }

                    .heading-font {
                        font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                    }

                    /* Card Modern Design */
                    .card-apex {
                        border: 1px solid var(--border-color);
                        border-radius: 20px;
                        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.03), 0 0 0 1px rgba(255, 255, 255, 0.8) inset;
                        background: var(--card-glass);
                        backdrop-filter: blur(20px);
                    }

                    /* Stat Cards Apex */
                    .stat-apex {
                        position: relative;
                        overflow: hidden;
                        border-radius: 20px;
                        border: 1px solid var(--border-color);
                        background: rgba(15, 23, 42, 0.9);
                        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.02);
                        transition: all 0.3s ease;
                    }

                    .stat-apex:hover {
                        transform: translateY(-4px);
                        box-shadow: 0 16px 30px -8px rgba(5, 150, 105, 0.15);
                        border-color: rgba(5, 150, 105, 0.3);
                    }

                    .stat-apex::before {
                        content: '';
                        position: absolute;
                        top: 0;
                        left: 0;
                        width: 100%;
                        height: 4px;
                        background: var(--primary-gradient);
                    }

                    /* Input Controls Styling */
                    .form-control,
                    .form-select {
                        border-color: #cbd5e1;
                        padding: 0.75rem 1rem;
                        font-size: 0.875rem;
                        color: #1e293b;
                        background-color: rgba(15, 23, 42, 0.9);
                        border-radius: 12px;
                        transition: all 0.2s ease;
                    }

                    .form-control:focus,
                    .form-select:focus {
                        border-color: var(--bs-primary);
                        box-shadow: 0 0 0 4px rgba(5, 150, 105, 0.12);
                        background-color: rgba(15, 23, 42, 0.9);
                    }

                    /* Container cuộn ngang thông minh, hiển thị đầy đủ thông tin chi tiết */
                    .table-container-apex {
                        width: 100%;
                        overflow-x: auto;
                        -webkit-overflow-scrolling: touch;
                        scrollbar-width: thin;
                        scrollbar-color: #06b6d4 rgba(15, 23, 42, 0.8);
                    }

                    .table-container-apex::-webkit-scrollbar {
                        height: 6px;
                    }

                    .table-container-apex::-webkit-scrollbar-track {
                        background: rgba(15, 23, 42, 0.8);
                    }

                    .table-container-apex::-webkit-scrollbar-thumb {
                        background: #06b6d4;
                        border-radius: 4px;
                    }

                    .table-apex {
                        width: 100%;
                        min-width: 1320px;
                        border-collapse: separate;
                        border-spacing: 0;
                    }

                    .user-address-col {
                        min-width: 320px;
                        width: 350px;
                        max-width: 480px;
                    }

                    .user-address-box {
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        gap: 6px;
                        line-height: 1.4;
                        word-break: break-word;
                        text-align: center;
                        color: #ffffff !important;
                    }

                    .user-address-text {
                        font-size: 0.85rem;
                        color: #ffffff !important;
                        font-weight: 500;
                    }

                    .table-apex th {
                        font-size: 0.75rem;
                        text-transform: uppercase;
                        letter-spacing: 0.06em;
                        font-weight: 700;
                        color: #cbd5e1 !important;
                        background-color: #0b1329 !important;
                        border-bottom: 2px solid rgba(255, 255, 255, 0.12) !important;
                        border-top: 1px solid rgba(255, 255, 255, 0.06) !important;
                        padding: 1rem 0.75rem;
                        white-space: nowrap;
                        text-align: center !important;
                        vertical-align: middle !important;
                    }

                    .table-apex td {
                        font-size: 0.875rem;
                        vertical-align: middle !important;
                        text-align: center !important;
                        padding: 1rem 0.75rem;
                        border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
                        color: #f8fafc !important;
                        font-weight: 500;
                    }

                    .table-hover>tbody>tr {
                        transition: background-color 0.15s ease;
                    }

                    .table-hover>tbody>tr:hover {
                        background-color: rgba(5, 150, 105, 0.04);
                    }

                    /* Nút hành động trực quan, tách bạch rõ ràng */
                    .action-icon-btn {
                        width: 36px;
                        height: 36px;
                        border-radius: 9px;
                        display: inline-flex;
                        align-items: center;
                        justify-content: center;
                        border: 1px solid #cbd5e1;
                        background: rgba(15, 23, 42, 0.9);
                        color: #64748b;
                        transition: all 0.2s ease;
                        text-decoration: none !important;
                        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
                    }

                    .action-icon-btn:hover {
                        background: #060911;
                        color: #059669;
                        border-color: #059669;
                        transform: translateY(-2px);
                        box-shadow: 0 4px 10px rgba(5, 150, 105, 0.15);
                    }

                    .badge-apex {
                        font-size: 0.72rem;
                        font-weight: 700;
                        padding: 0.4rem 0.75rem;
                        border-radius: 6px;
                        letter-spacing: 0.02em;
                        white-space: nowrap;
                    }

                    .font-mono {
                        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
                    }

                    .main-viewport::-webkit-scrollbar {
                        width: 6px;
                        height: 6px;
                    }

                    .main-viewport::-webkit-scrollbar-track {
                        background: transparent;
                    }

                    .main-viewport::-webkit-scrollbar-thumb {
                        background: #cbd5e1;
                        border-radius: 10px;
                    }
                </style>
                <!-- CYBER V2 REVOLUTION ULTRA LUXURY ENGINE -->
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/cyber-v2-revolution.css?v=20261208_3">
            </head>

            <body class="cyber-body">
                <div class="admin-shell">
                    <!-- Sidebar -->
                    <jsp:include page="/views/layout/sidebar_admin_v2.jsp" />

                    <!-- Main content -->
                    <div class="admin-main-wrap">
                        <jsp:include page="/views/layout/admin_header_v2.jsp" />

                        <main class="admin-main-content">

                            <!-- Apex 2026 VIP PRO Hero Banner -->
                            <div
                                class="admin-hero-banner admin-hero-banner-vip border-beam-pro position-relative overflow-hidden d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
                                <div
                                    class="position-absolute top-0 end-0 p-3 opacity-25 d-none d-md-block pointer-events-none">
                                    <i class="bi bi-people-fill"
                                        style="font-size: 8rem; color: #10b981; line-height: 0;"></i>
                                </div>
                                <div class="position-relative" style="z-index: 2;">
                                    <div class="d-flex align-items-center gap-2 mb-2">
                                        <span class="vip-hologram-tag">
                                            <i class="bi bi-people-fill me-1"></i>Thành Viên &amp; Phân Quyền
                                        </span>
                                        <span class="badge rounded-pill fw-bold text-uppercase px-2.5 py-1"
                                            style="background: rgba(16, 185, 129, 0.15); color: #10b981; font-size: 0.72rem; letter-spacing: 0.05em; border: 1px solid rgba(16, 185, 129, 0.3);">
                                            <span class="live-beacon-pulse me-1"></span>
                                            Bảo Mật Dữ Liệu Khách Hàng
                                        </span>
                                    </div>
                                    <h2 class="admin-hero-title mb-1 fw-extrabold text-white">
                                        Quản Lý Tài Khoản <span class="vip-shimmer-text-gold">Nhân Viên &amp; Khách
                                            Hàng</span>
                                    </h2>
                                    <p class="admin-hero-sub text-white-50 mb-0">
                                        Kiểm soát nhân sự hệ thống, phân quyền Quản trị viên (Admin) / Khách hàng, tìm
                                        kiếm đa tiêu chí và cấp lại mật khẩu an toàn.
                                    </p>
                                </div>
                                <div class="d-flex align-items-center gap-2 flex-wrap position-relative"
                                    style="z-index: 2;">
                                    <button type="button"
                                        class="btn btn-emerald-glow rounded-pill px-4 py-2.5 fw-bold shadow-lg text-white"
                                        style="background: linear-gradient(135deg, #10b981 0%, #059669 100%);"
                                        data-bs-toggle="modal" data-bs-target="#createUserModal">
                                        <i class="bi bi-person-plus-fill me-1"></i> Thêm Người Dùng Mới
                                    </button>
                                </div>
                            </div>

                            <!-- Thẻ Thống Kê Apex Cards VIP PRO -->
                            <div class="row g-4 mb-4">
                                <div class="col-xl-4 col-md-4">
                                    <div class="stat-apex stat-card-vip vip-pro-card p-4 h-100 border-0">
                                        <div class="d-flex justify-content-between align-items-center">
                                            <div>
                                                <span
                                                    class="text-muted small fw-bold text-uppercase d-block mb-1 tracking-wider">Tổng
                                                    Thành Viên</span>
                                                <h3 class="heading-font fw-extrabold mb-0 text-white fs-2 counter-val"
                                                    data-count="${users.size()}">${users.size()}</h3>
                                            </div>
                                            <div class="rounded-4 p-3 fs-3 shadow-sm d-flex align-items-center justify-content-center"
                                                style="background: rgba(16, 185, 129, 0.15); color: #059669; width: 56px; height: 56px;">
                                                <i class="bi bi-people"></i>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-xl-4 col-md-4">
                                    <div class="stat-apex stat-card-vip vip-pro-card p-4 h-100 border-0"
                                        style="border-top: 3px solid #ef4444 !important;">
                                        <div class="d-flex justify-content-between align-items-center">
                                            <div>
                                                <span
                                                    class="text-muted small fw-bold text-uppercase d-block mb-1 tracking-wider">Quản
                                                    Trị Viên (Admin)</span>
                                                <c:set var="adminCount" value="0" />
                                                <c:forEach var="u" items="${users}">
                                                    <c:if test="${u.vaiTro == 'Admin'}">
                                                        <c:set var="adminCount" value="${adminCount + 1}" />
                                                    </c:if>
                                                </c:forEach>
                                                <h3 class="heading-font fw-extrabold mb-0 text-danger fs-2 counter-val"
                                                    data-count="${adminCount}">
                                                    ${adminCount}
                                                </h3>
                                            </div>
                                            <div class="rounded-4 p-3 fs-3 shadow-sm d-flex align-items-center justify-content-center"
                                                style="background: rgba(239, 68, 68, 0.15); color: #ef4444; width: 56px; height: 56px;">
                                                <i class="bi bi-shield-fill-check"></i>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-xl-4 col-md-4">
                                    <div class="stat-apex stat-card-vip vip-pro-card p-4 h-100 border-0"
                                        style="border-top: 3px solid #10b981 !important;">
                                        <div class="d-flex justify-content-between align-items-center">
                                            <div>
                                                <span
                                                    class="text-muted small fw-bold text-uppercase d-block mb-1 tracking-wider">Khách
                                                    Hàng (Customer)</span>
                                                <c:set var="cusCount" value="0" />
                                                <c:forEach var="u" items="${users}">
                                                    <c:if test="${u.vaiTro != 'Admin'}">
                                                        <c:set var="cusCount" value="${cusCount + 1}" />
                                                    </c:if>
                                                </c:forEach>
                                                <h3 class="heading-font fw-extrabold mb-0 text-success fs-2 counter-val"
                                                    data-count="${cusCount}">
                                                    ${cusCount}
                                                </h3>
                                            </div>
                                            <div class="rounded-4 p-3 fs-3 shadow-sm d-flex align-items-center justify-content-center"
                                                style="background: rgba(16, 185, 129, 0.15); color: #10b981; width: 56px; height: 56px;">
                                                <i class="bi bi-person-check"></i>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>

                            <!-- Messages hệ thống -->
                            <c:if test="${not empty param.message}">
                                <div class="alert alert-success alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4"
                                    role="alert">
                                    <i class="bi bi-check-circle-fill me-2"></i>
                                    <c:choose>
                                        <c:when test="${param.message == 'created'}">Thêm người dùng mới thành công vào
                                            hệ thống.</c:when>
                                        <c:when test="${param.message == 'updated'}">Cập nhật thông tin người dùng thành
                                            công.</c:when>
                                        <c:when test="${param.message == 'password_reset'}">Đã đặt lại mật khẩu cho tài
                                            khoản thành công.</c:when>
                                        <c:when test="${param.message == 'password_random_reset_success'}">
                                            Đã cấp lại mật khẩu ngẫu nhiên thành công và gửi thông báo trực tiếp tới tài khoản!
                                            <c:if test="${not empty sessionScope.tempResetPasswordFlash}">
                                                Mật khẩu tạm (hiển thị một lần): <strong
                                                    class="text-warning font-mono">${fn:escapeXml(sessionScope.tempResetPasswordFlash)}</strong>
                                                <c:remove var="tempResetPasswordFlash" scope="session" />
                                            </c:if>
                                        </c:when>
                                        <c:when test="${param.message == 'status_updated'}">Cập nhật trạng thái tài
                                            khoản thành công.</c:when>
                                        <c:when test="${param.message == 'role_updated'}">Thay đổi vai trò người dùng
                                            thành công.</c:when>
                                        <c:when test="${param.message == 'deleted'}">Xóa người dùng thành công khỏi hệ
                                            thống.</c:when>
                                        <c:otherwise>Thực hiện thao tác thành công.</c:otherwise>
                                    </c:choose>
                                    <button type="button" class="btn-close shadow-none" data-bs-dismiss="alert"
                                        aria-label="Close"></button>
                                </div>
                            </c:if>

                            <c:if test="${not empty param.error}">
                                <div class="alert alert-danger alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4"
                                    role="alert">
                                    <i class="bi bi-exclamation-triangle-fill me-2"></i>
                                    <c:choose>
                                        <c:when test="${param.error == 'email_exists'}">Lỗi: Email này đã được sử dụng
                                            bởi tài khoản khác trong hệ thống.</c:when>
                                        <c:when test="${param.error == 'phone_exists'}">Lỗi: Số điện thoại này đã được
                                            sử dụng cho tài khoản khác.</c:when>
                                        <c:when test="${param.error == 'invalid_phone'}">Lỗi: Số điện thoại không hợp lệ
                                            (Bắt đầu bằng 0 và có 10-11 chữ số).</c:when>
                                        <c:when test="${param.error == 'password_invalid'}">Lỗi: Mật khẩu mới phải có
                                            tối thiểu 8 ký tự, bao gồm cả chữ cái và chữ số.</c:when>
                                        <c:when test="${param.error == 'password_mismatch'}">Lỗi: Mật khẩu xác nhận
                                            không khớp.</c:when>
                                        <c:when test="${param.error == 'password_missing'}">Lỗi: Vui lòng nhập đầy đủ
                                            mật khẩu mới và xác nhận mật khẩu.</c:when>
                                        <c:when test="${param.error == 'user_not_found'}">Lỗi: Không tìm thấy tài khoản
                                            người dùng.</c:when>
                                        <c:when test="${param.error == 'reset_failed'}">Lỗi: Không thể đặt lại mật khẩu
                                            do lỗi hệ thống. Vui lòng thử lại sau.</c:when>
                                        <c:when test="${param.error == 'invalid_cccd'}">Lỗi: Số CCCD/CMND phải gồm đúng
                                            12 chữ số.</c:when>
                                        <c:when test="${param.error == 'invalid_mst'}">Lỗi: Mã số thuế không hợp lệ
                                            (Phải gồm 10 hoặc 13 chữ số theo chuẩn quy định).</c:when>
                                        <c:when test="${param.error == 'missing_fields'}">Lỗi: Vui lòng điền đầy đủ các
                                            thông tin bắt buộc.</c:when>
                                        <c:when test="${param.error == 'has_orders'}">Lỗi: Không thể xóa vì người dùng
                                            này đã có đơn hàng phát sinh.</c:when>
                                        <c:otherwise>Lỗi hệ thống: Vui lòng kiểm tra lại dữ liệu đầu vào.</c:otherwise>
                                    </c:choose>
                                    <button type="button" class="btn-close shadow-none" data-bs-dismiss="alert"
                                        aria-label="Close"></button>
                                </div>
                            </c:if>

                            <!-- [LAB 5 - BÀI 2] Bộ lọc tìm kiếm Server-side kết hợp phân trang Nhân viên & Khách hàng -->
                            <div class="card-apex mb-4 p-4 admin-glass-card">
                                <form method="GET" action="${pageContext.request.contextPath}/admin/users" class="m-0">
                                    <div class="row g-3 align-items-end">
                                        <div class="col-lg-4 col-md-6">
                                            <label class="form-label small fw-bold text-white-50 mb-1">
                                                <i class="bi bi-person me-1 text-emerald-400"></i>Họ tên nhân viên /
                                                thành viên:
                                            </label>
                                            <div class="input-group">
                                                <span
                                                    class="input-group-text border-end-0 text-primary rounded-start-3"><i
                                                        class="bi bi-search"></i></span>
                                                <input type="text" name="hoTen" value="${fn:escapeXml(hoTen)}"
                                                    class="form-control border-start-0 ps-0 shadow-none"
                                                    placeholder="Nhập họ tên...">
                                            </div>
                                        </div>
                                        <div class="col-lg-3 col-md-6">
                                            <label class="form-label small fw-bold text-white-50 mb-1">
                                                <i class="bi bi-envelope me-1 text-cyan-400"></i>Email tài khoản:
                                            </label>
                                            <input type="text" name="email" value="${fn:escapeXml(email)}"
                                                class="form-control shadow-none rounded-3"
                                                placeholder="Nhập địa chỉ email...">
                                        </div>
                                        <div class="col-lg-3 col-md-6">
                                            <label class="form-label small fw-bold text-white-50 mb-1">
                                                <i class="bi bi-shield-check me-1 text-warning"></i>Trạng thái tài
                                                khoản:
                                            </label>
                                            <select name="trangThai" class="form-select shadow-none rounded-3">
                                                <option value="">-- Tất cả trạng thái --</option>
                                                <option value="Active" ${trangThai=='Active' ? 'selected' : '' }>Đang
                                                    hoạt động (Active)</option>
                                                <option value="Locked" ${trangThai=='Locked' ? 'selected' : '' }>Tạm
                                                    khóa (Locked)</option>
                                            </select>
                                        </div>
                                        <div class="col-lg-2 col-md-6 d-flex gap-2">
                                            <button type="submit"
                                                class="btn btn-emerald-glow w-100 fw-bold py-2.5 text-white rounded-3 shadow-sm d-flex align-items-center justify-content-center gap-1.5"
                                                style="background: linear-gradient(135deg, #10b981 0%, #059669 100%);">
                                                <i class="bi bi-funnel-fill"></i> Lọc
                                            </button>
                                            <a href="${pageContext.request.contextPath}/admin/users"
                                                class="btn btn-light border fw-semibold py-2.5 text-secondary shadow-sm rounded-3 d-flex align-items-center justify-content-center"
                                                title="Đặt lại bộ lọc">
                                                <i class="bi bi-arrow-counterclockwise"></i>
                                            </a>
                                        </div>
                                    </div>
                                </form>
                            </div>

                            <!-- Bảng Dữ Liệu Apex Table Card (Hiển thị đầy đủ thông tin rõ hàng ngang và thao tác) -->
                            <div class="card-apex mb-4 admin-glass-card" style="overflow: visible;">
                                <div class="table-container-apex table-responsive"
                                    style="overflow-x: auto !important; -webkit-overflow-scrolling: touch !important; width: 100%; border-radius: 16px; padding-bottom: 6px;">
                                    <table
                                        class="table table-hover align-middle mb-0 table-apex admin-table-luxury w-100"
                                        id="userTable" style="min-width: 1320px; width: 100%;">
                                        <thead>
                                            <tr>
                                                <th class="text-center font-mono text-nowrap"
                                                    style="width: 55px; min-width: 50px; white-space: nowrap !important;">
                                                    ID</th>
                                                <th class="text-center" style="min-width: 195px;">Người Dùng</th>
                                                <th class="text-center text-nowrap"
                                                    style="min-width: 155px; white-space: nowrap !important;">Liên Hệ
                                                    &amp; CCCD</th>
                                                <th class="text-center user-address-col"
                                                    style="min-width: 320px; width: 350px;">Địa Chỉ</th>
                                                <th class="text-center text-nowrap"
                                                    style="min-width: 165px; white-space: nowrap !important;">Mật Khẩu
                                                </th>
                                                <th class="text-center text-nowrap"
                                                    style="width: 100px; min-width: 95px; white-space: nowrap !important;">
                                                    Vai Trò</th>
                                                <th class="text-center text-nowrap"
                                                    style="width: 100px; min-width: 95px; white-space: nowrap !important;">
                                                    Trạng Thái</th>
                                                <th class="text-center text-nowrap"
                                                    style="min-width: 240px; white-space: nowrap !important;">Thao Tác
                                                </th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <c:forEach var="u" items="${users}">
                                                <tr>
                                                    <!-- ID -->
                                                    <td class="text-center fw-bold text-secondary font-mono"
                                                        style="white-space: nowrap;">
                                                        <span class="text-primary">#</span>${u.maNguoiDung}
                                                    </td>
                                                    <!-- Người Dùng -->
                                                    <td class="text-center">
                                                        <div
                                                            class="d-flex align-items-center justify-content-center gap-2.5">
                                                            <c:set var="uAvatar" value="" />
                                                            <c:choose>
                                                                <c:when test="${not empty u.hinhAnh}">
                                                                    <c:set var="uAvatar"
                                                                        value="${fn:startsWith(u.hinhAnh, 'http') ? u.hinhAnh : pageContext.request.contextPath.concat('/').concat(u.hinhAnh)}" />
                                                                </c:when>
                                                                <c:when
                                                                    test="${not empty u.avatarUrl and not fn:endsWith(u.avatarUrl, 'default-avatar.svg')}">
                                                                    <c:set var="uAvatar"
                                                                        value="${fn:startsWith(u.avatarUrl, 'http') ? u.avatarUrl : pageContext.request.contextPath.concat('/').concat(u.avatarUrl)}" />
                                                                </c:when>
                                                                <c:when test="${not empty u.username}">
                                                                    <c:set var="uAvatar"
                                                                        value="${pageContext.request.contextPath}/assets/img/profile/${u.maNguoiDung}_${u.username}.jpg" />
                                                                </c:when>
                                                            </c:choose>
                                                            <c:set var="fallbackAvatar"
                                                                value="https://ui-avatars.com/api/?name=${fn:escapeXml(u.hoTen)}&background=059669&color=fff&bold=true" />
                                                            <img src="${not empty uAvatar ? uAvatar : fallbackAvatar}"
                                                                class="rounded-circle shadow-sm flex-shrink-0"
                                                                width="38" height="38"
                                                                style="width: 38px !important; height: 38px !important; object-fit: cover !important; aspect-ratio: 1/1 !important;"
                                                                alt="${fn:escapeXml(u.hoTen)}"
                                                                onerror="this.onerror=null;this.src='${fallbackAvatar}';">
                                                            <div class="text-start" style="min-width: 0;">
                                                                <h6 class="mb-0 fw-bold text-white text-truncate"
                                                                    title="${fn:escapeXml(u.hoTen)}">
                                                                    ${fn:escapeXml(u.hoTen)}</h6>
                                                                <small class="text-white-50 text-truncate d-block"
                                                                    title="${fn:escapeXml(u.email)}">${fn:escapeXml(u.email)}</small>
                                                            </div>
                                                        </div>
                                                    </td>
                                                    <!-- Liên hệ & CCCD & MST -->
                                                    <td class="text-center text-nowrap"
                                                        style="white-space: nowrap !important;">
                                                        <div class="fw-semibold text-white small"
                                                            style="white-space: nowrap;">
                                                            <i
                                                                class="bi bi-telephone text-primary me-1"></i>${fn:escapeXml(u.soDienThoai
                                                            != null ? u.soDienThoai : 'N/A')}
                                                        </div>
                                                        <small class="text-white-50 d-block mt-0.5"
                                                            style="font-size: 0.75rem; white-space: nowrap;">
                                                            CCCD: <c:choose>
                                                                <c:when test="${not empty u.cccd}"><span
                                                                        class="text-white font-mono">${fn:escapeXml(u.cccd)}</span>
                                                                </c:when>
                                                                <c:otherwise><span
                                                                        class="text-white-50 fst-italic">Trống</span>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </small>
                                                        <small class="text-white-50 d-block mt-0.5"
                                                            style="font-size: 0.75rem; white-space: nowrap;">
                                                            MST: <c:choose>
                                                                <c:when test="${not empty u.maSoThue}"><span
                                                                        class="font-mono fw-bold text-info">${fn:escapeXml(u.maSoThue)}</span>
                                                                </c:when>
                                                                <c:otherwise><span
                                                                        class="text-white-50 fst-italic">Trống</span>
                                                                </c:otherwise>
                                                            </c:choose>
                                                        </small>
                                                    </td>
                                                    <!-- Địa Chỉ: Cột mở rộng thoáng đãng, hiển thị đầy đủ, không bị ép dòng vụn -->
                                                    <td class="text-center user-address-col">
                                                        <div class="user-address-box" title="${fn:escapeXml(u.diaChi)}">
                                                            <i
                                                                class="bi bi-geo-alt-fill text-danger me-1 flex-shrink-0 mt-0.5"></i>
                                                            <span class="user-address-text fw-medium"
                                                                style="color: #ffffff !important;">${fn:escapeXml(u.diaChi
                                                                != null ? u.diaChi : 'Chưa cập nhật')}</span>
                                                        </div>
                                                    </td>
                                                    <!-- Mật Khẩu: Badge bảo mật PBKDF2 (không lộ plaintext) -->
                                                    <td class="text-center text-nowrap"
                                                        style="white-space: nowrap !important;">
                                                        <div
                                                            class="d-flex align-items-center justify-content-center gap-1.5 flex-nowrap">
                                                            <span
                                                                class="badge bg-success bg-opacity-10 text-success border border-success border-opacity-25 px-2 py-0.5 rounded"
                                                                style="font-size: 0.75rem;"
                                                                title="Mật khẩu bảo vệ chuẩn PBKDF2 - Đã thiết lập">
                                                                PBKDF2 • Đã thiết lập
                                                            </span>
                                                            <span class="text-white-50 small fst-italic"
                                                                id="userPw_${u.maNguoiDung}">Đã mã hóa PBKDF2</span>
                                                        </div>
                                                    </td>
                                                    <!-- Vai Trò (2 vai trò: Admin, Customer) -->
                                                    <td class="text-center text-nowrap" data-role="${fn:trim(u.vaiTro)}"
                                                        style="white-space: nowrap !important;">
                                                        <c:choose>
                                                            <c:when test="${u.vaiTro == 'Admin'}">
                                                                <span
                                                                    class="badge badge-apex bg-danger bg-opacity-10 text-danger border border-danger border-opacity-25"><i
                                                                        class="bi bi-shield-fill-check me-1"></i>Admin</span>
                                                            </c:when>
                                                            <c:otherwise>
                                                                <span
                                                                    class="badge badge-apex bg-secondary bg-opacity-10 text-secondary border border-secondary border-opacity-25"><i
                                                                        class="bi bi-person me-1"></i>Customer</span>
                                                            </c:otherwise>
                                                        </c:choose>
                                                    </td>
                                                    <!-- Trạng Thái -->
                                                    <td class="text-center text-nowrap"
                                                        style="white-space: nowrap !important;">
                                                        <c:choose>
                                                            <c:when test="${u.trangThai == 'Locked'}">
                                                                <span
                                                                    class="badge badge-apex bg-danger bg-opacity-10 text-danger border border-danger border-opacity-25">Đã
                                                                    khóa</span>
                                                            </c:when>
                                                            <c:otherwise>
                                                                <span
                                                                    class="badge badge-apex bg-success bg-opacity-10 text-success border border-success border-opacity-25">Hoạt
                                                                    động</span>
                                                            </c:otherwise>
                                                        </c:choose>
                                                    </td>
                                                    <!-- Thao Tác: Hiển thị đầy đủ hoàn toàn trong vùng cuộn ngang rộng rãi -->
                                                    <td class="text-center text-nowrap"
                                                        style="white-space: nowrap !important;">
                                                        <div
                                                            class="d-flex justify-content-center align-items-center gap-1.5 flex-nowrap">
                                                            <button type="button" class="action-icon-btn text-primary"
                                                                title="Xem chi tiết" data-bs-toggle="modal"
                                                                data-bs-target="#userModal${u.maNguoiDung}">
                                                                <i class="bi bi-eye"></i>
                                                            </button>
                                                            <button type="button" class="action-icon-btn text-warning"
                                                                title="Đặt lại mật khẩu thủ công"
                                                                onclick="openResetPasswordModal('${u.maNguoiDung}', '${fn:escapeXml(u.hoTen)}', '${fn:escapeXml(u.email)}')">
                                                                <i class="bi bi-key-fill"></i>
                                                            </button>
                                                            <!-- Cấp lại mật khẩu ngẫu nhiên & gửi thông báo tới tài khoản -->
                                                            <form method="POST"
                                                                action="${pageContext.request.contextPath}/admin/users"
                                                                class="d-inline m-0"
                                                                onsubmit="return confirm('Cấp lại mật khẩu ngẫu nhiên cho ${fn:escapeXml(u.hoTen)} (${fn:escapeXml(u.email)}) và gửi thông báo tới tài khoản này?');">
                                                                <input type="hidden" name="csrfToken"
                                                                    value="${sessionScope.csrfToken}" />
                                                                <input type="hidden" name="action"
                                                                    value="randomResetPassword" />
                                                                <input type="hidden" name="id"
                                                                    value="${u.maNguoiDung}" />
                                                                <button type="submit"
                                                                    class="action-icon-btn text-warning bg-warning bg-opacity-10 border-warning border-opacity-25"
                                                                    title="Cấp lại mật khẩu ngẫu nhiên &amp; Gửi thông báo vào tài khoản">
                                                                    <i class="bi bi-envelope-at-fill"></i>
                                                                </button>
                                                            </form>
                                                            <button type="button" class="action-icon-btn text-info"
                                                                title="Chỉnh sửa" data-bs-toggle="modal"
                                                                data-bs-target="#editUserModal${u.maNguoiDung}">
                                                                <i class="bi bi-pencil-square"></i>
                                                            </button>

                                                            <!-- Phân quyền nhanh 5 vai trò cho Admin -->
                                                            <div class="dropdown d-inline-block">
                                                                <button type="button"
                                                                    class="action-icon-btn text-warning"
                                                                    data-bs-toggle="dropdown" aria-expanded="false"
                                                                    title="Phân quyền vai trò trực tiếp">
                                                                    <i class="bi bi-shield-lock-fill"></i>
                                                                </button>
                                                                <ul class="dropdown-menu dropdown-menu-end shadow-lg border-0 rounded-3 py-2"
                                                                    style="min-width: 220px; font-size: 0.85rem; z-index: 1050;">
                                                                    <li
                                                                        class="dropdown-header text-uppercase fw-bold text-muted small px-3 py-1">
                                                                        Phân quyền vai trò</li>

                                                                    <li>
                                                                        <form method="POST"
                                                                            action="${pageContext.request.contextPath}/admin/users"
                                                                            class="m-0">
                                                                            <input type="hidden" name="csrfToken"
                                                                                value="${sessionScope.csrfToken}" />
                                                                            <input type="hidden" name="action"
                                                                                value="changeRole" />
                                                                            <input type="hidden" name="id"
                                                                                value="${u.maNguoiDung}" />
                                                                            <input type="hidden" name="role"
                                                                                value="Customer" />
                                                                            <button type="submit"
                                                                                class="dropdown-item d-flex align-items-center gap-2 py-1.5 ${u.vaiTro == 'Customer' ? 'active fw-bold' : ''}">
                                                                                <i
                                                                                    class="bi bi-person text-secondary"></i>
                                                                                Khách hàng (Customer)
                                                                            </button>
                                                                        </form>
                                                                    </li>
                                                                </ul>
                                                            </div>

                                                            <c:choose>
                                                                <c:when test="${u.trangThai == 'Locked'}">
                                                                    <form method="POST"
                                                                        action="${pageContext.request.contextPath}/admin/users"
                                                                        class="d-inline m-0">
                                                                        <input type="hidden" name="csrfToken"
                                                                            value="${sessionScope.csrfToken}" />
                                                                        <input type="hidden" name="action"
                                                                            value="toggleStatus" />
                                                                        <input type="hidden" name="id"
                                                                            value="${u.maNguoiDung}" />
                                                                        <input type="hidden" name="status"
                                                                            value="Active" />
                                                                        <button type="submit"
                                                                            class="action-icon-btn text-success"
                                                                            title="Mở khóa tài khoản"
                                                                            data-confirm="Mở khóa tài khoản này?">
                                                                            <i class="bi bi-unlock"></i>
                                                                        </button>
                                                                    </form>
                                                                </c:when>
                                                                <c:otherwise>
                                                                    <form method="POST"
                                                                        action="${pageContext.request.contextPath}/admin/users"
                                                                        class="d-inline m-0">
                                                                        <input type="hidden" name="csrfToken"
                                                                            value="${sessionScope.csrfToken}" />
                                                                        <input type="hidden" name="action"
                                                                            value="toggleStatus" />
                                                                        <input type="hidden" name="id"
                                                                            value="${u.maNguoiDung}" />
                                                                        <input type="hidden" name="status"
                                                                            value="Locked" />
                                                                        <button type="submit"
                                                                            class="action-icon-btn text-danger"
                                                                            title="Khóa tài khoản"
                                                                            data-confirm="Bạn chắc chắn muốn khóa tài khoản này?">
                                                                            <i class="bi bi-lock"></i>
                                                                        </button>
                                                                    </form>
                                                                </c:otherwise>
                                                            </c:choose>

                                                            <form method="POST"
                                                                action="${pageContext.request.contextPath}/admin/users"
                                                                class="d-inline m-0">
                                                                <input type="hidden" name="csrfToken"
                                                                    value="${sessionScope.csrfToken}" />
                                                                <input type="hidden" name="action" value="delete" />
                                                                <input type="hidden" name="id"
                                                                    value="${u.maNguoiDung}" />
                                                                <button type="submit"
                                                                    class="action-icon-btn text-danger bg-danger bg-opacity-10 border-danger border-opacity-25"
                                                                    title="Xóa vĩnh viễn"
                                                                    data-confirm="Xóa vĩnh viễn tài khoản này?">
                                                                    <i class="bi bi-trash"></i>
                                                                </button>
                                                            </form>
                                                        </div>
                                                    </td>
                                                </tr>
                                            </c:forEach>

                                            <c:if test="${empty users}">
                                                <tr id="emptySearchRow">
                                                    <td colspan="8" class="text-center text-muted p-5">
                                                        <div class="py-4">
                                                            <i
                                                                class="bi bi-person-x fs-1 d-block mb-3 text-secondary opacity-50"></i>
                                                            <span class="fw-semibold text-secondary">Không tìm thấy
                                                                người dùng nào trong hệ thống.</span>
                                                        </div>
                                                    </td>
                                                </tr>
                                            </c:if>
                                        </tbody>
                                    </table>
                                </div>

                                <!-- [LAB 5 - BÀI 2] Thanh phân trang 10 người/trang -->
                                <c:if test="${totalPages > 1}">
                                    <div
                                        class="card-footer bg-transparent border-top border-light-subtle py-3 px-4 d-flex justify-content-between align-items-center flex-wrap gap-2">
                                        <span class="text-white-50 small">
                                            Hiển thị trang <strong class="text-white">${currentPage}</strong> / <strong
                                                class="text-white">${totalPages}</strong> (Tổng cộng: <strong
                                                class="text-emerald-400">${totalUsers}</strong> tài khoản)
                                        </span>
                                        <nav aria-label="User navigation">
                                            <ul class="pagination pagination-sm mb-0 gap-1">
                                                <li class="page-item ${currentPage <= 1 ? 'disabled' : ''}">
                                                    <a class="page-link rounded-3 px-3 py-1.5"
                                                        href="${pageContext.request.contextPath}/admin/users?hoTen=${fn:escapeXml(hoTen)}&email=${fn:escapeXml(email)}&trangThai=${fn:escapeXml(trangThai)}&page=${currentPage - 1}">
                                                        <i class="bi bi-chevron-left"></i> Trước
                                                    </a>
                                                </li>
                                                <c:forEach var="p" begin="1" end="${totalPages}">
                                                    <li class="page-item ${p == currentPage ? 'active' : ''}">
                                                        <a class="page-link rounded-3 px-3 py-1.5 fw-bold"
                                                            href="${pageContext.request.contextPath}/admin/users?hoTen=${fn:escapeXml(hoTen)}&email=${fn:escapeXml(email)}&trangThai=${fn:escapeXml(trangThai)}&page=${p}">
                                                            ${p}
                                                        </a>
                                                    </li>
                                                </c:forEach>
                                                <li class="page-item ${currentPage >= totalPages ? 'disabled' : ''}">
                                                    <a class="page-link rounded-3 px-3 py-1.5"
                                                        href="${pageContext.request.contextPath}/admin/users?hoTen=${fn:escapeXml(hoTen)}&email=${fn:escapeXml(email)}&trangThai=${fn:escapeXml(trangThai)}&page=${currentPage + 1}">
                                                        Sau <i class="bi bi-chevron-right"></i>
                                                    </a>
                                                </li>
                                            </ul>
                                        </nav>
                                    </div>
                                </c:if>
                            </div>

                            <!-- Khu vực Modals Apex Chi Tiết, Chỉnh Sửa & Thêm Mới -->
                            <c:forEach var="u" items="${users}">
                                <!-- Modal Xem Chi Tiết -->
                                <div class="modal fade" id="userModal${u.maNguoiDung}" tabindex="-1" aria-hidden="true">
                                    <div class="modal-dialog modal-dialog-centered modal-lg">
                                        <div class="modal-content shadow-lg border-0 rounded-4 overflow-hidden">
                                            <div
                                                class="modal-header border-bottom px-4 py-3  d-flex justify-content-between align-items-center">
                                                <div class="d-flex align-items-center gap-2">
                                                    <div class="rounded-circle bg-primary bg-opacity-10 text-primary p-2 d-flex align-items-center justify-content-center"
                                                        style="width: 36px; height: 36px;">
                                                        <i class="bi bi-person-badge-fill"></i>
                                                    </div>
                                                    <h5 class="modal-title fw-bold text-white heading-font mb-0">
                                                        Hồ Sơ Thành Viên #${u.maNguoiDung}
                                                    </h5>
                                                </div>
                                                <button type="button" class="btn-close shadow-none"
                                                    data-bs-dismiss="modal" aria-label="Close"></button>
                                            </div>
                                            <div class="modal-body p-4 ">
                                                <!-- Header hồ sơ thành viên -->
                                                <div class="card border-0 rounded-4 shadow-sm  p-4 mb-3">
                                                    <div
                                                        class="d-flex flex-column flex-sm-row align-items-center gap-3">
                                                        <c:set var="modalUAvatar" value="" />
                                                        <c:choose>
                                                            <c:when test="${not empty u.hinhAnh}">
                                                                <c:set var="modalUAvatar"
                                                                    value="${fn:startsWith(u.hinhAnh, 'http') ? u.hinhAnh : (fn:startsWith(u.hinhAnh, '/') ? pageContext.request.contextPath.concat(u.hinhAnh) : pageContext.request.contextPath.concat('/').concat(u.hinhAnh))}" />
                                                            </c:when>
                                                            <c:when
                                                                test="${not empty u.avatarUrl and not fn:endsWith(u.avatarUrl, 'default-avatar.svg')}">
                                                                <c:set var="modalUAvatar"
                                                                    value="${fn:startsWith(u.avatarUrl, 'http') ? u.avatarUrl : (fn:startsWith(u.avatarUrl, '/') ? pageContext.request.contextPath.concat(u.avatarUrl) : pageContext.request.contextPath.concat('/').concat(u.avatarUrl))}" />
                                                            </c:when>
                                                            <c:when test="${not empty u.username}">
                                                                <c:set var="modalUAvatar"
                                                                    value="${pageContext.request.contextPath}/assets/img/profile/${u.maNguoiDung}_${u.username}.jpg" />
                                                            </c:when>
                                                        </c:choose>
                                                        <c:set var="fallbackAvatarLg"
                                                            value="https://ui-avatars.com/api/?name=${fn:escapeXml(u.hoTen)}&background=059669&color=fff&bold=true&size=128" />
                                                        <img src="${not empty modalUAvatar ? modalUAvatar : fallbackAvatarLg}"
                                                            class="rounded-circle shadow-sm border border-3 border-white flex-shrink-0"
                                                            width="76" height="76"
                                                            style="width: 76px !important; height: 76px !important; object-fit: cover !important; aspect-ratio: 1/1 !important;"
                                                            alt="${fn:escapeXml(u.hoTen)}"
                                                            onerror="this.onerror=null;this.src='${fallbackAvatarLg}';">
                                                        <div class="text-center text-sm-start flex-grow-1">
                                                            <h4 class="fw-bold text-white mb-1 heading-font">
                                                                ${fn:escapeXml(u.hoTen)}</h4>
                                                            <div class="text-muted small mb-2">${fn:escapeXml(u.email)}
                                                            </div>
                                                            <div
                                                                class="d-flex flex-wrap gap-2 justify-content-center justify-content-sm-start">
                                                                <c:choose>
                                                                    <c:when test="${u.vaiTro == 'Admin'}"><span
                                                                            class="badge bg-danger">Quản Trị Viên
                                                                            (Admin)</span></c:when>
                                                                    <c:otherwise><span class="badge bg-secondary">Khách
                                                                            Hàng (Customer)</span></c:otherwise>
                                                                </c:choose>
                                                                <c:choose>
                                                                    <c:when test="${u.trangThai == 'Locked'}"><span
                                                                            class="badge bg-danger bg-opacity-10 text-danger border border-danger">Tài
                                                                            khoản bị khóa</span></c:when>
                                                                    <c:otherwise><span
                                                                            class="badge bg-success bg-opacity-10 text-success border border-success">Đang
                                                                            hoạt động</span></c:otherwise>
                                                                </c:choose>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>

                                                <!-- Chi tiết các trường dữ liệu -->
                                                <div class="card border-0 rounded-4 shadow-sm  p-4">
                                                    <h6
                                                        class="fw-bold text-white mb-3 heading-font d-flex align-items-center gap-2">
                                                        <i class="bi bi-info-circle text-primary"></i> Thông Tin Chi
                                                        Tiết
                                                    </h6>
                                                    <div class="row g-3">
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Mã người dùng:
                                                            </div>
                                                            <div class="fw-bold text-dark font-mono mt-1">
                                                                #${u.maNguoiDung}</div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Số điện thoại:
                                                            </div>
                                                            <div class="fw-bold text-dark mt-1">
                                                                <i
                                                                    class="bi bi-telephone text-primary me-1"></i>${fn:escapeXml(u.soDienThoai
                                                                != null ? u.soDienThoai : 'Chưa cập nhật')}
                                                            </div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Số CCCD / CMND:
                                                            </div>
                                                            <div class="fw-bold text-dark font-mono mt-1">
                                                                ${fn:escapeXml(u.cccd != null ? u.cccd : 'Chưa cập
                                                                nhật')}
                                                            </div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Mã số thuế (MST):
                                                            </div>
                                                            <div class="fw-bold text-dark font-mono mt-1">
                                                                <c:choose>
                                                                    <c:when test="${not empty u.maSoThue}">
                                                                        <span
                                                                            class="badge bg-primary-subtle text-primary border border-primary-subtle px-2.5 py-1 rounded-2">${fn:escapeXml(u.maSoThue)}</span>
                                                                    </c:when>
                                                                    <c:otherwise><span
                                                                            class="text-muted fst-italic">Chưa cập
                                                                            nhật</span></c:otherwise>
                                                                </c:choose>
                                                            </div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Ngày sinh & Độ
                                                                tuổi:</div>
                                                            <div class="fw-bold text-dark font-mono mt-1">
                                                                <c:choose>
                                                                    <c:when test="${not empty u.ngaySinh}">
                                                                        ${u.ngaySinhFormatted} <span
                                                                            class="badge bg-success-subtle text-success ms-1">(${u.tuoi}
                                                                            tuổi)</span>
                                                                    </c:when>
                                                                    <c:otherwise><span
                                                                            class="text-muted fst-italic">Chưa cập
                                                                            nhật</span></c:otherwise>
                                                                </c:choose>
                                                            </div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Ngày tạo tài
                                                                khoản:</div>
                                                            <div class="fw-bold text-dark font-mono mt-1">${u.ngayTao}
                                                            </div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Mật khẩu hệ thống:
                                                            </div>
                                                            <div class="mt-1 d-flex align-items-center gap-2">
                                                                <span
                                                                    class="badge bg-success bg-opacity-10 text-success border border-success border-opacity-25 px-2 py-0.5 rounded"
                                                                    style="font-size: 0.78rem;">
                                                                    <i class="bi bi-shield-lock-fill me-1"></i>PBKDF2
                                                                </span>
                                                                <span class="text-white-50 small fst-italic"
                                                                    id="modalUserPw_${u.maNguoiDung}">Đã mã hóa PBKDF2</span>
                                                            </div>
                                                        </div>
                                                        <div class="col-sm-6 border-bottom pb-2">
                                                            <div class="text-muted small fw-semibold">Điểm thưởng tích
                                                                lũy:</div>
                                                            <div class="fw-bold text-success font-mono mt-1">
                                                                <i class="bi bi-award me-1"></i>${u.diemThuong != null ?
                                                                u.diemThuong : 0} điểm
                                                            </div>
                                                        </div>
                                                        <!-- Địa chỉ hồ sơ thành viên hiển thị đầy đủ 100%, không bị cắt cụt hay ép dòng -->
                                                        <div class="col-12 pt-2">
                                                            <div class="text-muted small fw-semibold mb-1">
                                                                <i class="bi bi-geo-alt-fill text-danger me-1"></i>Địa
                                                                chỉ liên hệ đăng ký:
                                                            </div>
                                                            <div class="p-3  rounded-3 border text-dark fw-medium text-break"
                                                                style="line-height: 1.6; font-size: 0.9rem;">
                                                                <c:choose>
                                                                    <c:when test="${not empty u.diaChi}">
                                                                        ${fn:escapeXml(u.diaChi)}
                                                                    </c:when>
                                                                    <c:otherwise>
                                                                        <span class="text-muted fst-italic">Chưa thiết
                                                                            lập địa chỉ liên hệ.</span>
                                                                    </c:otherwise>
                                                                </c:choose>
                                                            </div>
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>
                                            <div
                                                class="modal-footer border-top px-4 py-3  d-flex justify-content-between">
                                                <span class="text-muted small font-mono">ID: #${u.maNguoiDung} •
                                                    BadmintonShop Profile</span>
                                                <button type="button"
                                                    class="btn btn-light border rounded-pill px-4 text-secondary  fw-semibold"
                                                    data-bs-dismiss="modal">Đóng</button>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- Modal Chỉnh Sửa Người Dùng -->
                                <div class="modal fade" id="editUserModal${u.maNguoiDung}" tabindex="-1"
                                    aria-hidden="true">
                                    <div class="modal-dialog modal-dialog-centered modal-lg">
                                        <div class="modal-content shadow-lg border-0 rounded-4 overflow-hidden">
                                            <form method="POST" action="${pageContext.request.contextPath}/admin/users">
                                                <input type="hidden" name="csrfToken"
                                                    value="${sessionScope.csrfToken}" />
                                                <input type="hidden" name="action" value="update" />
                                                <input type="hidden" name="id" value="${u.maNguoiDung}" />
                                                <div class="modal-header border-bottom px-4 py-3 ">
                                                    <h5 class="modal-title fw-bold text-white heading-font">
                                                        <i class="bi bi-pencil-square text-primary me-2"></i> Chỉnh Sửa
                                                        Người Dùng #${u.maNguoiDung}
                                                    </h5>
                                                    <button type="button" class="btn-close shadow-none"
                                                        data-bs-dismiss="modal" aria-label="Close"></button>
                                                </div>
                                                <div class="modal-body p-4 ">
                                                    <div class="row g-3">
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Họ và
                                                                tên <span class="text-danger">*</span></label>
                                                            <input type="text" name="hoTen" class="form-control"
                                                                value="${fn:escapeXml(u.hoTen)}" required
                                                                maxlength="100">
                                                        </div>
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Email
                                                                <span class="text-danger">*</span></label>
                                                            <input type="email" name="email" class="form-control"
                                                                value="${fn:escapeXml(u.email)}" required
                                                                maxlength="100">
                                                        </div>
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Số
                                                                điện thoại (10 chữ số) <span
                                                                    class="text-danger">*</span></label>
                                                            <input type="tel" name="soDienThoai" class="form-control"
                                                                value="${fn:escapeXml(u.soDienThoai)}"
                                                                pattern="0[0-9]{9}" required maxlength="10">
                                                        </div>
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Số
                                                                CCCD/CMND (12 chữ số - Tùy chọn)</label>
                                                            <input type="text" name="cccd"
                                                                class="form-control font-mono"
                                                                value="${fn:escapeXml(u.cccd)}" pattern="[0-9]{12}"
                                                                maxlength="12">
                                                        </div>
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Mã số
                                                                thuế (MST - Tùy chọn)</label>
                                                            <input type="text" name="maSoThue"
                                                                class="form-control font-mono"
                                                                value="${fn:escapeXml(u.maSoThue)}"
                                                                placeholder="10 hoặc 13 chữ số (VD: 0312345678)">
                                                        </div>
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Ngày,
                                                                tháng, năm sinh (Đủ 18+)</label>
                                                            <input type="date" name="dob" class="form-control font-mono"
                                                                value="${u.ngaySinh}" max="2026-12-31">
                                                        </div>
                                                        <div class="col-12">
                                                            <label class="form-label fw-semibold small text-muted">
                                                                <i class="bi bi-geo-alt-fill text-danger me-1"></i>Địa
                                                                chỉ liên hệ chuẩn hóa <span class="text-danger">*</span>
                                                            </label>
                                                            <div class="row g-2 mb-2">
                                                                <div class="col-md-4">
                                                                    <label class="form-label small text-muted"
                                                                        style="font-size: 0.78rem;">Tỉnh / Thành phố
                                                                        <span class="text-danger">*</span></label>
                                                                    <select class="form-select edit-user-province"
                                                                        id="editUserProvince_${u.maNguoiDung}"
                                                                        name="province" required>
                                                                        <option value="">-- Chọn Tỉnh / Thành phố (34
                                                                            mới nhất) --</option>
                                                                    </select>
                                                                </div>
                                                                <div class="col-md-4">
                                                                    <label class="form-label small text-muted"
                                                                        style="font-size: 0.78rem;">Quận / Huyện <span
                                                                            class="text-danger">*</span></label>
                                                                    <select class="form-select edit-user-district"
                                                                        id="editUserDistrict_${u.maNguoiDung}"
                                                                        name="district" disabled required>
                                                                        <option value="">-- Chọn Quận / Huyện --
                                                                        </option>
                                                                    </select>
                                                                </div>
                                                                <div class="col-md-4">
                                                                    <label class="form-label small text-muted"
                                                                        style="font-size: 0.78rem;">Phường / Xã / Đặc
                                                                        khu <span class="text-danger">*</span></label>
                                                                    <select class="form-select edit-user-ward"
                                                                        id="editUserWard_${u.maNguoiDung}" name="ward"
                                                                        disabled required>
                                                                        <option value="">-- Chọn Phường / Xã / Đặc khu
                                                                            --</option>
                                                                    </select>
                                                                </div>
                                                            </div>
                                                            <label class="form-label small text-muted"
                                                                style="font-size: 0.78rem;">Số nhà, ngõ xóm, tên đường
                                                                chi tiết <span class="text-danger">*</span></label>
                                                            <div class="input-group mb-2">
                                                                <span class="input-group-text  text-muted"><i
                                                                        class="bi bi-house-door"></i></span>
                                                                <input type="text" id="editUserStreet_${u.maNguoiDung}"
                                                                    class="form-control edit-user-street"
                                                                    placeholder="Ví dụ: Số 123 Đường Cầu Giấy..."
                                                                    required>
                                                            </div>

                                                            <!-- Live Address Preview Card -->
                                                            <div
                                                                class="p-2.5 px-3  border rounded-3 d-flex align-items-center gap-3 shadow-xs">
                                                                <div class="rounded-circle bg-primary bg-opacity-10 text-primary p-2 d-flex align-items-center justify-content-center flex-shrink-0"
                                                                    style="width: 36px; height: 36px;">
                                                                    <i class="bi bi-geo-alt-fill"></i>
                                                                </div>
                                                                <div class="flex-grow-1" style="min-width: 0;">
                                                                    <div class="text-muted fw-semibold"
                                                                        style="font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.04em;">
                                                                        Địa chỉ chuẩn hóa hệ thống:</div>
                                                                    <div class="fw-bold text-dark small text-break mb-0 edit-user-preview"
                                                                        id="editUserPreview_${u.maNguoiDung}">
                                                                        <c:choose>
                                                                            <c:when test="${not empty u.diaChi}"><span
                                                                                    class="text-success fw-bold"><i
                                                                                        class="bi bi-check-circle-fill me-1"></i>${fn:escapeXml(u.diaChi)}</span>
                                                                            </c:when>
                                                                            <c:otherwise>Vui lòng lựa chọn đầy đủ thông
                                                                                tin địa chỉ ở trên.</c:otherwise>
                                                                        </c:choose>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                            <input type="hidden" name="diaChi"
                                                                id="editUserFullAddress_${u.maNguoiDung}"
                                                                value="${fn:escapeXml(u.diaChi)}">
                                                        </div>
                                                        <div class="col-md-6">
                                                            <label class="form-label fw-semibold small text-muted">Mật
                                                                khẩu mới (Bỏ trống nếu giữ nguyên)</label>
                                                            <input type="password" name="matKhau" class="form-control"
                                                                minlength="8" placeholder="Nhập mật khẩu mới">
                                                        </div>
                                                        <div class="col-md-3">
                                                            <label class="form-label fw-semibold small text-muted">Vai
                                                                trò <span class="text-danger">*</span></label>
                                                            <select name="vaiTro" class="form-select">
                                                                <option value="Customer" selected>Khách hàng (Customer)
                                                                </option>
                                                                <option value="Admin">Quản trị viên (Admin)</option>
                                                            </select>
                                                        </div>
                                                        <div class="col-md-3">
                                                            <label class="form-label fw-semibold small text-muted">Trạng
                                                                thái <span class="text-danger">*</span></label>
                                                            <select name="trangThai" class="form-select">
                                                                <option value="Active" ${u.trangThai !='Locked'
                                                                    ? 'selected' : '' }>Hoạt động</option>
                                                                <option value="Locked" ${u.trangThai=='Locked'
                                                                    ? 'selected' : '' }>Đã khóa</option>
                                                            </select>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div class="modal-footer border-top px-4 py-3 ">
                                                    <button type="button"
                                                        class="btn btn-light border rounded-pill px-4 text-secondary  fw-semibold"
                                                        data-bs-dismiss="modal">Hủy</button>
                                                    <button type="submit"
                                                        class="btn btn-primary rounded-pill px-4 fw-semibold shadow-sm"
                                                        style="background: var(--primary-gradient); border: none;">
                                                        <i class="bi bi-check2-circle me-1"></i> Lưu Thay Đổi
                                                    </button>
                                                </div>
                                            </form>
                                        </div>
                                    </div>
                                </div>
                            </c:forEach>

                            <!-- Modal Thêm Người Dùng Mới -->
                            <div class="modal fade" id="createUserModal" tabindex="-1" aria-hidden="true">
                                <div class="modal-dialog modal-dialog-centered modal-lg">
                                    <div class="modal-content shadow-lg border-0 rounded-4 overflow-hidden">
                                        <form method="POST" action="${pageContext.request.contextPath}/admin/users">
                                            <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                            <input type="hidden" name="action" value="create" />
                                            <div class="modal-header border-bottom px-4 py-3 ">
                                                <h5 class="modal-title fw-bold text-white heading-font">
                                                    <i class="bi bi-person-plus-fill text-primary me-2"></i> Thêm Người
                                                    Dùng Mới
                                                </h5>
                                                <button type="button" class="btn-close shadow-none"
                                                    data-bs-dismiss="modal" aria-label="Close"></button>
                                            </div>
                                            <div class="modal-body p-4 ">
                                                <div class="row g-3">
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Họ và tên
                                                            <span class="text-danger">*</span></label>
                                                        <input type="text" name="hoTen" class="form-control"
                                                            placeholder="Ví dụ: Nguyễn Văn A" required maxlength="100">
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Email
                                                            đăng nhập <span class="text-danger">*</span></label>
                                                        <input type="email" name="email" class="form-control"
                                                            placeholder="user@domain.com" required maxlength="100">
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Mật khẩu
                                                            khởi tạo <span class="text-danger">*</span></label>
                                                        <div class="input-group">
                                                            <input type="password" id="newAdminUserPassword"
                                                                name="matKhau" class="form-control border-end-0"
                                                                minlength="8" placeholder="Tối thiểu 8 ký tự" required>
                                                            <button
                                                                class="btn btn-outline-secondary border-start-0 text-secondary rounded-end-3"
                                                                type="button"
                                                                onclick="togglePasswordVisibility(this, 'newAdminUserPassword')">
                                                                <i class="bi bi-eye"></i>
                                                            </button>
                                                        </div>
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Số điện
                                                            thoại (10 chữ số) <span class="text-danger">*</span></label>
                                                        <input type="tel" name="soDienThoai" class="form-control"
                                                            placeholder="0xxxxxxxxx" pattern="0[0-9]{9}" required
                                                            maxlength="10">
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Số
                                                            CCCD/CMND (12 chữ số - Tùy chọn)</label>
                                                        <input type="text" name="cccd" class="form-control font-mono"
                                                            pattern="[0-9]{12}" maxlength="12"
                                                            placeholder="Ví dụ: 048099001234">
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Mã số
                                                            thuế (MST - Tùy chọn)</label>
                                                        <input type="text" name="maSoThue"
                                                            class="form-control font-mono"
                                                            placeholder="10 hoặc 13 chữ số (VD: 0312345678)">
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Ngày,
                                                            tháng, năm sinh (Đủ 18+)</label>
                                                        <input type="date" name="dob" class="form-control font-mono"
                                                            max="2026-12-31">
                                                    </div>
                                                    <div class="col-md-3">
                                                        <label class="form-label fw-semibold small text-muted">Vai trò
                                                            <span class="text-danger">*</span></label>
                                                        <select name="vaiTro" class="form-select">
                                                            <option value="Customer" selected>Khách hàng (Customer)
                                                            </option>
                                                            <option value="Technician">Kỹ thuật viên (Technician)</option>
                                                            <option value="Admin">Quản trị viên (Admin)</option>
                                                        </select>
                                                    </div>
                                                    <div class="col-md-3">
                                                        <label class="form-label fw-semibold small text-muted">Trạng
                                                            thái <span class="text-danger">*</span></label>
                                                        <select name="trangThai" class="form-select">
                                                            <option value="Active" selected>Hoạt động</option>
                                                            <option value="Locked">Đã khóa</option>
                                                        </select>
                                                    </div>
                                                    <div class="col-12">
                                                        <label class="form-label fw-semibold small text-muted">
                                                            <i class="bi bi-geo-alt-fill text-danger me-1"></i>Địa chỉ
                                                            liên hệ <span class="text-danger">*</span>
                                                        </label>
                                                        <div class="row g-2 mb-2">
                                                            <div class="col-md-4">
                                                                <label class="form-label small text-muted"
                                                                    style="font-size: 0.78rem;">Tỉnh / Thành phố <span
                                                                        class="text-danger">*</span></label>
                                                                <select class="form-select" id="adminUserProvince"
                                                                    name="province" required>
                                                                    <option value="">-- Chọn Tỉnh / Thành phố (34 mới
                                                                        nhất) --</option>
                                                                </select>
                                                            </div>
                                                            <div class="col-md-4">
                                                                <label class="form-label small text-muted"
                                                                    style="font-size: 0.78rem;">Quận / Huyện <span
                                                                        class="text-danger">*</span></label>
                                                                <select class="form-select" id="adminUserDistrict"
                                                                    name="district" disabled required>
                                                                    <option value="">-- Chọn Quận / Huyện --</option>
                                                                </select>
                                                            </div>
                                                            <div class="col-md-4">
                                                                <label class="form-label small text-muted"
                                                                    style="font-size: 0.78rem;">Phường / Xã / Đặc khu
                                                                    <span class="text-danger">*</span></label>
                                                                <select class="form-select" id="adminUserWard"
                                                                    name="ward" disabled required>
                                                                    <option value="">-- Chọn Phường / Xã / Đặc khu --
                                                                    </option>
                                                                </select>
                                                            </div>
                                                        </div>
                                                        <label class="form-label small text-muted"
                                                            style="font-size: 0.78rem;">Số nhà, ngõ xóm, tên đường chi
                                                            tiết <span class="text-danger">*</span></label>
                                                        <div class="input-group mb-2">
                                                            <span class="input-group-text  text-muted"><i
                                                                    class="bi bi-house-door"></i></span>
                                                            <input type="text" id="adminUserStreet" class="form-control"
                                                                placeholder="Ví dụ: Số 123 Đường Cầu Giấy..." required>
                                                        </div>

                                                        <!-- Live Address Preview Card -->
                                                        <div
                                                            class="p-2.5 px-3  border rounded-3 d-flex align-items-center gap-3 shadow-xs">
                                                            <div class="rounded-circle bg-primary bg-opacity-10 text-primary p-2 d-flex align-items-center justify-content-center flex-shrink-0"
                                                                style="width: 36px; height: 36px;">
                                                                <i class="bi bi-geo-alt-fill"></i>
                                                            </div>
                                                            <div class="flex-grow-1" style="min-width: 0;">
                                                                <div class="text-muted fw-semibold"
                                                                    style="font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.04em;">
                                                                    Địa chỉ chuẩn hóa hệ thống:</div>
                                                                <div class="fw-bold text-dark small text-break mb-0"
                                                                    id="adminAddressPreview">Vui lòng lựa chọn đầy đủ
                                                                    thông tin địa chỉ ở trên.</div>
                                                            </div>
                                                        </div>
                                                        <input type="hidden" name="diaChi" id="adminUserFullAddress">
                                                    </div>
                                                    <div class="col-md-6">
                                                        <label class="form-label fw-semibold small text-muted">Điểm
                                                            thưởng ban đầu</label>
                                                        <input type="number" name="diemThuong" class="form-control"
                                                            value="0" min="0">
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="modal-footer border-top px-4 py-3 ">
                                                <button type="button"
                                                    class="btn btn-light border rounded-pill px-4 text-secondary  fw-semibold"
                                                    data-bs-dismiss="modal">Hủy</button>
                                                <button type="submit"
                                                    class="btn btn-primary rounded-pill px-4 fw-semibold shadow-sm"
                                                    style="background: var(--primary-gradient); border: none;">
                                                    <i class="bi bi-person-plus-fill me-1"></i> Tạo Tài Khoản
                                                </button>
                                            </div>
                                        </form>
                                    </div>
                                </div>
                            </div>

                            <!-- Modal Đặt Lại Mật Khẩu Cho Người Dùng (Admin Reset Password) -->
                            <div class="modal fade" id="resetPasswordModal" tabindex="-1" aria-hidden="true">
                                <div class="modal-dialog modal-dialog-centered">
                                    <div class="modal-content shadow-lg border-0 rounded-4 overflow-hidden">
                                        <form method="POST" action="${pageContext.request.contextPath}/admin/users"
                                            id="adminResetPasswordForm">
                                            <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                            <input type="hidden" name="action" value="resetPassword" />
                                            <input type="hidden" name="id" id="resetPasswordUserId" />
                                            <div class="modal-header border-bottom px-4 py-3 ">
                                                <h5 class="modal-title fw-bold text-white heading-font">
                                                    <i class="bi bi-key-fill text-warning me-2"></i> Đặt Lại Mật Khẩu
                                                    Tài Khoản
                                                </h5>
                                                <button type="button" class="btn-close shadow-none"
                                                    data-bs-dismiss="modal" aria-label="Close"></button>
                                            </div>
                                            <div class="modal-body p-4 ">
                                                <div class="card border-0 rounded-3 p-3  mb-3 shadow-xs">
                                                    <div class="d-flex align-items-center gap-3">
                                                        <div class="rounded-circle bg-warning bg-opacity-10 text-warning p-2 d-flex align-items-center justify-content-center"
                                                            style="width: 42px; height: 42px;">
                                                            <i class="bi bi-shield-lock-fill fs-5"></i>
                                                        </div>
                                                        <div>
                                                            <div class="fw-bold text-dark" id="resetPasswordUserName">
                                                                ...</div>
                                                            <div class="text-muted small" id="resetPasswordUserEmail">
                                                                ...</div>
                                                        </div>
                                                    </div>
                                                </div>

                                                <div class="mb-3">
                                                    <label class="form-label fw-semibold small text-muted">Mật khẩu mới
                                                        <span class="text-danger">*</span></label>
                                                    <div class="input-group">
                                                        <input type="password" name="matKhau" id="adminResetPassword"
                                                            class="form-control" minlength="8" required
                                                            autocomplete="new-password"
                                                            placeholder="Tối thiểu 8 ký tự (gồm chữ và số)">
                                                        <button type="button" class="btn btn-outline-secondary"
                                                            id="toggleAdminResetPw" tabindex="-1">
                                                            <i class="bi bi-eye-slash-fill"></i>
                                                        </button>
                                                    </div>
                                                    <div class="form-text text-muted" style="font-size: 0.75rem;">Yêu
                                                        cầu: Tối thiểu 8 ký tự, có ít nhất 1 chữ cái và 1 chữ số.</div>
                                                </div>

                                                <div class="mb-3">
                                                    <label class="form-label fw-semibold small text-muted">Xác nhận mật
                                                        khẩu mới <span class="text-danger">*</span></label>
                                                    <div class="input-group">
                                                        <input type="password" name="confirmPassword"
                                                            id="adminResetConfirmPassword" class="form-control"
                                                            minlength="8" required autocomplete="new-password"
                                                            placeholder="Nhập lại mật khẩu mới">
                                                        <button type="button" class="btn btn-outline-secondary"
                                                            id="toggleAdminResetConfirmPw" tabindex="-1">
                                                            <i class="bi bi-eye-slash-fill"></i>
                                                        </button>
                                                    </div>
                                                    <div id="adminResetMatchFeedback" class="small mt-1"
                                                        style="display: none;"></div>
                                                </div>
                                            </div>
                                            <div
                                                class="modal-footer border-top px-4 py-3  d-flex justify-content-end gap-2">
                                                <button type="button"
                                                    class="btn btn-light border rounded-pill px-4 text-secondary  fw-semibold"
                                                    data-bs-dismiss="modal">Hủy</button>
                                                <button type="submit" id="btnSubmitResetPassword"
                                                    class="btn btn-warning rounded-pill px-4 fw-semibold text-dark shadow-sm">
                                                    <i class="bi bi-check-circle-fill me-1"></i> Cập Nhật Mật Khẩu
                                                </button>
                                            </div>
                                        </form>
                                    </div>
                                </div>
                            </div>

                        </main>
                        <jsp:include page="/views/layout/footer_v2.jsp" />
                    </div>
                </div>

                <!-- Bootstrap 5.3.3 JS Bundle -->
                <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
                <script>
                    document.addEventListener("DOMContentLoaded", function () {
                        const searchInput = document.getElementById("searchUserKeyword");
                        const filterRole = document.getElementById("filterUserRole");
                        const tableRows = document.querySelectorAll("#userTable tbody tr:not(#emptySearchRow)");

                        function filterUsers() {
                            const keyword = searchInput ? searchInput.value.toLowerCase().trim() : "";
                            const role = filterRole ? filterRole.value.trim() : "";

                            tableRows.forEach(row => {
                                if (row.id === 'emptySearchRow') return;

                                const nameEmailContent = row.querySelector("td:nth-child(2)").textContent.toLowerCase();
                                const roleCell = row.querySelector("td:nth-child(6)");
                                const userRoleValue = roleCell ? roleCell.getAttribute("data-role") : "";

                                const matchKeyword = nameEmailContent.includes(keyword);
                                const matchRole = role === "" || userRoleValue === role;

                                if (matchKeyword && matchRole) {
                                    row.style.display = "";
                                } else {
                                    row.style.display = "none";
                                }
                            });
                        }

                        if (searchInput) searchInput.addEventListener("input", filterUsers);
                        if (filterRole) filterRole.addEventListener("change", filterUsers);

                        // Toggle show/hide password cho modal Admin Reset Password
                        const togglePwBtn = document.getElementById("toggleAdminResetPw");
                        const toggleConfirmPwBtn = document.getElementById("toggleAdminResetConfirmPw");
                        const pwInput = document.getElementById("adminResetPassword");
                        const confirmPwInput = document.getElementById("adminResetConfirmPassword");

                        if (togglePwBtn && pwInput) {
                            togglePwBtn.addEventListener("click", function () {
                                const isPw = pwInput.type === "password";
                                pwInput.type = isPw ? "text" : "password";
                                this.querySelector("i").className = isPw ? "bi bi-eye-fill" : "bi bi-eye-slash-fill";
                            });
                        }

                        if (toggleConfirmPwBtn && confirmPwInput) {
                            toggleConfirmPwBtn.addEventListener("click", function () {
                                const isPw = confirmPwInput.type === "password";
                                confirmPwInput.type = isPw ? "text" : "password";
                                this.querySelector("i").className = isPw ? "bi bi-eye-fill" : "bi bi-eye-slash-fill";
                            });
                        }

                        // Realtime match feedback & validation
                        const matchFeedback = document.getElementById("adminResetMatchFeedback");
                        function checkAdminPwMatch() {
                            if (!confirmPwInput || !pwInput || !matchFeedback) return;
                            const p = pwInput.value;
                            const cp = confirmPwInput.value;
                            if (!cp) {
                                matchFeedback.style.display = "none";
                                return;
                            }
                            matchFeedback.style.display = "block";
                            if (p === cp) {
                                matchFeedback.className = "small mt-1 text-success fw-semibold";
                                matchFeedback.innerHTML = '<i class="bi bi-check-circle-fill me-1"></i>Mật khẩu xác nhận hoàn toàn khớp.';
                            } else {
                                matchFeedback.className = "small mt-1 text-danger fw-semibold";
                                matchFeedback.innerHTML = '<i class="bi bi-x-circle-fill me-1"></i>Mật khẩu xác nhận chưa khớp.';
                            }
                        }

                        if (confirmPwInput) confirmPwInput.addEventListener("input", checkAdminPwMatch);
                        if (pwInput) pwInput.addEventListener("input", checkAdminPwMatch);

                        // Chống double submit cho Reset Password Form
                        const resetForm = document.getElementById("adminResetPasswordForm");
                        if (resetForm) {
                            resetForm.addEventListener("submit", function (e) {
                                const p = pwInput.value;
                                const cp = confirmPwInput.value;

                                if (!p || p.length < 8 || !/[A-Za-z]/.test(p) || !/[0-9]/.test(p)) {
                                    e.preventDefault();
                                    matchFeedback.style.display = "block";
                                    matchFeedback.className = "small mt-1 text-danger fw-semibold";
                                    matchFeedback.innerHTML = '<i class="bi bi-x-circle-fill me-1"></i>Mật khẩu mới phải có ít nhất 8 ký tự, bao gồm cả chữ cái và chữ số.';
                                    pwInput.focus();
                                    return;
                                }

                                if (p !== cp) {
                                    e.preventDefault();
                                    matchFeedback.style.display = "block";
                                    matchFeedback.className = "small mt-1 text-danger fw-semibold";
                                    matchFeedback.innerHTML = '<i class="bi bi-x-circle-fill me-1"></i>Mật khẩu xác nhận không khớp. Vui lòng kiểm tra lại.';
                                    confirmPwInput.focus();
                                    return;
                                }

                                const submitBtn = document.getElementById("btnSubmitResetPassword");
                                if (submitBtn) {
                                    submitBtn.disabled = true;
                                    submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Đang xử lý...';
                                }
                            });
                        }
                    });

                    // Hàm mở modal reset password an toàn
                    function openResetPasswordModal(userId, userName, userEmail) {
                        document.getElementById("resetPasswordUserId").value = userId;
                        document.getElementById("resetPasswordUserName").textContent = userName;
                        document.getElementById("resetPasswordUserEmail").textContent = userEmail;

                        const pwInput = document.getElementById("adminResetPassword");
                        const confirmPwInput = document.getElementById("adminResetConfirmPassword");
                        if (pwInput) {
                            pwInput.value = "";
                            pwInput.type = "password";
                        }
                        if (confirmPwInput) {
                            confirmPwInput.value = "";
                            confirmPwInput.type = "password";
                        }
                        const matchFeedback = document.getElementById("adminResetMatchFeedback");
                        if (matchFeedback) matchFeedback.style.display = "none";

                        const togglePwBtn = document.getElementById("toggleAdminResetPw");
                        if (togglePwBtn) togglePwBtn.querySelector("i").className = "bi bi-eye-slash-fill";
                        const toggleConfirmPwBtn = document.getElementById("toggleAdminResetConfirmPw");
                        if (toggleConfirmPwBtn) toggleConfirmPwBtn.querySelector("i").className = "bi bi-eye-slash-fill";

                        const submitBtn = document.getElementById("btnSubmitResetPassword");
                        if (submitBtn) {
                            submitBtn.disabled = false;
                            submitBtn.innerHTML = '<i class="bi bi-check-circle-fill me-1"></i> Cập Nhật Mật Khẩu';
                        }

                        const modalEl = document.getElementById("resetPasswordModal");
                        const modal = bootstrap.Modal.getOrCreateInstance(modalEl);
                        modal.show();
                    }

                    function togglePasswordVisibility(btn, inputId) {
                        var input = document.getElementById(inputId);
                        if (!input) return;
                        var icon = btn.querySelector('i');
                        if (input.type === 'password') {
                            input.type = 'text';
                            if (icon) {
                                icon.classList.remove('bi-eye');
                                icon.classList.add('bi-eye-slash');
                            }
                        } else {
                            input.type = 'password';
                            if (icon) {
                                icon.classList.remove('bi-eye-slash');
                                icon.classList.add('bi-eye');
                            }
                        }
                    }
                    window.togglePasswordVisibility = togglePasswordVisibility;
                </script>
                <script src="${pageContext.request.contextPath}/Javascript/core/vietnam-address.js"></script>
                <script>
                    document.addEventListener('DOMContentLoaded', function () {
                        window.contextPath = '${pageContext.request.contextPath}';
                        // Khởi tạo bộ chọn địa chỉ cho Modal Thêm Mới
                        if (window.VietnamAddress) {
                            VietnamAddress.init({
                                provinceSelect: 'adminUserProvince',
                                districtSelect: 'adminUserDistrict',
                                wardSelect: 'adminUserWard',
                                detailInput: 'adminUserStreet',
                                fullAddressInput: 'adminUserFullAddress',
                                previewElement: 'adminAddressPreview'
                            });
                        }

                        // Khởi tạo bộ chọn địa chỉ khi mở bất kỳ Modal Chỉnh Sửa Người Dùng nào
                        document.querySelectorAll('[id^="editUserModal"]').forEach(function (modalEl) {
                            modalEl.addEventListener('show.bs.modal', function () {
                                const userId = this.id.replace('editUserModal', '');
                                const hiddenEl = document.getElementById('editUserFullAddress_' + userId);
                                const initialAddr = hiddenEl ? hiddenEl.value : '';
                                if (window.VietnamAddress) {
                                    VietnamAddress.init({
                                        provinceSelect: 'editUserProvince_' + userId,
                                        districtSelect: 'editUserDistrict_' + userId,
                                        wardSelect: 'editUserWard_' + userId,
                                        detailInput: 'editUserStreet_' + userId,
                                        fullAddressInput: 'editUserFullAddress_' + userId,
                                        previewElement: 'editUserPreview_' + userId,
                                        initialFullAddress: initialAddr
                                    });
                                }
                            });
                        });
                    });
                </script>
                <!-- CYBER V2 REVOLUTION JAVASCRIPT ENGINE -->
                <script src="${pageContext.request.contextPath}/Javascript/ui/cyber-v2-revolution.js" defer></script>
            </body>

            </html>