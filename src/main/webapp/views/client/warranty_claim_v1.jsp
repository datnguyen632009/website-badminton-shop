<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Yêu Cầu Bảo Hành Điện Tử Laser - BADMINTON SHOP</title>
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#x1F3F8;</text></svg>">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Roboto:wght@300;400;500;700;900&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/style.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css">
    <style>
        .warranty-hero-banner {
            background: linear-gradient(135deg, #059669 0%, #047857 50%, #064e3b 100%);
            border-radius: 24px;
            padding: 2.5rem 2rem;
            color: #ffffff;
            margin-bottom: 2rem;
            box-shadow: 0 15px 35px -10px rgba(5, 150, 105, 0.4);
        }
        .search-glass-box {
            background: #ffffff;
            border-radius: 20px;
            padding: 1.75rem;
            box-shadow: 0 10px 25px -5px rgba(0,0,0,0.06);
            border: 1px solid #e2e8f0;
            margin-bottom: 2rem;
        }
        .avatar-folded-square {
            width: 52px;
            height: 52px;
            border-radius: 12px;
            overflow: hidden;
            position: relative;
            background: #e2e8f0;
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }
        .avatar-folded-square.sm {
            width: 44px;
            height: 44px;
        }
        .vibe-floating-dock {
            background: #ffffff;
            border-radius: 16px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        }
        .warranty-badge-wait {
            background: rgba(245, 158, 11, 0.15);
            color: #d97706;
            font-weight: 700;
            border-radius: 50rem;
            padding: 0.35rem 0.85rem;
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
        }
    </style>
</head>
<body class="d-flex flex-column min-vh-100">
    <jsp:include page="/views/layout/header_v1.jsp" />

    <main class="container py-4 flex-grow-1">
        <!-- Hero Banner -->
        <div class="warranty-hero-banner position-relative overflow-hidden">
            <div class="row align-items-center">
                <div class="col-lg-8">
                    <span class="badge bg-white text-success fw-bold px-3 py-1.5 rounded-pill mb-2">BẢO HÀNH LASER 2026</span>
                    <h1 class="h2 fw-bold text-white mb-2">Tra Cứu &amp; Yêu Cầu Thẩm Định Bảo Hành Điện Tử</h1>
                    <p class="text-white-50 mb-0">Nhập Mã Serial Khắc Laser Nón Vợt hoặc Mã Đơn Hàng để tự động kích hoạt tra cứu thông tin bảo hành chính hãng.</p>
                </div>
            </div>
        </div>

        <!-- Tra cứu nhanh -->
        <div class="search-glass-box">
            <h5 class="fw-bold mb-3 text-dark"><i class="bi bi-search me-2 text-success"></i>Tra Cứu Mã Serial Laser Nón Vợt</h5>
            <div class="row g-2">
                <div class="col-md-9">
                    <div class="input-group">
                        <span class="input-group-text bg-light border-end-0"><i class="bi bi-upc-scan text-muted"></i></span>
                        <input type="text" id="serialSearchInputV1" class="form-control font-mono" placeholder="Nhập Mã Serial Laser (VD: YNX-2026-DH1014-P5-01-8921) hoặc Mã ĐH" value="${searchedSerial}">
                    </div>
                </div>
                <div class="col-md-3">
                    <button type="button" class="btn btn-success w-100 fw-bold rounded-pill" onclick="executeLookupV1()">
                        <i class="bi bi-check-circle-fill me-1"></i> Xác Nhận &amp; Điền Tự Động
                    </button>
                </div>
            </div>
            <div class="mt-2 text-muted small">
                <span class="badge bg-light text-dark border me-1">Gợi ý</span> Click chọn cây vợt đã mua bên dưới hoặc nhập trực tiếp.
            </div>
        </div>

        <!-- Alert Messages Thông Báo Gửi Admin Thành Công -->
        <c:if test="${not empty sessionScope.successMessage}">
            <div class="alert alert-success alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4 p-4" role="alert" style="background: #ecfdf5; border: 1.5px solid #a7f3d0 !important;">
                <div class="d-flex align-items-center gap-3">
                    <div class="flex-shrink-0 text-success">
                        <i class="bi bi-check-circle-fill fs-2"></i>
                    </div>
                    <div>
                        <h5 class="fw-bold text-success mb-1">Đã Gửi Hồ Sơ Bảo Hành Cho Admin &amp; Kỹ Thuật Viên Thành Công!</h5>
                        <p class="mb-0 text-dark small">${sessionScope.successMessage}</p>
                    </div>
                </div>
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            </div>
            <c:remove var="successMessage" scope="session" />
        </c:if>
        <c:if test="${not empty sessionScope.errorMessage}">
            <div class="alert alert-danger alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4 p-4" role="alert">
                <div class="d-flex align-items-center gap-3">
                    <i class="bi bi-exclamation-triangle-fill fs-2 text-danger"></i>
                    <div>
                        <h5 class="fw-bold text-danger mb-1">Lỗi Gửi Yêu Cầu!</h5>
                        <p class="mb-0 text-dark small">${sessionScope.errorMessage}</p>
                    </div>
                </div>
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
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

        <form action="${pageContext.request.contextPath}/warranty/claim" method="POST" id="warrantyClaimFormV1">
            <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}">
            <input type="hidden" name="maBaoHanh" id="formMaBaoHanhV1" value="${warrantyResult.maBaoHanh}">
            <input type="hidden" name="maDonHang" id="formMaDonHangV1" value="${warrantyResult.maDonHang}">
            <input type="hidden" name="maDinhDanhDH" id="formMaDinhDanhDhV1" value="${warrantyResult.maDinhDanhDH}">
            <input type="hidden" name="tenSanPham" id="formTenSanPhamHiddenV1" value="${warrantyResult.tenSanPham}">
            <input type="hidden" name="lyDoBaoHanh" id="formLyDoBaoHanhV1">

            <div class="row g-4">
                <!-- Cột trái: Thông tin nhận diện & Sản phẩm -->
                <div class="col-lg-5">
                    <!-- Card Sản Phẩm & Laser -->
                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                        <div class="card-header bg-white border-bottom py-3">
                            <h6 class="fw-bold mb-0 text-dark"><i class="bi bi-box-seam me-2 text-success"></i>Logo &amp; Hình Ảnh Sản Phẩm Vợt</h6>
                        </div>
                        <div class="card-body p-4 text-center">
                            <div class="mb-3">
                                <span class="warranty-badge-wait" id="previewBadgeV1">
                                    <i class="bi bi-clock-history"></i> CHỜ NHẬN DIỆN
                                </span>
                            </div>
                            <div class="my-3 text-center">
                                <img id="productImagePreviewV1" src="${pageContext.request.contextPath}/assets/img/products/default-racket.png" alt="Vợt Cầu Lông" class="img-fluid rounded-3" style="max-height: 180px; object-fit: contain;">
                            </div>
                            <h5 class="fw-bold mb-1" id="productNameV1">[Chờ Xác Nhận Mã Serial / Đơn Hàng]</h5>
                            <div class="text-muted small mb-2 font-mono" id="productBrandV1">Thương hiệu: Chờ xác nhận</div>
                        </div>
                    </div>

                    <!-- Thời Gian Bảo Hành -->
                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                        <div class="card-header bg-white border-bottom py-3">
                            <h6 class="fw-bold mb-0 text-dark"><i class="bi bi-calendar-check me-2 text-success"></i>Thời Gian &amp; Tình Trạng Bảo Hành</h6>
                        </div>
                        <div class="card-body p-4">
                            <div class="d-flex justify-content-between mb-2">
                                <span class="text-muted">Ngày kích hoạt:</span>
                                <span class="fw-bold font-mono" id="warrantyActiveDateV1">--/--/----</span>
                            </div>
                            <div class="d-flex justify-content-between mb-2">
                                <span class="text-muted">Hạn bảo hành:</span>
                                <span class="fw-bold font-mono text-success" id="warrantyExpireDateV1">--/--/----</span>
                            </div>
                            <div class="d-flex justify-content-between">
                                <span class="text-muted">Trạng thái bảo hành:</span>
                                <span class="badge bg-secondary rounded-pill" id="warrantyStatusBadgeV1">Chờ tra cứu</span>
                            </div>
                        </div>
                    </div>

                    <!-- Khách hàng xác nhận -->
                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                        <div class="card-body p-3 d-flex align-items-center gap-3">
                            <div class="avatar-folded-square sm">
                                <img src="${pageContext.request.contextPath}/${dispAvatar}" id="customerAvatarV1" alt="Avatar" class="w-100 h-100 object-fit-cover" onerror="this.src='${pageContext.request.contextPath}/assets/img/profile/default-avatar.svg'">
                            </div>
                            <div class="flex-grow-1 overflow-hidden">
                                <div class="d-flex align-items-center gap-2">
                                    <span class="fw-bold text-dark text-truncate" id="customerNameHeaderV1">${dispName}</span>
                                    <span class="badge bg-success-subtle text-success border border-success-subtle font-mono" id="formCustomerIdBadgeV1">${dispMaKH}</span>
                                </div>
                                <small class="text-muted font-mono d-block text-truncate" id="customerEmailHeaderV1">${dispEmail}</small>
                            </div>
                        </div>
                    </div>

                    <!-- Cụm Thông Tin Khách Hàng 360° (Triệt tiêu khoảng trống thừa, bố cục cân đối) -->
                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                        <div class="card-header bg-white border-bottom py-3">
                            <h6 class="fw-bold mb-0 text-dark"><i class="bi bi-person-vcard me-2 text-success"></i>Hồ Sơ Khách Hàng &amp; Định Danh 360°</h6>
                        </div>
                        <div class="card-body p-3">
                            <div class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-light">
                                <span class="text-muted small"><i class="bi bi-telephone me-1 text-success"></i>Số điện thoại:</span>
                                <span class="fw-bold font-mono text-dark" id="c360PhoneV1">${dispPhone}</span>
                            </div>
                            <div class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-light">
                                <span class="text-muted small"><i class="bi bi-card-heading me-1 text-success"></i>Số CCCD / ĐD:</span>
                                <span class="fw-bold font-mono text-dark" id="c360CccdV1">${dispCccd}</span>
                            </div>
                            <div class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-light">
                                <span class="text-muted small"><i class="bi bi-receipt me-1 text-success"></i>Mã số thuế (MST):</span>
                                <span class="fw-bold font-mono text-success" id="c360MstV1">${dispMst}</span>
                            </div>
                            <div class="mb-2 pb-2 border-bottom border-light">
                                <span class="text-muted small d-block mb-1"><i class="bi bi-geo-alt me-1 text-success"></i>Địa chỉ thường trú:</span>
                                <span class="small text-dark fw-medium" id="c360AddressV1">${dispAddress}</span>
                            </div>
                            <div class="d-flex justify-content-between align-items-center mb-2 pb-2 border-bottom border-light">
                                <span class="text-muted small"><i class="bi bi-gem me-1 text-warning"></i>Hạng thành viên:</span>
                                <span class="badge bg-warning-subtle text-warning-emphasis border border-warning-subtle rounded-pill px-2.5 py-1">
                                    <i class="bi bi-star-fill text-warning me-1"></i>VIP Diamond
                                </span>
                            </div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="text-muted small"><i class="bi bi-coin me-1 text-success"></i>Điểm tích lũy:</span>
                                <strong class="text-success font-mono" id="c360PointsV1">${dispPoints} điểm</strong>
                            </div>
                        </div>
                    </div>

                    <!-- Quy Trình & Cam Kết Thẩm Định Bảo Hành Chính Hãng 2026 -->
                    <div class="card border-0 shadow-sm rounded-4 mb-4" style="background: linear-gradient(180deg, #ffffff 0%, #f0fdf4 100%); border: 1.5px solid #a7f3d0 !important;">
                        <div class="card-header bg-transparent border-bottom py-3" style="border-color: #d1fae5 !important;">
                            <h6 class="fw-bold mb-0 text-success"><i class="bi bi-shield-check me-2"></i>Quy Trình &amp; Cam Kết Bảo Hành Chính Hãng</h6>
                        </div>
                        <div class="card-body p-3">
                            <div class="d-flex gap-2.5 mb-2.5 align-items-start">
                                <span class="badge rounded-circle bg-success text-white p-1" style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">1</span>
                                <div class="small">
                                    <strong class="text-dark">Nhận Diện Serial Laser:</strong> Khắc chìm nón vợt chống làm giả 100%.
                                </div>
                            </div>
                            <div class="d-flex gap-2.5 mb-2.5 align-items-start">
                                <span class="badge rounded-circle bg-success text-white p-1" style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">2</span>
                                <div class="small">
                                    <strong class="text-dark">Giám Định Nứt Gãy:</strong> Kỹ thuật viên kiểm tra trực tiếp trong 2-4h.
                                </div>
                            </div>
                            <div class="d-flex gap-2.5 mb-2.5 align-items-start">
                                <span class="badge rounded-circle bg-success text-white p-1" style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">3</span>
                                <div class="small">
                                    <strong class="text-dark">Đổi Mới 1:1:</strong> Áp dụng lỗi sản xuất chính hãng Yonex, Victor, Li-Ning...
                                </div>
                            </div>
                            <div class="d-flex gap-2.5 align-items-start">
                                <span class="badge rounded-circle bg-success text-white p-1" style="width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.72rem;">4</span>
                                <div class="small">
                                    <strong class="text-dark">Giao Tận Nơi 34 Tỉnh:</strong> Vận chuyển hỏa tốc hoàn trả miễn phí.
                                </div>
                            </div>
                            <div class="p-2.5 rounded-3 bg-white border mt-3 d-flex align-items-center justify-content-between shadow-xs">
                                <span class="small text-muted"><i class="bi bi-headset me-1 text-success"></i>Kỹ Thuật Viên:</span>
                                <span class="fw-bold text-success font-mono">0914.340.309</span>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Cột phải: Form chi tiết -->
                <div class="col-lg-7">
                    <div class="card border-0 shadow-sm rounded-4 p-4">
                        <h5 class="fw-bold mb-4 text-dark"><i class="bi bi-shield-check me-2 text-success"></i>Thông Tin Thẩm Định Bảo Hành</h5>

                        <!-- Mã Serial Khắc Laser Nón Vợt -->
                        <div class="mb-3">
                            <label class="form-label fw-bold">Mã Serial Khắc Laser Nón Vợt <span class="text-danger">*</span></label>
                            <input type="text" class="form-control font-mono" name="serialVot" id="formSerialVotV1" readonly placeholder="Mã serial laser sau khi xác nhận" required>
                        </div>

                        <!-- Mã DH_ tên Sản phẩm -->
                        <div class="mb-3">
                            <label class="form-label fw-bold">Mã DH_ tên Sản phẩm <span class="text-danger">*</span></label>
                            <input type="text" class="form-control" name="maDonHangTenSP" id="formMaDonHangTenSpV1" readonly placeholder="Mã DH_ tên Sản phẩm sẽ tự động hiển thị" required>
                        </div>

                        <!-- Họ tên & SĐT (chỉ điền sau khi xác nhận) -->
                        <div class="row g-3 mb-3">
                            <div class="col-md-6">
                                <label class="form-label fw-bold">Họ và Tên Khách Hàng</label>
                                <input type="text" class="form-control" name="hoTen" id="formHoTenV1" readonly placeholder="Họ tên người yêu cầu">
                            </div>
                            <div class="col-md-6">
                                <label class="form-label fw-bold">Số Điện Thoại</label>
                                <input type="text" class="form-control font-mono" name="soDienThoai" id="formSoDienThoaiV1" readonly placeholder="Số điện thoại liên hệ">
                            </div>
                        </div>

                        <!-- CCCD & MST -->
                        <div class="row g-3 mb-3">
                            <div class="col-md-6">
                                <label class="form-label fw-bold">Số CCCD / Định Danh</label>
                                <input type="text" class="form-control font-mono" name="cccd" id="formCccdV1" readonly placeholder="Số CCCD">
                            </div>
                            <div class="col-md-6">
                                <label class="form-label fw-bold">Mã Số Thuế Cá Nhân (MST)</label>
                                <input type="text" class="form-control font-mono" name="maSoThue" id="formMaSoThueV1" readonly placeholder="Mã số thuế cá nhân">
                            </div>
                        </div>

                        <!-- Địa chỉ 34 tỉnh 2025 -->
                        <div class="mb-3">
                            <label class="form-label fw-bold">Địa Chỉ Giao Nhận Cây Vợt Bảo Hành</label>
                            <div class="row g-2 mb-2">
                                <div class="col-md-4">
                                    <select id="warrantyProvinceV1" name="province" class="form-select">
                                        <option value="">-- Tỉnh / Thành phố --</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <select id="warrantyDistrictV1" name="district" class="form-select">
                                        <option value="">-- Quận / Huyện --</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <select id="warrantyWardV1" name="ward" class="form-select">
                                        <option value="">-- Phường / Xã --</option>
                                    </select>
                                </div>
                            </div>
                            <input type="text" class="form-control" name="fullAddress" id="warrantyFullAddressV1" placeholder="Địa chỉ chi tiết (Số nhà, tên đường...)">
                        </div>

                        <!-- Mô tả hư hỏng (Khách hàng chỉ cần nhập ô này) -->
                        <div class="mb-3">
                            <label class="form-label fw-bold">Mô Tả Chi Tiết Vết Nứt / Hư Hỏng <span class="text-danger">*</span></label>
                            <textarea class="form-control" name="moTaLoi" id="formMoTaLoiV1" rows="3" placeholder="Quý khách vui lòng mô tả chi tiết vị trí vết nứt/gãy (ví dụ: góc 10h trên khung vợt khi đang đánh cầu bình thường)" required></textarea>
                        </div>

                        <!-- Cam kết chính hãng -->
                        <div class="form-check mb-4 p-3 bg-light rounded-3 border">
                            <input class="form-check-input ms-0 me-2" type="checkbox" id="camKetV1" required>
                            <label class="form-check-label text-dark small" for="camKetV1">
                                Tôi cam kết cây vợt trên là chính hãng mua tại hệ thống BADMINTON SHOP và tình trạng nứt/gãy không xuất phát từ việc đập vợt, cạch vợt với đồng đội.
                            </label>
                        </div>

                        <!-- Nút gửi hồ sơ thẩm định cho Admin -->
                        <div class="p-3 bg-white rounded-3 border mt-3 shadow-sm" style="border: 2px solid #10b981 !important;">
                            <div class="d-flex justify-content-between align-items-center flex-wrap gap-3">
                                <div>
                                    <div class="fw-bold text-dark fs-6 d-flex align-items-center gap-2">
                                        <i class="bi bi-send-check-fill text-success fs-5"></i>
                                        <span>Gửi Yêu Cầu Thẩm Định Cho Admin &amp; Kỹ Thuật Viên</span>
                                    </div>
                                    <div class="text-muted small mt-1" style="font-size: 0.8rem;">
                                        Mô tả chi tiết và tình trạng nứt gãy sẽ được chuyển tức thì đến <strong>/admin/warranty</strong> để Quản trị viên đối soát Serial Laser và thẩm định đổi vợt.
                                    </div>
                                </div>
                                <button type="submit" class="btn btn-success px-4 py-2.5 rounded-pill fw-bold shadow-sm d-inline-flex align-items-center gap-2" id="btnSubmitClaimV1">
                                    <i class="bi bi-shield-fill-check"></i>
                                    <span>Gửi Yêu Cầu Cho Admin</span>
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </form>
    </main>

    <jsp:include page="/views/layout/footer_v1.jsp" />
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    <script src="${pageContext.request.contextPath}/Javascript/core/vietnam-address.js"></script>
    <script>
        var warrantyAddressSelectorV1 = null;
        document.addEventListener('DOMContentLoaded', function() {
            if (typeof VietnamAddressSelector !== 'undefined') {
                warrantyAddressSelectorV1 = new VietnamAddressSelector({
                    provinceSelect: 'warrantyProvinceV1',
                    districtSelect: 'warrantyDistrictV1',
                    wardSelect: 'warrantyWardV1',
                    fullAddressInput: 'warrantyFullAddressV1'
                });
            }

            // Tự động kích hoạt tra cứu nếu có tham số serial/orderId trên URL
            var searchInput = document.getElementById('serialSearchInputV1');
            if (searchInput && searchInput.value && searchInput.value.trim() !== '') {
                executeLookupV1();
            }

            var claimForm = document.getElementById('warrantyClaimFormV1');
            if (claimForm) {
                claimForm.addEventListener('submit', function() {
                    var moTa = document.getElementById('formMoTaLoiV1') ? document.getElementById('formMoTaLoiV1').value : '';
                    if (document.getElementById('formLyDoBaoHanhV1')) {
                        document.getElementById('formLyDoBaoHanhV1').value = moTa;
                    }
                });
            }
        });

        function executeLookupV1() {
            var val = document.getElementById('serialSearchInputV1').value.trim();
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
                .then(function(res) { return res.json(); })
                .then(function(data) {
                    var w = data ? (data.warranty || (data.success ? data : null)) : null;
                    if (w && (data.success || data.found)) {
                        executeAutoFillV1(w);
                    } else {
                        alert((data && data.message) ? data.message : 'Không tìm thấy dữ liệu bảo hành cho mã này.');
                    }
                })
                .catch(function(err) {
                    console.error('Error fetching warranty:', err);
                });
        }

        function executeAutoFillV1(w) {
            if (!w) return;
            document.getElementById('formMaBaoHanhV1').value = w.maBaoHanh || '';
            if (document.getElementById('formMaDonHangV1')) document.getElementById('formMaDonHangV1').value = w.maDonHang || '';
            if (document.getElementById('formMaDinhDanhDhV1')) document.getElementById('formMaDinhDanhDhV1').value = w.maDinhDanhDH || ('DH' + (w.maDonHang || '') + '_' + (w.tenSanPham || ''));
            if (document.getElementById('formTenSanPhamHiddenV1')) document.getElementById('formTenSanPhamHiddenV1').value = w.tenSanPham || '';
            document.getElementById('formSerialVotV1').value = w.serialVot || '';
            document.getElementById('formMaDonHangTenSpV1').value = 'ĐH#' + (w.maDonHang || '') + ' - ' + (w.tenSanPham || '');
            document.getElementById('productNameV1').innerText = w.tenSanPham || 'Vợt Cầu Lông';
            document.getElementById('productBrandV1').innerText = 'Thương hiệu: ' + (w.thuongHieu || 'Chính Hãng');
            
            if (w.anhSanPham) {
                document.getElementById('productImagePreviewV1').src = '${pageContext.request.contextPath}/' + w.anhSanPham;
            }

            document.getElementById('customerNameHeaderV1').innerText = w.hoTenKhachHang || 'Khách Hàng';
            var emailVal = w.emailKhachHang || w.email || '';
            var emailHeaderEl = document.getElementById('customerEmailHeaderV1');
            if (emailHeaderEl) emailHeaderEl.innerText = emailVal;

            document.getElementById('formHoTenV1').value = w.hoTenKhachHang || '';
            document.getElementById('formSoDienThoaiV1').value = w.soDienThoai || '';
            document.getElementById('formCccdV1').value = w.cccd || '';
            document.getElementById('formMaSoThueV1').value = w.maSoThue || '';
            document.getElementById('formCustomerIdBadgeV1').innerText = w.maKhachHangHienThi || (w.maKhachHang > 0 ? ('KH' + String(w.maKhachHang).padStart(5, '0')) : '--');

            if (w.avatarKhachHang) {
                document.getElementById('customerAvatarV1').src = '${pageContext.request.contextPath}/' + w.avatarKhachHang;
            }

            // Đồng bộ sang Cụm Thông Tin Khách Hàng 360° bên cột trái
            var cPhone = document.getElementById('c360PhoneV1');
            if (cPhone && w.soDienThoai) cPhone.innerText = w.soDienThoai;
            var cCccd = document.getElementById('c360CccdV1');
            if (cCccd && w.cccd) cCccd.innerText = w.cccd;
            var cMst = document.getElementById('c360MstV1');
            if (cMst && w.maSoThue) cMst.innerText = w.maSoThue;
            var cAddr = document.getElementById('c360AddressV1');
            if (cAddr && (w.diaChiGiaoHang || w.diaChi)) cAddr.innerText = w.diaChiGiaoHang || w.diaChi;

            document.getElementById('warrantyActiveDateV1').innerText = w.ngayKichHoat || '--/--/----';
            document.getElementById('warrantyExpireDateV1').innerText = w.ngayHetHan || '--/--/----';
            document.getElementById('warrantyStatusBadgeV1').className = 'badge bg-success rounded-pill';
            document.getElementById('warrantyStatusBadgeV1').innerText = w.trangThai || 'HỢP LỆ';
            document.getElementById('previewBadgeV1').className = 'badge bg-success text-white fw-bold rounded-pill px-3 py-1';
            document.getElementById('previewBadgeV1').innerHTML = '<i class="bi bi-shield-fill-check"></i> ĐÃ NHẬN DIỆN';

            var diaChiVal = w.diaChiGiaoHang || w.diaChi || '';
            if (diaChiVal) {
                document.getElementById('warrantyFullAddressV1').value = diaChiVal;
                if (warrantyAddressSelectorV1 && typeof warrantyAddressSelectorV1.tryPrepopulate === 'function') {
                    warrantyAddressSelectorV1.tryPrepopulate(diaChiVal, true);
                }
            }

            document.getElementById('btnSubmitClaimV1').disabled = false;
        }
    </script>
</body>
</html>

