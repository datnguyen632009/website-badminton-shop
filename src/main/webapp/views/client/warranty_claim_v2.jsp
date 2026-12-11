<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
            <!DOCTYPE html>
            <html lang="vi">

            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Bảo Hành Laser V2 Cyber - BADMINTON SHOP 2026</title>
                <link rel="icon" type="image/svg+xml"
                    href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#x1F3F8;</text></svg>">
                <link
                    href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Roboto:wght@300;400;500;700;900&display=swap"
                    rel="stylesheet">
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
                <link rel="stylesheet"
                    href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/style.css">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/cyber-v2-revolution.css?v=20261208_3">
                <style>
                    .cyber-spotlight {
                        position: relative;
                        overflow: hidden;
                    }

                    .laser-scanner-box {
                        position: relative;
                        background: rgba(15, 23, 42, 0.8);
                        border: 1px solid rgba(16, 185, 129, 0.3);
                        border-radius: 20px;
                        padding: 1.5rem;
                        box-shadow: 0 0 25px rgba(16, 185, 129, 0.15);
                    }

                    .hud-corner {
                        position: absolute;
                        width: 14px;
                        height: 14px;
                        border-color: #10b981;
                        border-style: solid;
                    }

                    .hud-corner-tl {
                        top: 8px;
                        left: 8px;
                        border-width: 2px 0 0 2px;
                    }

                    .hud-corner-tr {
                        top: 8px;
                        right: 8px;
                        border-width: 2px 2px 0 0;
                    }

                    .hud-corner-bl {
                        bottom: 8px;
                        left: 8px;
                        border-width: 0 0 2px 2px;
                    }

                    .hud-corner-br {
                        bottom: 8px;
                        right: 8px;
                        border-width: 0 2px 2px 0;
                    }

                    .telemetry-pulse-dot {
                        width: 10px;
                        height: 10px;
                        border-radius: 50%;
                        background: #10b981;
                        display: inline-block;
                        box-shadow: 0 0 10px #10b981;
                        animation: pulseDot 1.5s infinite;
                    }

                    @keyframes pulseDot {

                        0%,
                        100% {
                            opacity: 1;
                            transform: scale(1);
                        }

                        50% {
                            opacity: 0.4;
                            transform: scale(0.85);
                        }
                    }

                    .cyber-gradient-title {
                        background: linear-gradient(135deg, #10b981 0%, #06b6d4 50%, #3b82f6 100%);
                        -webkit-background-clip: text;
                        background-clip: text;
                        -webkit-text-fill-color: transparent;
                    }

                    .quick-sample-pill {
                        background: rgba(16, 185, 129, 0.12);
                        border: 1px solid rgba(16, 185, 129, 0.3);
                        color: #10b981;
                        padding: 0.3rem 0.8rem;
                        border-radius: 50rem;
                        font-size: 0.78rem;
                        cursor: pointer;
                        transition: all 0.2s;
                    }

                    .quick-sample-pill:hover {
                        background: rgba(16, 185, 129, 0.25);
                        color: #ffffff;
                    }

                    .avatar-folded-square {
                        width: 52px;
                        height: 52px;
                        border-radius: 12px;
                        overflow: hidden;
                        background: #1e293b;
                        display: inline-flex;
                        align-items: center;
                        justify-content: center;
                    }

                    .avatar-folded-square.sm {
                        width: 44px;
                        height: 44px;
                    }
                </style>
            </head>

            <body class="cyber-body d-flex flex-column min-vh-100">
                <jsp:include page="/views/layout/header_v2.jsp" />

                <main class="container py-4 flex-grow-1 cyber-spotlight">
                    <!-- Hero Header V2 -->
                    <div class="laser-scanner-box mb-4">
                        <span class="hud-corner hud-corner-tl"></span>
                        <span class="hud-corner hud-corner-tr"></span>
                        <span class="hud-corner hud-corner-bl"></span>
                        <span class="hud-corner hud-corner-br"></span>
                        <div class="d-flex align-items-center justify-content-between flex-wrap gap-2 mb-2">
                            <div class="d-flex align-items-center gap-2">
                                <span class="telemetry-pulse-dot"></span>
                                <span class="font-mono small text-success">TELEMETRY SYSTEM ONLINE</span>
                            </div>
                            <span
                                class="badge bg-dark text-info border border-info rounded-pill px-3 py-1 font-mono">LASER
                                RADAR 2026</span>
                        </div>
                        <h1 class="h2 fw-bold cyber-gradient-title mb-2">Tra Cứu &amp; Yêu Cầu Thẩm Định Bảo Hành Laser
                        </h1>
                        <p class="text-white-50 mb-3">Hệ thống bảo hành điện tử chính hãng qua Mã Serial Khắc Laser Nón
                            Vợt độc quyền Badminton Shop.</p>

                        <div class="row g-2">
                            <div class="col-md-9">
                                <div class="input-group">
                                    <span class="input-group-text bg-dark border-secondary text-info"><i
                                            class="bi bi-upc-scan"></i></span>
                                    <input type="text" id="serialSearchInput" class="form-control cyber-input font-mono"
                                        placeholder="Nhập Mã Serial Laser hoặc Mã Đơn Hàng" value="${searchedSerial}">
                                </div>
                            </div>
                            <div class="col-md-3">
                                <button type="button" class="btn btn-cyber-primary w-100 fw-bold rounded-pill"
                                    onclick="executeLookup()">
                                    <i class="bi bi-cpu me-1"></i> Xác Nhận &amp; Điền Tự Động
                                </button>
                            </div>
                        </div>

                        <c:if test="${not empty myPurchasedRackets}">
                            <div class="d-flex align-items-center gap-2 mt-3 flex-wrap">
                                <span class="text-white-50 small">Vợt của bạn:</span>
                                <c:forEach items="${myPurchasedRackets}" var="mr" end="3">
                                    <span class="quick-sample-pill font-mono"
                                        onclick="setQuickSearch('${fn:escapeXml(mr.serialVot)}')">${fn:escapeXml(mr.serialVot)}</span>
                                </c:forEach>
                            </div>
                        </c:if>
                    </div>

                    <!-- Alert Messages Thông Báo Gửi Admin Thành Công -->
                    <c:if test="${not empty sessionScope.successMessage}">
                        <div class="alert alert-success alert-dismissible fade show rounded-4 border-0 shadow-lg mb-4 p-4 text-white"
                            role="alert"
                            style="background: rgba(16, 185, 129, 0.2); border: 1.5px solid #10b981 !important;">
                            <div class="d-flex align-items-center gap-3">
                                <div class="flex-shrink-0 text-success">
                                    <i class="bi bi-check-circle-fill fs-2"></i>
                                </div>
                                <div>
                                    <h5 class="fw-bold text-success mb-1">Đã Gửi Hồ Sơ Bảo Hành Cho Admin &amp; Kỹ Thuật
                                        Viên Thành Công!</h5>
                                    <p class="mb-0 text-white-50 small">${sessionScope.successMessage}</p>
                                </div>
                            </div>
                            <button type="button" class="btn-close btn-close-white" data-bs-dismiss="alert"></button>
                        </div>
                        <c:remove var="successMessage" scope="session" />
                    </c:if>
                    <c:if test="${not empty sessionScope.errorMessage}">
                        <div class="alert alert-danger alert-dismissible fade show rounded-4 border-0 shadow-lg mb-4 p-4 text-white"
                            role="alert"
                            style="background: rgba(239, 68, 68, 0.2); border: 1.5px solid #ef4444 !important;">
                            <div class="d-flex align-items-center gap-3">
                                <i class="bi bi-exclamation-triangle-fill fs-2 text-danger"></i>
                                <div>
                                    <h5 class="fw-bold text-danger mb-1">Lỗi Gửi Yêu Cầu!</h5>
                                    <p class="mb-0 text-white-50 small">${sessionScope.errorMessage}</p>
                                </div>
                            </div>
                            <button type="button" class="btn-close btn-close-white" data-bs-dismiss="alert"></button>
                        </div>
                        <c:remove var="errorMessage" scope="session" />
                    </c:if>

                    <c:set var="dispUser" value="${not empty sessionScope.user ? sessionScope.user : customerUser}" />
                    <c:set var="dispEmail" value="${not empty dispUser.email ? dispUser.email : ''}" />
                    <c:set var="dispName" value="${not empty dispUser.hoTen ? dispUser.hoTen : 'Khách Hàng'}" />
                    <c:set var="dispMaKH" value="${not empty dispUser.maKhachHang ? dispUser.maKhachHang : '--'}" />
                    <c:set var="dispPhone" value="${not empty dispUser.soDienThoai ? dispUser.soDienThoai : '--'}" />
                    <c:set var="dispCccd" value="${not empty dispUser.cccd ? dispUser.cccd : '--'}" />
                    <c:set var="dispMst" value="${not empty dispUser.maSoThue ? dispUser.maSoThue : '--'}" />
                    <c:set var="dispAddress" value="${not empty dispUser.diaChi ? dispUser.diaChi : '--'}" />
                    <c:set var="dispPoints" value="${not empty dispUser.diemThuong ? dispUser.diemThuong : 0}" />
                    <c:set var="dispAvatar" value="${not empty dispUser.avatarUrl ? dispUser.avatarUrl : 'assets/img/profile/default-avatar.svg'}" />

                    <form action="${pageContext.request.contextPath}/warranty/claim" method="POST"
                        id="warrantyClaimForm">
                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}">
                        <input type="hidden" name="maBaoHanh" id="formMaBaoHanh" value="${warrantyResult.maBaoHanh}">
                        <input type="hidden" name="maDonHang" id="formMaDonHang" value="${warrantyResult.maDonHang}">
                        <input type="hidden" name="maDinhDanhDH" id="formMaDinhDanhDh"
                            value="${warrantyResult.maDinhDanhDH}">
                        <input type="hidden" name="tenSanPham" id="formTenSanPhamHidden"
                            value="${warrantyResult.tenSanPham}">
                        <input type="hidden" name="lyDoBaoHanh" id="formLyDoBaoHanh">

                        <div class="row g-4">
                            <!-- Cột trái: Card Nhận Diện -->
                            <div class="col-lg-5">
                                <!-- Logo & Hình Ảnh Sản Phẩm Vợt -->
                                <div class="cyber-glass-panel p-4 mb-4 text-center position-relative"
                                    id="productCardPreviewBox">
                                    <div class="d-flex justify-content-between align-items-center mb-3">
                                        <span class="text-secondary small text-uppercase font-mono">Logo &amp; Hình Ảnh Sản Phẩm Vợt</span>
                                        <span class="badge bg-secondary rounded-pill" id="previewBadge">
                                            <i class="bi bi-clock-history"></i> CHỜ NHẬN DIỆN
                                        </span>
                                    </div>
                                    <div class="my-3">
                                        <img id="productImagePreview"
                                            src="${pageContext.request.contextPath}/assets/img/products/default-racket.png"
                                            alt="Vợt Cầu Lông" class="img-fluid rounded-3"
                                            style="max-height: 180px; object-fit: contain;">
                                    </div>
                                    <h5 class="fw-bold text-white mb-1" id="productName">[Chờ Xác Nhận Mã Serial / Đơn Hàng]</h5>
                                    <div class="badge bg-info-subtle text-info border border-info font-mono mt-1"
                                        id="productBrandBadge">Thương hiệu: Chờ xác nhận</div>
                                </div>

                                <!-- Thời Gian & Tình Trạng Bảo Hành -->
                                <div class="cyber-glass-panel p-4 mb-4" id="warrantyTimeBox">
                                    <h6 class="fw-bold text-white mb-3"><i class="bi bi-shield-check me-2 text-info"></i>Thời Gian &amp; Tình Trạng Bảo Hành</h6>
                                    <div class="d-flex justify-content-between mb-2">
                                        <span class="text-secondary">Ngày kích hoạt:</span>
                                        <span class="font-mono text-white" id="warrantyActiveDate">--/--/----</span>
                                    </div>
                                    <div class="d-flex justify-content-between mb-2">
                                        <span class="text-secondary">Hạn bảo hành:</span>
                                        <span class="font-mono text-success fw-bold"
                                            id="warrantyExpireDate">--/--/----</span>
                                    </div>
                                    <div class="d-flex justify-content-between">
                                        <span class="text-secondary">Trạng thái:</span>
                                        <span class="badge bg-secondary rounded-pill" id="warrantyStatusBadge">Chờ tra
                                            cứu</span>
                                    </div>
                                </div>

                                <!-- Khách hàng nhận diện -->
                                <div class="cyber-glass-panel p-3 d-flex align-items-center gap-3 mb-4">
                                    <div class="avatar-folded-square sm">
                                        <img src="${pageContext.request.contextPath}/${dispAvatar}" id="formUserAvatar"
                                            alt="Avatar" class="w-100 h-100 object-fit-cover"
                                            onerror="this.src='${pageContext.request.contextPath}/assets/img/profile/default-avatar.svg'">
                                    </div>
                                    <div class="flex-grow-1 overflow-hidden">
                                        <div class="d-flex align-items-center gap-2">
                                            <span class="fw-bold text-white text-truncate"
                                                id="customerNameHeader">${dispName}</span>
                                            <span
                                                class="badge bg-success-subtle text-success border border-success font-mono"
                                                id="formCustomerIdBadge">${dispMaKH}</span>
                                        </div>
                                        <small class="text-secondary font-mono d-block text-truncate"
                                            id="customerEmailHeader">${dispEmail}</small>
                                    </div>
                                </div>

                                <!-- Cụm Hồ Sơ Khách Hàng 360° & Đặc Quyền Cyber (Triệt tiêu khoảng trống thừa) -->
                                <div class="cyber-glass-panel p-3 mb-4">
                                    <div class="border-bottom border-light-subtle pb-2 mb-3">
                                        <h6 class="fw-bold text-white mb-0"><i
                                                class="bi bi-person-vcard me-2 text-info"></i>Hồ Sơ Khách Hàng &amp;
                                            Định Danh 360°</h6>
                                    </div>
                                    <div
                                        class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-secondary-subtle">
                                        <span class="text-secondary small"><i
                                                class="bi bi-telephone me-1 text-info"></i>Số điện thoại:</span>
                                        <span class="fw-bold font-mono text-white" id="c360Phone">${dispPhone}</span>
                                    </div>
                                    <div
                                        class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-secondary-subtle">
                                        <span class="text-secondary small"><i
                                                class="bi bi-card-heading me-1 text-info"></i>Số CCCD / ĐD:</span>
                                        <span class="fw-bold font-mono text-white" id="c360Cccd">${dispCccd}</span>
                                    </div>
                                    <div
                                        class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-secondary-subtle">
                                        <span class="text-secondary small"><i
                                                class="bi bi-receipt me-1 text-info"></i>Mã số thuế (MST):</span>
                                        <span class="fw-bold font-mono text-info" id="c360Mst">${dispMst}</span>
                                    </div>
                                    <div class="mb-2 pb-2 border-bottom border-secondary-subtle">
                                        <span class="text-secondary small d-block mb-1"><i
                                                class="bi bi-geo-alt me-1 text-info"></i>Địa chỉ thường trú:</span>
                                        <span class="small text-white-50" id="c360Address">${dispAddress}</span>
                                    </div>
                                    <div
                                        class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-secondary-subtle">
                                        <span class="text-secondary small"><i
                                                class="bi bi-gem me-1 text-warning"></i>Hạng thành viên:</span>
                                        <span
                                            class="badge bg-warning-subtle text-warning border border-warning-subtle font-mono">
                                            <i class="bi bi-star-fill text-warning me-1"></i>VIP Diamond
                                        </span>
                                    </div>
                                    <div class="d-flex justify-content-between align-items-center">
                                        <span class="text-secondary small"><i
                                                class="bi bi-coin me-1 text-success"></i>Điểm thưởng:</span>
                                        <strong class="text-success font-mono" id="c360Points">${dispPoints}
                                            điểm</strong>
                                    </div>
                                </div>

                                <!-- Quy Trình & Cam Kết Thẩm Định Bảo Hành Chính Hãng 2026 -->
                                <div class="cyber-glass-panel p-3 mb-4"
                                    style="border: 1px solid rgba(16, 185, 129, 0.4) !important;">
                                    <div class="border-bottom border-light-subtle pb-2 mb-3">
                                        <h6 class="fw-bold text-success mb-0"><i class="bi bi-shield-check me-2"></i>Quy Trình &amp; Cam Kết Bảo Hành Chính Hãng</h6>
                                    </div>
                                    <div class="d-flex gap-2.5 mb-2.5 align-items-start">
                                        <span class="badge rounded-circle bg-success text-white p-1"
                                            style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">1</span>
                                        <div class="small">
                                            <strong class="text-white">Nhận Diện Serial Laser:</strong> Khắc chìm nón
                                            vợt chống làm giả 100%.
                                        </div>
                                    </div>
                                    <div class="d-flex gap-2.5 mb-2.5 align-items-start">
                                        <span class="badge rounded-circle bg-success text-white p-1"
                                            style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">2</span>
                                        <div class="small">
                                            <strong class="text-white">Giám Định Nứt Gãy:</strong> Kỹ thuật viên kiểm
                                            tra trực tiếp trong 2-4h.
                                        </div>
                                    </div>
                                    <div class="d-flex gap-2.5 mb-2.5 align-items-start">
                                        <span class="badge rounded-circle bg-success text-white p-1"
                                            style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">3</span>
                                        <div class="small">
                                            <strong class="text-white">Đổi Mới 1:1:</strong> Áp dụng lỗi sản xuất chính
                                            hãng Yonex, Victor, Li-Ning...
                                        </div>
                                    </div>
                                    <div class="d-flex gap-2.5 align-items-start">
                                        <span class="badge rounded-circle bg-success text-white p-1"
                                            style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">4</span>
                                        <div class="small">
                                            <strong class="text-white">Giao Tận Nơi 34 Tỉnh:</strong> Vận chuyển hỏa tốc
                                            hoàn trả miễn phí.
                                        </div>
                                    </div>
                                    <div
                                        class="p-2.5 rounded-3 bg-dark-subtle border border-secondary-subtle mt-3 d-flex align-items-center justify-content-between">
                                        <span class="small text-secondary"><i
                                                class="bi bi-headset me-1 text-info"></i>Kỹ Thuật Viên:</span>
                                        <span class="fw-bold text-success font-mono">0914.340.309</span>
                                    </div>
                                </div>
                            </div>

                            <!-- Cột phải: Form thẩm định -->
                            <div class="col-lg-7">
                                <div class="cyber-glass-panel p-4">
                                    <h5 class="fw-bold text-white mb-4"><i
                                            class="bi bi-clipboard2-pulse me-2 text-info"></i>Thông Tin Thẩm Định Bảo
                                        Hành</h5>

                                    <!-- Mã Serial Khắc Laser Nón Vợt -->
                                    <div class="mb-3">
                                        <label class="form-label text-white fw-bold">Mã Serial Khắc Laser Nón Vợt <span
                                                class="text-danger">*</span></label>
                                        <input type="text" class="form-control cyber-input font-mono" name="serialVot"
                                            id="formSerialVot" readonly placeholder="Mã serial laser sau khi xác nhận"
                                            required>
                                    </div>

                                    <!-- Mã DH_ tên Sản phẩm -->
                                    <div class="mb-3">
                                        <label class="form-label text-white fw-bold">Mã DH_ tên Sản phẩm <span
                                                class="text-danger">*</span></label>
                                        <input type="text" class="form-control cyber-input" name="maDonHangTenSP"
                                            id="formMaDonHangTenSp" readonly
                                            placeholder="Mã DH_ tên Sản phẩm sẽ tự động hiển thị" required>
                                    </div>

                                    <!-- Họ tên & SĐT -->
                                    <div class="row g-3 mb-3">
                                        <div class="col-md-6">
                                            <label class="form-label text-white fw-bold">Họ và Tên</label>
                                            <input type="text" class="form-control cyber-input" name="hoTen"
                                                id="formHoTen" readonly placeholder="Họ tên khách hàng">
                                        </div>
                                        <div class="col-md-6">
                                            <label class="form-label text-white fw-bold">Số Điện Thoại</label>
                                            <input type="text" class="form-control cyber-input font-mono"
                                                name="soDienThoai" id="formSoDienThoai" readonly
                                                placeholder="Số điện thoại liên hệ">
                                        </div>
                                    </div>

                                    <!-- CCCD & MST -->
                                    <div class="row g-3 mb-3">
                                        <div class="col-md-6">
                                            <label class="form-label text-white fw-bold">Số CCCD / Định Danh</label>
                                            <input type="text" class="form-control cyber-input font-mono" name="cccd"
                                                id="formCccd" readonly placeholder="Số CCCD">
                                        </div>
                                        <div class="col-md-6">
                                            <label class="form-label text-white fw-bold">Mã Số Thuế Cá Nhân
                                                (MST)</label>
                                            <input type="text" class="form-control cyber-input font-mono"
                                                name="maSoThue" id="formMaSoThue" readonly
                                                placeholder="Mã số thuế cá nhân">
                                        </div>
                                    </div>

                                    <!-- Địa chỉ 34 tỉnh -->
                                    <div class="mb-3">
                                        <label class="form-label text-white fw-bold">Địa Chỉ Giao Nhận Cây Vợt Bảo
                                            Hành</label>
                                        <div class="row g-2 mb-2">
                                            <div class="col-md-4">
                                                <select id="warrantyProvince" name="province"
                                                    class="form-select cyber-input">
                                                    <option value="">-- Tỉnh / TP --</option>
                                                </select>
                                            </div>
                                            <div class="col-md-4">
                                                <select id="warrantyDistrict" name="district"
                                                    class="form-select cyber-input">
                                                    <option value="">-- Quận / Huyện --</option>
                                                </select>
                                            </div>
                                            <div class="col-md-4">
                                                <select id="warrantyWard" name="ward" class="form-select cyber-input">
                                                    <option value="">-- Phường / Xã --</option>
                                                </select>
                                            </div>
                                        </div>
                                        <input type="text" class="form-control cyber-input" name="fullAddress"
                                            id="warrantyFullAddress" placeholder="Địa chỉ chi tiết (Số nhà, đường...)">
                                    </div>

                                    <!-- Mô tả hư hỏng -->
                                    <div class="mb-3">
                                        <div class="d-flex justify-content-between align-items-center mb-1">
                                            <label class="form-label text-white fw-bold mb-0">Mô Tả Vết Nứt / Gãy <span
                                                    class="text-danger">*</span></label>
                                            <span class="badge bg-warning-subtle text-warning font-mono small">Quý khách chỉ cần nhập ô này</span>
                                        </div>
                                        <textarea class="form-control cyber-input" name="moTaLoi" id="formMoTaLoi"
                                            rows="3"
                                            placeholder="Mô tả cụ thể vị trí vết nứt/gãy trên khung hoặc đũa vợt"
                                            required></textarea>
                                    </div>

                                    <!-- Cam kết chính hãng -->
                                    <div class="form-check mb-4 p-3 rounded-3"
                                        style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(255,255,255,0.1);">
                                        <input class="form-check-input ms-0 me-2" type="checkbox" id="camKetV2"
                                            required>
                                        <label class="form-check-label text-secondary small" for="camKetV2">
                                            Tôi cam kết cây vợt trên là chính hãng mua tại hệ thống BADMINTON SHOP và tình trạng nứt/gãy không xuất phát từ việc đập vợt, cạch vợt với đồng đội.
                                        </label>
                                    </div>

                                    <div class="p-3 rounded-3"
                                        style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(56, 189, 248, 0.25);">
                                        <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
                                            <div class="text-start">
                                                <div class="fw-bold text-info small"><i
                                                        class="bi bi-shield-check text-success me-1"></i> Gửi trực tiếp
                                                    đến Admin &amp; Kỹ thuật viên Smash</div>
                                                <div class="text-white-50" style="font-size: 0.75rem;">Hồ sơ kèm mô tả
                                                    vết nứt sẽ được lưu vào hệ thống để kỹ thuật viên tiếp nhận xử lý
                                                    tại <strong>/admin/warranty</strong>.</div>
                                            </div>
                                            <button type="submit"
                                                class="btn btn-cyber-primary px-4 py-2.5 rounded-pill fw-bold shadow-sm"
                                                id="btnSubmitClaim">
                                                <i class="bi bi-send-check-fill me-1"></i> Gửi Yêu Cầu Cho Admin
                                            </button>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </form>
                </main>

                <jsp:include page="/views/layout/footer_v2.jsp" />
                <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/vietnam-address.js"></script>
                <script src="${pageContext.request.contextPath}/Javascript/ui/cyber-v2-revolution.js"></script>
                <script>
                    var warrantyAddressSelector = null;
                    document.addEventListener('DOMContentLoaded', function () {
                        if (typeof VietnamAddressSelector !== 'undefined') {
                            warrantyAddressSelector = new VietnamAddressSelector({
                                provinceSelect: 'warrantyProvince',
                                districtSelect: 'warrantyDistrict',
                                wardSelect: 'warrantyWard',
                                fullAddressInput: 'warrantyFullAddress'
                            });
                        }

                        // Tự động kích hoạt tra cứu nếu có tham số serial/orderId trên URL
                        var searchInput = document.getElementById('serialSearchInput');
                        if (searchInput && searchInput.value && searchInput.value.trim() !== '') {
                            executeLookup();
                        }

                        var claimForm = document.getElementById('warrantyClaimForm');
                        if (claimForm) {
                            claimForm.addEventListener('submit', function () {
                                var moTa = document.getElementById('formMoTaLoi') ? document.getElementById('formMoTaLoi').value : '';
                                if (document.getElementById('formLyDoBaoHanh')) {
                                    document.getElementById('formLyDoBaoHanh').value = moTa;
                                }
                            });
                        }
                    });

                    function setQuickSearch(serial) {
                        var input = document.getElementById('serialSearchInput');
                        if (input) {
                            input.value = serial;
                            executeLookup();
                        }
                    }

                    function executeLookup() {
                        var val = document.getElementById('serialSearchInput').value.trim();
                        if (!val) {
                            alert('Vui lòng nhập Mã Serial Laser hoặc Mã Đơn Hàng!');
                            return;
                        }
                        var urlParams = new URLSearchParams(window.location.search);
                        var orderId = urlParams.get('orderId') || '';
                        var fetchUrl = '${pageContext.request.contextPath}/warranty/lookup-api?query=' + encodeURIComponent(val);
                        if (orderId) {
                            fetchUrl += '&orderId=' + encodeURIComponent(orderId);
                        }
                        fetch(fetchUrl)
                            .then(function (res) { return res.json(); })
                            .then(function (data) {
                                var w = data ? (data.warranty || (data.success ? data : null)) : null;
                                if (w && (data.success || data.found)) {
                                    executeAutoFill(w);
                                } else {
                                    alert((data && data.message) ? data.message : 'Không tìm thấy dữ liệu bảo hành.');
                                }
                            })
                            .catch(function (err) {
                                console.error('Lookup error:', err);
                            });
                    }

                    function executeAutoFill(w) {
                        if (!w) return;
                        document.getElementById('formMaBaoHanh').value = w.maBaoHanh || '';
                        if (document.getElementById('formMaDonHang')) document.getElementById('formMaDonHang').value = w.maDonHang || '';
                        if (document.getElementById('formMaDinhDanhDh')) document.getElementById('formMaDinhDanhDh').value = w.maDinhDanhDH || ('DH' + (w.maDonHang || '') + '_' + (w.tenSanPham || ''));
                        if (document.getElementById('formTenSanPhamHidden')) document.getElementById('formTenSanPhamHidden').value = w.tenSanPham || '';
                        document.getElementById('formSerialVot').value = w.serialVot || '';
                        document.getElementById('formMaDonHangTenSp').value = 'ĐH#' + (w.maDonHang || '') + ' - ' + (w.tenSanPham || '');
                        document.getElementById('productName').innerText = w.tenSanPham || 'Vợt Cầu Lông';
                        document.getElementById('productBrandBadge').innerText = 'Thương hiệu: ' + (w.thuongHieu || 'Chính Hãng');

                        if (w.anhSanPham) {
                            document.getElementById('productImagePreview').src = '${pageContext.request.contextPath}/' + w.anhSanPham;
                        }

                        document.getElementById('customerNameHeader').innerText = w.hoTenKhachHang || 'Khách Hàng';
                        var emailVal = w.emailKhachHang || w.email || '';
                        var emailHeaderEl = document.getElementById('customerEmailHeader');
                        if (emailHeaderEl) emailHeaderEl.innerText = emailVal;

                        document.getElementById('formHoTen').value = w.hoTenKhachHang || '';
                        document.getElementById('formSoDienThoai').value = w.soDienThoai || '';
                        document.getElementById('formCccd').value = w.cccd || '';
                        document.getElementById('formMaSoThue').value = w.maSoThue || '';
                        document.getElementById('formCustomerIdBadge').innerText = w.maKhachHangHienThi || (w.maKhachHang > 0 ? ('KH' + String(w.maKhachHang).padStart(5, '0')) : '--');

                        if (w.avatarKhachHang) {
                            document.getElementById('formUserAvatar').src = '${pageContext.request.contextPath}/' + w.avatarKhachHang;
                        }

                        // Đồng bộ sang Cụm Thông Tin Khách Hàng 360° bên cột trái
                        var cPhone = document.getElementById('c360Phone');
                        if (cPhone && w.soDienThoai) cPhone.innerText = w.soDienThoai;
                        var cCccd = document.getElementById('c360Cccd');
                        if (cCccd && w.cccd) cCccd.innerText = w.cccd;
                        var cMst = document.getElementById('c360Mst');
                        if (cMst && w.maSoThue) cMst.innerText = w.maSoThue;
                        var cAddr = document.getElementById('c360Address');
                        if (cAddr && (w.diaChiGiaoHang || w.diaChi)) cAddr.innerText = w.diaChiGiaoHang || w.diaChi;

                        document.getElementById('warrantyActiveDate').innerText = w.ngayKichHoat || '--/--/----';
                        document.getElementById('warrantyExpireDate').innerText = w.ngayHetHan || '--/--/----';
                        document.getElementById('warrantyStatusBadge').className = 'badge bg-success rounded-pill';
                        document.getElementById('warrantyStatusBadge').innerText = w.trangThai || 'HỢP LỆ';
                        document.getElementById('previewBadge').className = 'badge bg-success text-white fw-bold rounded-pill px-3 py-1';
                        document.getElementById('previewBadge').innerHTML = '<i class="bi bi-shield-fill-check"></i> ĐÃ NHẬN DIỆN';

                        var diaChiVal = w.diaChiGiaoHang || w.diaChi || '';
                        if (diaChiVal) {
                            document.getElementById('warrantyFullAddress').value = diaChiVal;
                            if (warrantyAddressSelector && typeof warrantyAddressSelector.tryPrepopulate === 'function') {
                                warrantyAddressSelector.tryPrepopulate(diaChiVal, true);
                            }
                        }

                        document.getElementById('btnSubmitClaim').disabled = false;
                    }
                </script>
            </body>

            </html>