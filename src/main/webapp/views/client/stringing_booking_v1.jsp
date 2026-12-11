<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
            <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
                <!DOCTYPE html>
                <html lang="vi">

                <head>
                    <meta charset="UTF-8">
                    <meta name="viewport" content="width=device-width, initial-scale=1.0">
                    <title>Đặt Lịch Căng Cước Vợt Cầu Lông Chuyên Nghiệp | BADMINTON SHOP</title>
                    <link rel="icon" type="image/svg+xml"
                        href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#x1F3F8;</text></svg>">
                    <link
                        href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Roboto:wght@300;400;500;700;900&display=swap"
                        rel="stylesheet">
                    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
                        rel="stylesheet">
                    <link rel="stylesheet"
                        href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
                    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/style.css">
                    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css">
                    <style>
                        .stringing-hero-banner {
                            background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%);
                            border-radius: 24px;
                            padding: 2.75rem 2.25rem;
                            color: #ffffff;
                            margin-bottom: 2rem;
                            box-shadow: 0 15px 35px -10px rgba(5, 150, 105, 0.45);
                        }

                        .string-card-option {
                            border: 2px solid #e2e8f0;
                            border-radius: 16px;
                            padding: 1.1rem;
                            cursor: pointer;
                            transition: all 0.25s ease;
                            background: #ffffff;
                            height: 100%;
                        }

                        .string-card-option:hover {
                            border-color: #10b981;
                            transform: translateY(-2px);
                            box-shadow: 0 8px 20px rgba(16, 185, 129, 0.12);
                        }

                        .string-card-option.active {
                            border-color: #059669;
                            background: #f0fdf4;
                            box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2);
                        }

                        .custom-slider-track {
                            height: 8px;
                            border-radius: 4px;
                            background: #e2e8f0;
                        }

                        .cost-summary-card {
                            background: linear-gradient(145deg, #ffffff 0%, #f8fafc 100%);
                            border: 2px solid #10b981;
                            border-radius: 20px;
                            box-shadow: 0 12px 30px rgba(16, 185, 129, 0.1);
                        }

                        .vip-badge-pill {
                            background: rgba(255, 255, 255, 0.2);
                            backdrop-filter: blur(8px);
                            color: #ffffff;
                            font-size: 0.78rem;
                            font-weight: 700;
                            padding: 0.35rem 0.85rem;
                            border-radius: 50rem;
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
                        <div class="stringing-hero-banner position-relative overflow-hidden">
                            <div class="row align-items-center">
                                <div class="col-lg-8">
                                    <span class="vip-badge-pill mb-2">
                                        <i class="bi bi-cpu-fill text-warning"></i> XƯỞNG CĂNG CƯỚC MÁY ĐIỆN TỬ VIP 2026
                                    </span>
                                    <h1 class="h2 fw-bold text-white mb-2">Đặt Lịch Căng Cước Vợt Cầu Lông Chuyên Nghiệp
                                    </h1>
                                    <p class="text-white-50 mb-3" style="max-width: 650px;">
                                        Hệ thống máy đan điện tử Yonex Precision 9.0 Pro, chuẩn Haribito 4 nút &amp; 2
                                        nút quốc tế. Đảm bảo chuẩn xác từng 0.1kg, hỗ trợ nhận vợt tại nhà hoặc lấy ngay
                                        trong ngày.
                                    </p>
                                    <div class="d-flex flex-wrap gap-3">
                                        <span
                                            class="badge bg-white text-success fw-bold px-3 py-2 rounded-pill shadow-sm">
                                            <i class="bi bi-shield-check me-1"></i> Chuẩn Xác 100% Từng 0.1Kg
                                        </span>
                                        <span
                                            class="badge bg-white text-success fw-bold px-3 py-2 rounded-pill shadow-sm">
                                            <i class="bi bi-award-fill me-1"></i> KTV Chứng Chỉ Yonex Team
                                        </span>
                                        <span
                                            class="badge bg-white text-success fw-bold px-3 py-2 rounded-pill shadow-sm">
                                            <i class="bi bi-lightning-charge-fill me-1"></i> Miễn Phí Xoay Gen &amp; Bảo
                                            Dưỡng Khung
                                        </span>
                                    </div>
                                </div>
                                <div class="col-lg-4 text-center text-lg-end mt-4 mt-lg-0">
                                    <div
                                        class="d-inline-block p-3 bg-white bg-opacity-10 rounded-4 border border-white border-opacity-20 text-center">
                                        <div class="text-white-50 small mb-1">HOTLINE ĐIỀU PHỐI KỸ THUẬT 24/7</div>
                                        <div class="h4 fw-bold text-warning mb-0 font-mono">0914.340.309</div>
                                        <div class="small text-white-50 mt-1">Hỗ trợ nhận vợt tận nơi</div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Alert Notifications -->
                        <c:if test="${not empty sessionScope.successMessage}">
                            <div class="alert alert-success alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4 p-4"
                                role="alert">
                                <div class="d-flex align-items-center gap-3">
                                    <i class="bi bi-check-circle-fill fs-2 text-success"></i>
                                    <div>
                                        <h5 class="fw-bold text-success mb-1">Đặt Lịch Căng Cước Thành Công!</h5>
                                        <p class="mb-0 text-dark small">${sessionScope.successMessage}</p>
                                    </div>
                                </div>
                                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                            </div>
                            <c:remove var="successMessage" scope="session" />
                        </c:if>
                        <c:if test="${not empty sessionScope.errorMessage}">
                            <div class="alert alert-danger alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4 p-4"
                                role="alert">
                                <div class="d-flex align-items-center gap-3">
                                    <i class="bi bi-exclamation-triangle-fill fs-2 text-danger"></i>
                                    <div>
                                        <h5 class="fw-bold text-danger mb-1">Thông Báo!</h5>
                                        <p class="mb-0 text-dark small">${sessionScope.errorMessage}</p>
                                    </div>
                                </div>
                                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                            </div>
                            <c:remove var="errorMessage" scope="session" />
                        </c:if>

                        <!-- Form Đặt Lịch Căng Cước -->
                        <form action="${pageContext.request.contextPath}/stringing/booking" method="POST"
                            id="stringingBookingForm">
                            <input type="hidden" name="csrfToken" value="${csrfToken}">
                            <input type="hidden" name="maSanPham" id="hiddenMaSanPham" value="0">
                            <input type="hidden" name="loaiCuoc" id="hiddenLoaiCuoc"
                                value="Yonex BG66 Ultimax (0.65mm) - Nổ tiếng, cực nảy">

                            <div class="row g-4">
                                <!-- Cột trái: Cấu hình vợt & loại cước -->
                                <div class="col-lg-7">
                                    <!-- BƯỚC 1: CHỌN CÂY VỢT -->
                                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                                        <div
                                            class="card-header bg-white border-bottom py-3 d-flex align-items-center justify-content-between">
                                            <h5 class="fw-bold mb-0 text-dark">
                                                <span
                                                    class="badge bg-success rounded-circle me-2 px-2.5 py-1.5">1</span>
                                                Cây Vợt Cần Căng Cước
                                            </h5>
                                            <span class="badge bg-light text-muted border px-2.5 py-1">Vợt Shop hoặc Vợt
                                                Riêng</span>
                                        </div>
                                        <div class="card-body p-4">
                                            <!-- Toggle Option Nguồn Vợt -->
                                            <div class="mb-3">
                                                <div class="btn-group w-100" role="group">
                                                    <input type="radio" class="btn-check" name="racketSourceType"
                                                        id="srcShopRacket" checked
                                                        onchange="toggleRacketSource('shop')">
                                                    <label class="btn btn-outline-success fw-bold py-2"
                                                        for="srcShopRacket">
                                                        <i class="bi bi-shop me-1"></i> Chọn Vợt Mua Tại Shop
                                                    </label>

                                                    <input type="radio" class="btn-check" name="racketSourceType"
                                                        id="srcOwnRacket" onchange="toggleRacketSource('own')">
                                                    <label class="btn btn-outline-success fw-bold py-2"
                                                        for="srcOwnRacket">
                                                        <i class="bi bi-person-badge me-1"></i> Khách Mang Vợt Riêng Đến
                                                    </label>
                                                </div>
                                            </div>

                                            <!-- Nhóm 1: Chọn từ Shop -->
                                            <div id="shopRacketSection" class="mb-3">
                                                <label class="form-label fw-bold text-dark">Chọn Cây Vợt Trong Danh Sách
                                                    <span class="text-danger">*</span></label>
                                                <select class="form-select form-select-lg" id="selectShopRacket"
                                                    onchange="handleSelectShopRacket(this)">
                                                    <option value="" data-name="" data-id="0">-- Nhấp chọn cây vợt cần
                                                        căng cước --</option>
                                                    <c:if test="${not empty userPurchasedRackets}">
                                                        <optgroup label="🏸 Vợt trong đơn hàng bạn đã mua">
                                                            <c:forEach var="ur" items="${userPurchasedRackets}">
                                                                <option value="${ur.tenSanPham}"
                                                                    data-name="${ur.tenSanPham}"
                                                                    data-id="${ur.maSanPham}">
                                                                    ĐH#${ur.maDonHang} - ${ur.tenSanPham}
                                                                </option>
                                                            </c:forEach>
                                                        </optgroup>
                                                    </c:if>
                                                    <optgroup label="🏸 Các dòng vợt chính hãng tại cửa hàng">
                                                        <c:forEach var="sp" items="${shopRackets}">
                                                            <option value="${sp.tenSanPham}"
                                                                data-name="${sp.tenSanPham}" data-id="${sp.maSanPham}">
                                                                ${sp.tenSanPham} (Mã SP #${sp.maSanPham})
                                                            </option>
                                                        </c:forEach>
                                                    </optgroup>
                                                </select>
                                            </div>

                                            <!-- Nhóm 2: Tự nhập tên vợt -->
                                            <div class="mb-3">
                                                <label class="form-label fw-bold text-dark">Tên Cây Vợt Sẽ Căng <span
                                                        class="text-danger">*</span></label>
                                                <div class="input-group">
                                                    <span class="input-group-text bg-light"><i
                                                            class="bi bi-trophy-fill text-success"></i></span>
                                                    <input type="text" class="form-control" name="tenVot"
                                                        id="inputTenVot"
                                                        placeholder="VD: Yonex Astrox 100ZZ, Victor Thruster F, Lining Axforce 80..."
                                                        required value="Apacs Z Ziggler">
                                                </div>
                                                <div class="form-text text-muted">Hệ thống sẽ dán mã vạch quản lý riêng
                                                    biệt lên thân vợt khi tiếp nhận.</div>
                                            </div>

                                            <!-- Tình trạng vợt -->
                                            <div class="row g-2">
                                                <div class="col-md-4">
                                                    <div class="form-check p-2 bg-light rounded-3 border">
                                                        <input class="form-check-input ms-1 me-2" type="radio"
                                                            name="tinhTrangVot" id="ttNew" value="Vợt mới chưa cước"
                                                            checked>
                                                        <label class="form-check-label small fw-semibold"
                                                            for="ttNew">Vợt mới chưa cước</label>
                                                    </div>
                                                </div>
                                                <div class="col-md-4">
                                                    <div class="form-check p-2 bg-light rounded-3 border">
                                                        <input class="form-check-input ms-1 me-2" type="radio"
                                                            name="tinhTrangVot" id="ttBroken" value="Cước cũ bị đứt">
                                                        <label class="form-check-label small fw-semibold"
                                                            for="ttBroken">Cước cũ bị đứt</label>
                                                    </div>
                                                </div>
                                                <div class="col-md-4">
                                                    <div class="form-check p-2 bg-light rounded-3 border">
                                                        <input class="form-check-input ms-1 me-2" type="radio"
                                                            name="tinhTrangVot" id="ttOld" value="Cước chùng muốn thay">
                                                        <label class="form-check-label small fw-semibold"
                                                            for="ttOld">Cước chùng muốn thay</label>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- BƯỚC 2: CHỌN LOẠI CƯỚC CAO CẤP -->
                                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                                        <div
                                            class="card-header bg-white border-bottom py-3 d-flex align-items-center justify-content-between">
                                            <h5 class="fw-bold mb-0 text-dark">
                                                <span
                                                    class="badge bg-success rounded-circle me-2 px-2.5 py-1.5">2</span>
                                                Chọn Loại Cước Cầu Lông Cao Cấp
                                            </h5>
                                            <span
                                                class="badge bg-success-subtle text-success border border-success-subtle px-2.5 py-1">Chính
                                                Hãng 100%</span>
                                        </div>
                                        <div class="card-body p-4">
                                            <div class="row g-3" id="stringOptionsGrid">
                                                <!-- BG66 Ultimax -->
                                                <div class="col-md-6">
                                                    <div class="string-card-option active"
                                                        onclick="selectStringOption(this, 'Yonex BG66 Ultimax (0.65mm) - Nổ tiếng, cực nảy', 170000)">
                                                        <div
                                                            class="d-flex justify-content-between align-items-start mb-2">
                                                            <span class="badge bg-success px-2.5 py-1 rounded-pill">BÁN
                                                                CHẠY NHẤT</span>
                                                            <span class="fw-bold text-success font-mono fs-6">170.000 đồng</span>
                                                        </div>
                                                        <div class="fw-bold text-dark fs-6">Yonex BG66 Ultimax</div>
                                                        <div class="text-muted small mb-2">Đường kính:
                                                            <strong>0.65mm</strong> &bull; Lực nảy: 10/10</div>
                                                        <div class="small text-secondary">Âm thanh nổ đanh chát chúa,
                                                            trợ lực cực mạnh, được các VĐV quốc tế yêu thích nhất.</div>
                                                    </div>
                                                </div>

                                                <!-- BG65 Bền bỉ -->
                                                <div class="col-md-6">
                                                    <div class="string-card-option"
                                                        onclick="selectStringOption(this, 'Yonex BG65 (0.70mm) - Bền bỉ kinh điển', 120000)">
                                                        <div
                                                            class="d-flex justify-content-between align-items-start mb-2">
                                                            <span class="badge bg-primary px-2.5 py-1 rounded-pill">BỀN
                                                                BỈ KINH ĐIỂN</span>
                                                            <span class="fw-bold text-success font-mono fs-6">120.000 đồng</span>
                                                        </div>
                                                        <div class="fw-bold text-dark fs-6">Yonex BG65 Tiêu Chuẩn</div>
                                                        <div class="text-muted small mb-2">Đường kính:
                                                            <strong>0.70mm</strong> &bull; Độ bền: 10/10</div>
                                                        <div class="small text-secondary">Cực kỳ bền bỉ, tiết kiệm chi
                                                            phí, ít chạy dây và giữ số cân ổn định theo thời gian.</div>
                                                    </div>
                                                </div>

                                                <!-- BG80 Công phá -->
                                                <div class="col-md-6">
                                                    <div class="string-card-option"
                                                        onclick="selectStringOption(this, 'Yonex BG80 (0.68mm) - Âm thanh vang, lực đập mạnh', 170000)">
                                                        <div
                                                            class="d-flex justify-content-between align-items-start mb-2">
                                                            <span
                                                                class="badge bg-danger px-2.5 py-1 rounded-pill">CHUYÊN
                                                                TẤN CÔNG</span>
                                                            <span class="fw-bold text-success font-mono fs-6">170.000 đồng</span>
                                                        </div>
                                                        <div class="fw-bold text-dark fs-6">Yonex BG80</div>
                                                        <div class="text-muted small mb-2">Đường kính:
                                                            <strong>0.68mm</strong> &bull; Lực đập: 9.5/10</div>
                                                        <div class="small text-secondary">Sợi Vectran độ đàn hồi cao,
                                                            mặt cước nhám bám cầu cho cú Smash cắm sân uy lực.</div>
                                                    </div>
                                                </div>

                                                <!-- Exbolt 65 -->
                                                <div class="col-md-6">
                                                    <div class="string-card-option"
                                                        onclick="selectStringOption(this, 'Yonex Exbolt 65 (0.65mm) - Nhanh, nảy và siêu bền', 190000)">
                                                        <div
                                                            class="d-flex justify-content-between align-items-start mb-2">
                                                            <span
                                                                class="badge bg-warning text-dark px-2.5 py-1 rounded-pill">CÔNG
                                                                NGHỆ MỚI</span>
                                                            <span class="fw-bold text-success font-mono fs-6">190.000 đồng</span>
                                                        </div>
                                                        <div class="fw-bold text-dark fs-6">Yonex Exbolt 65</div>
                                                        <div class="text-muted small mb-2">Đường kính:
                                                            <strong>0.65mm</strong> &bull; Sợi Forged Fiber</div>
                                                        <div class="small text-secondary">Sợi rèn Forged Fiber siêu bền
                                                            bỉ mà vẫn giữ độ nảy và tốc độ thoát cầu cực nhanh.</div>
                                                    </div>
                                                </div>

                                                <!-- Aerosonic -->
                                                <div class="col-md-6">
                                                    <div class="string-card-option"
                                                        onclick="selectStringOption(this, 'Yonex Aerosonic (0.61mm) - Cước mỏng nhất, tiếng nổ xé gió', 200000)">
                                                        <div
                                                            class="d-flex justify-content-between align-items-start mb-2">
                                                            <span class="badge bg-dark px-2.5 py-1 rounded-pill">SIÊU NỔ
                                                                TIẾNG</span>
                                                            <span class="fw-bold text-success font-mono fs-6">200.000 đồng</span>
                                                        </div>
                                                        <div class="fw-bold text-dark fs-6">Yonex Aerosonic</div>
                                                        <div class="text-muted small mb-2">Đường kính:
                                                            <strong>0.61mm</strong> &bull; Siêu mỏng</div>
                                                        <div class="small text-secondary">Mẫu cước mỏng nhất thế giới,
                                                            tiếng nổ đanh vang chói lóa trên mọi sân đấu.</div>
                                                    </div>
                                                </div>

                                                <!-- Lining No.1 -->
                                                <div class="col-md-6">
                                                    <div class="string-card-option"
                                                        onclick="selectStringOption(this, 'Li-Ning No.1 (0.65mm) - Siêu trợ lực, tiếng đanh', 150000)">
                                                        <div
                                                            class="d-flex justify-content-between align-items-start mb-2">
                                                            <span
                                                                class="badge bg-info text-white px-2.5 py-1 rounded-pill">QUỐC
                                                                DÂN LI-NING</span>
                                                            <span class="fw-bold text-success font-mono fs-6">150.000 đồng</span>
                                                        </div>
                                                        <div class="fw-bold text-dark fs-6">Li-Ning No.1</div>
                                                        <div class="text-muted small mb-2">Đường kính:
                                                            <strong>0.65mm</strong> &bull; Trợ lực cao</div>
                                                        <div class="small text-secondary">Dòng cước trợ lực số 1 của
                                                            thương hiệu Li-Ning, cảm giác êm tay khi đánh cầu.</div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- BƯỚC 3: MỨC CĂNG (TENSION KG & LBS) -->
                                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                                        <div
                                            class="card-header bg-white border-bottom py-3 d-flex align-items-center justify-content-between">
                                            <h5 class="fw-bold mb-0 text-dark">
                                                <span
                                                    class="badge bg-success rounded-circle me-2 px-2.5 py-1.5">3</span>
                                                Mức Căng Cước (Tension)
                                            </h5>
                                            <span
                                                class="badge bg-warning-subtle text-warning-emphasis border px-2.5 py-1 font-mono">
                                                Phạm vi: 8.5kg - 13.5kg
                                            </span>
                                        </div>
                                        <div class="card-body p-4">
                                            <div class="row align-items-center mb-4">
                                                <div class="col-sm-6 text-center text-sm-start mb-3 mb-sm-0">
                                                    <div class="text-muted small mb-1">MỨC CĂNG ĐIỆN TỬ CHÍNH XÁC:</div>
                                                    <div class="d-flex align-items-baseline gap-2">
                                                        <input type="number" name="soKyCangKg" id="inputTensionKg"
                                                            class="form-control form-control-lg fw-bold font-mono text-center text-success"
                                                            style="width: 130px; font-size: 1.75rem;" min="8.0"
                                                            max="14.0" step="0.1" value="10.5"
                                                            oninput="syncTension(this.value, 'number')">
                                                        <span class="fs-4 fw-bold text-dark">Kg</span>
                                                        <span
                                                            class="badge bg-light text-dark border font-mono fs-6 px-3 py-2 ms-2"
                                                            id="displayTensionLbs">
                                                            ≈ 23.1 Lbs
                                                        </span>
                                                    </div>
                                                </div>
                                                <div class="col-sm-6">
                                                    <div class="p-3 bg-light rounded-3 border">
                                                        <div class="small fw-bold text-dark mb-1"><i
                                                                class="bi bi-info-circle text-primary me-1"></i> Gợi ý
                                                            từ Kỹ thuật viên:</div>
                                                        <div class="small text-muted" id="tensionAdviceText">
                                                            <strong>10.5 Kg (23.1 Lbs):</strong> Mức căng tiêu chuẩn lý
                                                            tưởng nhất cho người chơi phong trào, đảm bảo nảy cầu tốt và
                                                            độ bền cước cao.
                                                        </div>
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- Slider kéo trực quan -->
                                            <div class="mb-3 px-1">
                                                <input type="range" class="form-range" id="sliderTension" min="8.5"
                                                    max="13.5" step="0.1" value="10.5"
                                                    oninput="syncTension(this.value, 'slider')">
                                                <div
                                                    class="d-flex justify-content-between text-muted font-mono small mt-1">
                                                    <span>8.5 Kg (18.7 Lbs)</span>
                                                    <span>10.5 Kg (23.1 Lbs)</span>
                                                    <span>11.5 Kg (25.4 Lbs)</span>
                                                    <span>13.5 Kg (29.8 Lbs)</span>
                                                </div>
                                            </div>

                                            <!-- Nút chọn nhanh mức căng -->
                                            <div class="d-flex flex-wrap gap-2 pt-2">
                                                <button type="button"
                                                    class="btn btn-sm btn-outline-secondary rounded-pill px-3 py-1.5"
                                                    onclick="setTension(9.5)">
                                                    9.5 Kg (Nữ / Mới chơi)
                                                </button>
                                                <button type="button"
                                                    class="btn btn-sm btn-outline-success rounded-pill px-3 py-1.5 active fw-bold"
                                                    onclick="setTension(10.5)">
                                                    10.5 Kg (Khuyên dùng)
                                                </button>
                                                <button type="button"
                                                    class="btn btn-sm btn-outline-secondary rounded-pill px-3 py-1.5"
                                                    onclick="setTension(11.5)">
                                                    11.5 Kg (Tay khoẻ / Chuyên công)
                                                </button>
                                                <button type="button"
                                                    class="btn btn-sm btn-outline-secondary rounded-pill px-3 py-1.5"
                                                    onclick="setTension(12.5)">
                                                    12.5 Kg (Bán chuyên / Thi đấu)
                                                </button>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- BƯỚC 4: KIỂU ĐAN & GHI CHÚ KỸ THUẬT -->
                                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                                        <div class="card-header bg-white border-bottom py-3">
                                            <h5 class="fw-bold mb-0 text-dark">
                                                <span
                                                    class="badge bg-success rounded-circle me-2 px-2.5 py-1.5">4</span>
                                                Kiểu Đan &amp; Yêu Cầu Kỹ Thuật
                                            </h5>
                                        </div>
                                        <div class="card-body p-4">
                                            <div class="mb-3">
                                                <label class="form-label fw-bold text-dark">Kiểu Đan Cước Chuẩn Quốc Tế
                                                    <span class="text-danger">*</span></label>
                                                <select class="form-select form-select-lg" name="kieuDan"
                                                    id="selectKieuDan">
                                                    <option value="Đan 4 Nút Chuẩn Thi Đấu Yonex" selected>
                                                        Đan 4 Nút Chuẩn Thi Đấu Yonex (Khuyên Dùng - Cân đối mặt vợt,
                                                        bảo vệ khung tuyệt đối)
                                                    </option>
                                                    <option value="Đan 4 Nút Haribito Nhật Bản">
                                                        Đan 4 Nút Haribito Gosen Nhật Bản (Kỹ thuật giấu gút đặc biệt,
                                                        giữ cân cực lâu)
                                                    </option>
                                                    <option value="Đan 2 Nút Tiêu Chuẩn">
                                                        Đan 2 Nút Tiêu Chuẩn (Nhanh gọn, mặt cước liền mạch)
                                                    </option>
                                                    <option value="Đan 4 Nút Victor / Li-Ning Tiêu Chuẩn">
                                                        Đan 4 Nút Victor / Li-Ning Tiêu Chuẩn
                                                    </option>
                                                </select>
                                            </div>

                                            <div class="mb-0">
                                                <label class="form-label fw-bold text-dark">Ghi Chú Thêm Cho Kỹ Thuật
                                                    Viên</label>
                                                <textarea class="form-control" name="ghiChu" id="inputGhiChu" rows="3"
                                                    placeholder="Ví dụ: Kiểm tra xoay gen góc 2h và 10h giúp tôi; Vợt có vết trầy nhẹ ở đỉnh khung; Cần lấy gấp trước 17h hôm nay..."></textarea>
                                            </div>
                                        </div>
                                    </div>
                                </div>

                                <!-- Cột phải: Thông tin khách hàng & Bảng chi phí tạm tính -->
                                <div class="col-lg-5">
                                    <!-- THÔNG TIN LIÊN HỆ & CHI NHÁNH NHẬN VỢT -->
                                    <div class="card border-0 shadow-sm rounded-4 mb-4">
                                        <div class="card-header bg-white border-bottom py-3">
                                            <h5 class="fw-bold mb-0 text-dark">
                                                <i class="bi bi-person-circle text-success me-2"></i>
                                                Thông Tin Khách Hàng
                                            </h5>
                                        </div>
                                        <div class="card-body p-4">
                                            <div class="mb-3">
                                                <label class="form-label fw-bold text-dark">Họ và Tên Khách Hàng <span
                                                        class="text-danger">*</span></label>
                                                <input type="text" class="form-control form-control-lg"
                                                    name="tenKhachHang" id="inputTenKhachHang"
                                                    value="${not empty currentUser ? currentUser.hoTen : 'Nguyễn Tiến Đạt'}"
                                                    required>
                                            </div>

                                            <div class="mb-3">
                                                <label class="form-label fw-bold text-dark">Số Điện Thoại Nhận Thông Báo
                                                    <span class="text-danger">*</span></label>
                                                <input type="tel" class="form-control form-control-lg font-mono"
                                                    name="soDienThoai" id="inputSoDienThoai"
                                                    value="${not empty currentUser ? currentUser.soDienThoai : '0914340309'}"
                                                    required>
                                            </div>

                                            <div class="mb-3">
                                                <label class="form-label fw-bold text-dark">Chi Nhánh / Showroom Gửi
                                                    Nhận Vợt <span class="text-danger">*</span></label>
                                                <select class="form-select form-select-lg" name="chiNhanhNhanVot"
                                                    id="selectChiNhanh">
                                                    <option value="Showroom Đà Nẵng: 498/6 Nguyễn Tri Phương, Hải Châu"
                                                        selected>
                                                        Showroom Đà Nẵng: 498/6 Nguyễn Tri Phương, Q. Hải Châu
                                                    </option>
                                                    <option value="Showroom Hà Nội: 125 Cầu Giấy, Q. Cầu Giấy">
                                                        Showroom Hà Nội: 125 Cầu Giấy, Q. Cầu Giấy
                                                    </option>
                                                    <option value="Showroom TP.HCM: 580 Lê Hồng Phong, Quận 10">
                                                        Showroom TP.HCM: 580 Lê Hồng Phong, Quận 10
                                                    </option>
                                                    <option value="Shipper Nhận Vợt Tận Nhà (Nội thành 2H)">
                                                        Shipper Nhận Vợt Tận Nhà (Nội thành 2H)
                                                    </option>
                                                </select>
                                            </div>

                                            <div class="p-3 bg-light rounded-3 border">
                                                <div class="d-flex align-items-center gap-2 small text-muted">
                                                    <i class="bi bi-clock-history text-success fs-5"></i>
                                                    <div>
                                                        Thời gian căng cước dự kiến: <strong>30 - 45 phút</strong> kể từ
                                                        khi Kỹ thuật viên tiếp nhận vợt tại máy đan.
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- BẢNG TÍNH CHI PHÍ TRỰC TUYẾN (LIVE COST ESTIMATE) -->
                                    <div class="card cost-summary-card mb-4">
                                        <div
                                            class="card-header bg-transparent border-bottom border-success border-opacity-25 py-3">
                                            <h5 class="fw-bold mb-0 text-success d-flex align-items-center gap-2">
                                                <i class="bi bi-calculator-fill"></i>
                                                Bảng Tính Chi Phí Tạm Tính
                                            </h5>
                                        </div>
                                        <div class="card-body p-4">
                                            <div class="mb-3 pb-3 border-bottom">
                                                <div class="d-flex justify-content-between align-items-center mb-1">
                                                    <span class="text-muted small">Cây vợt:</span>
                                                    <strong class="text-dark" id="summaryRacketName">Apacs Z
                                                        Ziggler</strong>
                                                </div>
                                                <div class="d-flex justify-content-between align-items-center mb-1">
                                                    <span class="text-muted small">Mức căng yêu cầu:</span>
                                                    <strong class="text-dark font-mono" id="summaryTensionDisplay">10.5
                                                        Kg (23.1 Lbs)</strong>
                                                </div>
                                                <div class="d-flex justify-content-between align-items-center">
                                                    <span class="text-muted small">Kiểu đan:</span>
                                                    <span class="text-dark small fw-semibold" id="summaryKnotDisplay">4
                                                        Nút Yonex</span>
                                                </div>
                                            </div>

                                            <div class="d-flex justify-content-between align-items-center mb-2">
                                                <span class="text-muted">Tiền cước chọn:</span>
                                                <span class="fw-bold font-mono text-dark" id="summaryStringCost">170,000 đồng</span>
                                            </div>

                                            <div class="d-flex justify-content-between align-items-center mb-2">
                                                <span class="text-muted">Công đan máy điện tử Yonex:</span>
                                                <span class="fw-bold font-mono text-dark" id="summaryLaborFee">30,000 đồng</span>
                                            </div>

                                            <div class="d-flex justify-content-between align-items-center mb-3">
                                                <span class="text-muted">Bảo dưỡng gen &amp; cân chỉnh khung:</span>
                                                <span
                                                    class="badge bg-success-subtle text-success border border-success-subtle px-2 py-1">MIỄN
                                                    PHÍ</span>
                                            </div>

                                            <div class="p-3 bg-white rounded-3 border mb-3">
                                                <div class="d-flex justify-content-between align-items-center">
                                                    <span class="fw-bold text-dark fs-6">TỔNG TIỀN DỰ KIẾN:</span>
                                                    <span class="fw-extrabold text-success font-mono fs-3"
                                                        id="summaryTotalCost">200,000 đồng</span>
                                                </div>
                                                <div class="small text-muted mt-1" style="font-size: 0.78rem;">
                                                    * Giá thực tế sẽ được Admin &amp; KTV thẩm định sau khi nhận vợt và
                                                    cập nhật tại mục Quản lý tiến độ.
                                                </div>
                                            </div>

                                            <!-- Nút Gửi Yêu Cầu Hoàn Chỉnh -->
                                            <button type="submit"
                                                class="btn btn-success w-100 py-3 rounded-pill fw-bold fs-5 shadow-lg d-flex align-items-center justify-content-center gap-2"
                                                id="btnSubmitStringing">
                                                <i class="bi bi-send-check-fill fs-4"></i>
                                                <span>Xác Nhận Đặt Lịch Căng Cước</span>
                                            </button>

                                            <div class="text-center mt-3 small text-muted">
                                                <i class="bi bi-shield-lock-fill text-success me-1"></i>
                                                Bảo hiểm đứt cước kỹ thuật 100% trong 24 giờ đầu.
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </form>
                    </main>

                    <jsp:include page="/views/layout/footer_v1.jsp" />
                    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
                    <script>
                        var currentStringPrice = 170000;
                        var laborFee = 30000;

                        function toggleRacketSource(type) {
                            var shopSec = document.getElementById('shopRacketSection');
                            var inputTen = document.getElementById('inputTenVot');
                            var hiddenId = document.getElementById('hiddenMaSanPham');
                            if (type === 'shop') {
                                shopSec.style.display = 'block';
                            } else {
                                shopSec.style.display = 'none';
                                hiddenId.value = '0';
                                inputTen.focus();
                            }
                        }

                        function handleSelectShopRacket(selectElem) {
                            var selectedOption = selectElem.options[selectElem.selectedIndex];
                            var racketName = selectedOption.getAttribute('data-name') || selectedOption.value;
                            var racketId = selectedOption.getAttribute('data-id') || '0';
                            if (racketName) {
                                document.getElementById('inputTenVot').value = racketName;
                                document.getElementById('hiddenMaSanPham').value = racketId;
                                document.getElementById('summaryRacketName').innerText = racketName;
                            }
                        }

                        document.getElementById('inputTenVot').addEventListener('input', function (e) {
                            document.getElementById('summaryRacketName').innerText = e.target.value.trim() || 'Vợt Cầu Lông';
                        });

                        function selectStringOption(elem, stringName, price) {
                            document.querySelectorAll('.string-card-option').forEach(function (card) {
                                card.classList.remove('active');
                            });
                            elem.classList.add('active');
                            document.getElementById('hiddenLoaiCuoc').value = stringName;
                            currentStringPrice = price;
                            updateCostSummary();
                        }

                        function syncTension(val, source) {
                            var num = parseFloat(val);
                            if (isNaN(num)) num = 10.5;
                            num = Math.round(num * 10) / 10;

                            if (source === 'number') {
                                document.getElementById('sliderTension').value = num;
                            } else {
                                document.getElementById('inputTensionKg').value = num.toFixed(1);
                            }

                            var lbs = (num * 2.20462).toFixed(1);
                            document.getElementById('displayTensionLbs').innerText = '≈ ' + lbs + ' Lbs';
                            document.getElementById('summaryTensionDisplay').innerText = num.toFixed(1) + ' Kg (' + lbs + ' Lbs)';

                            var advice = document.getElementById('tensionAdviceText');
                            if (num < 10.0) {
                                advice.innerHTML = '<strong>' + num.toFixed(1) + ' Kg:</strong> Mức căng êm tay, trợ lực tối đa, rất thích hợp cho nữ và người mới làm quen cầu lông.';
                            } else if (num <= 11.2) {
                                advice.innerHTML = '<strong>' + num.toFixed(1) + ' Kg:</strong> Mức căng tiêu chuẩn phong trào lý tưởng nhất, cân bằng giữa lực nảy, kiểm soát và độ bền dây.';
                            } else if (num <= 12.0) {
                                advice.innerHTML = '<strong>' + num.toFixed(1) + ' Kg:</strong> Mức căng cao cho người có lực cổ tay tốt, đập cầu uy lực, mặt cước đanh chắc.';
                            } else {
                                advice.innerHTML = '<strong>' + num.toFixed(1) + ' Kg:</strong> Mức căng chuyên nghiệp / Vận động viên, đòi hỏi kỹ thuật tiếp xúc cầu chuẩn xác và lực tay rất khoẻ.';
                            }
                        }

                        function setTension(kgVal) {
                            document.getElementById('inputTensionKg').value = kgVal.toFixed(1);
                            syncTension(kgVal, 'number');
                        }

                        document.getElementById('selectKieuDan').addEventListener('change', function (e) {
                            var text = e.target.options[e.target.selectedIndex].text;
                            var shortText = text.split('(')[0].trim();
                            document.getElementById('summaryKnotDisplay').innerText = shortText;
                        });

                        function updateCostSummary() {
                            var total = currentStringPrice + laborFee;
                            document.getElementById('summaryStringCost').innerText = currentStringPrice.toLocaleString('vi-VN') + ' đồng';
                            document.getElementById('summaryLaborFee').innerText = laborFee.toLocaleString('vi-VN') + ' đồng';
                            document.getElementById('summaryTotalCost').innerText = total.toLocaleString('vi-VN') + ' đồng';
                        }

                        document.addEventListener('DOMContentLoaded', function () {
                            updateCostSummary();
                        });
                    </script>
                </body>

                </html>