<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Đặt Lịch Căng Cước Vợt V2 Cyber | BADMINTON SHOP 2026</title>
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#x1F3F8;</text></svg>">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/style.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/cyber-v2-revolution.css?v=20261208_3">
    <style>
        .cyber-stringing-banner {
            background: linear-gradient(135deg, rgba(6, 78, 59, 0.85) 0%, rgba(15, 23, 42, 0.95) 100%);
            border: 1px solid rgba(16, 185, 129, 0.35);
            border-radius: 24px;
            padding: 2.75rem 2.25rem;
            color: #ffffff;
            margin-bottom: 2rem;
            box-shadow: 0 15px 35px -10px rgba(16, 185, 129, 0.25);
            backdrop-filter: blur(12px);
        }
        .cyber-card-dark {
            background: rgba(30, 41, 59, 0.85);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            backdrop-filter: blur(10px);
        }
        .cyber-string-card {
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 16px;
            padding: 1.1rem;
            cursor: pointer;
            transition: all 0.25s ease;
            background: rgba(15, 23, 42, 0.6);
            height: 100%;
        }
        .cyber-string-card:hover {
            border-color: #10b981;
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(16, 185, 129, 0.25);
        }
        .cyber-string-card.active {
            border-color: #10b981;
            background: rgba(16, 185, 129, 0.12);
            box-shadow: 0 0 15px rgba(16, 185, 129, 0.3);
        }
    </style>
</head>
<body class="d-flex flex-column min-vh-100 cyber-body">
    <jsp:include page="/views/layout/header_v2.jsp" />

    <main class="container py-4 flex-grow-1 text-white">
        <!-- Hero Banner V2 Cyber -->
        <div class="cyber-stringing-banner position-relative overflow-hidden">
            <div class="row align-items-center">
                <div class="col-lg-8">
                    <span class="badge rounded-pill px-3 py-1.5 mb-2" style="background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4);">
                        <i class="bi bi-cpu-fill me-1"></i> CYBER STRINGING HUB 2026
                    </span>
                    <h1 class="h2 fw-bold text-white mb-2">Đặt Lịch Căng Cước Vợt Cầu Lông Chuyên Nghiệp</h1>
                    <p class="text-white-50 mb-3" style="max-width: 650px;">
                        Hệ thống đan máy điện tử Yonex Precision 9.0 Pro, thuật toán cân đối lực căng Haribito 4 nút &amp; 2 nút thi đấu. Đảm bảo chính xác từng 0.1kg cho các tay vợt.
                    </p>
                    <div class="d-flex flex-wrap gap-2">
                        <span class="badge bg-dark text-success border border-success border-opacity-50 px-3 py-2 rounded-pill">
                            <i class="bi bi-check-circle-fill me-1"></i> Sai số 0.05kg
                        </span>
                        <span class="badge bg-dark text-info border border-info border-opacity-50 px-3 py-2 rounded-pill">
                            <i class="bi bi-award-fill me-1"></i> Yonex Stringing Team
                        </span>
                        <span class="badge bg-dark text-warning border border-warning border-opacity-50 px-3 py-2 rounded-pill">
                            <i class="bi bi-shield-check me-1"></i> Bảo Hiểm 24H
                        </span>
                    </div>
                </div>
                <div class="col-lg-4 text-center text-lg-end mt-4 mt-lg-0">
                    <div class="d-inline-block p-3 rounded-4 border border-success border-opacity-25" style="background: rgba(15, 23, 42, 0.7);">
                        <div class="text-white-50 small mb-1">HOTLINE ĐIỀU PHỐI KỸ THUẬT</div>
                        <div class="h4 fw-bold text-success mb-0 font-mono">0914.340.309</div>
                        <div class="small text-white-50 mt-1">Showroom toàn quốc</div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Alerts -->
        <c:if test="${not empty sessionScope.successMessage}">
            <div class="alert alert-success alert-dismissible fade show rounded-4 border-0 shadow mb-4 p-4" role="alert" style="background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid #10b981;">
                <div class="d-flex align-items-center gap-3">
                    <i class="bi bi-check-circle-fill fs-2"></i>
                    <div>
                        <h5 class="fw-bold mb-1">Đặt Lịch Căng Cước Thành Công!</h5>
                        <p class="mb-0 text-white small">${sessionScope.successMessage}</p>
                    </div>
                </div>
                <button type="button" class="btn-close btn-close-white" data-bs-dismiss="alert"></button>
            </div>
            <c:remove var="successMessage" scope="session" />
        </c:if>
        <c:if test="${not empty sessionScope.errorMessage}">
            <div class="alert alert-danger alert-dismissible fade show rounded-4 border-0 shadow mb-4 p-4" role="alert" style="background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid #ef4444;">
                <div class="d-flex align-items-center gap-3">
                    <i class="bi bi-exclamation-triangle-fill fs-2"></i>
                    <div>
                        <h5 class="fw-bold mb-1">Thông Báo!</h5>
                        <p class="mb-0 text-white small">${sessionScope.errorMessage}</p>
                    </div>
                </div>
                <button type="button" class="btn-close btn-close-white" data-bs-dismiss="alert"></button>
            </div>
            <c:remove var="errorMessage" scope="session" />
        </c:if>

        <!-- Form Đặt Lịch -->
        <form action="${pageContext.request.contextPath}/stringing/booking" method="POST" id="stringingBookingFormV2">
            <input type="hidden" name="csrfToken" value="${csrfToken}">
            <input type="hidden" name="maSanPham" id="hiddenMaSanPhamV2" value="0">
            <input type="hidden" name="loaiCuoc" id="hiddenLoaiCuocV2" value="Yonex BG66 Ultimax (0.65mm) - Nổ tiếng, cực nảy">

            <div class="row g-4">
                <!-- Cột trái: Vợt, Cước & Mức căng -->
                <div class="col-lg-7">
                    <!-- BƯỚC 1: CÂY VỢT -->
                    <div class="card cyber-card-dark p-4 mb-4">
                        <div class="d-flex align-items-center justify-content-between mb-3 pb-3 border-bottom border-white border-opacity-10">
                            <h5 class="fw-bold mb-0 text-white d-flex align-items-center gap-2">
                                <span class="badge bg-success rounded-circle px-2 py-1 fs-6">1</span>
                                Cây Vợt Cần Căng Cước
                            </h5>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-bold text-white-50">Chọn Cây Vợt Của Shop / Đã Mua</label>
                            <select class="form-select bg-dark text-white border-secondary" id="selectShopRacketV2" onchange="handleSelectRacketV2(this)">
                                <option value="" data-name="" data-id="0">-- Nhấp chọn cây vợt trong hệ thống --</option>
                                <c:if test="${not empty userPurchasedRackets}">
                                    <optgroup label="🏸 Vợt trong đơn hàng bạn đã mua">
                                        <c:forEach var="ur" items="${userPurchasedRackets}">
                                            <option value="${ur.tenSanPham}" data-name="${ur.tenSanPham}" data-id="${ur.maSanPham}">
                                                ĐH#${ur.maDonHang} - ${ur.tenSanPham}
                                            </option>
                                        </c:forEach>
                                    </optgroup>
                                </c:if>
                                <optgroup label="🏸 Các dòng vợt chính hãng tại Shop">
                                    <c:forEach var="sp" items="${shopRackets}">
                                        <option value="${sp.tenSanPham}" data-name="${sp.tenSanPham}" data-id="${sp.maSanPham}">
                                            ${sp.tenSanPham} (#${sp.maSanPham})
                                        </option>
                                    </c:forEach>
                                </optgroup>
                            </select>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-bold text-white-50">Tên Cây Vợt Sẽ Căng <span class="text-danger">*</span></label>
                            <input type="text" class="form-control bg-dark text-white border-secondary" name="tenVot" id="inputTenVotV2" value="Apacs Z Ziggler" required placeholder="Nhập tên cây vợt...">
                        </div>
                    </div>

                    <!-- BƯỚC 2: LOẠI CƯỚC -->
                    <div class="card cyber-card-dark p-4 mb-4">
                        <div class="d-flex align-items-center justify-content-between mb-3 pb-3 border-bottom border-white border-opacity-10">
                            <h5 class="fw-bold mb-0 text-white d-flex align-items-center gap-2">
                                <span class="badge bg-success rounded-circle px-2 py-1 fs-6">2</span>
                                Chọn Loại Cước Cầu Lông Cao Cấp
                            </h5>
                            <span class="badge bg-success text-dark fw-bold">Chính Hãng</span>
                        </div>

                        <div class="row g-3">
                            <div class="col-md-6">
                                <div class="cyber-string-card active" onclick="selectStringV2(this, 'Yonex BG66 Ultimax (0.65mm) - Nổ tiếng, cực nảy', 170000)">
                                    <div class="d-flex justify-content-between align-items-start mb-1">
                                        <span class="badge bg-success text-dark fw-bold">BEST SELLER</span>
                                        <span class="text-success fw-bold font-mono">170.000 đồng</span>
                                    </div>
                                    <div class="fw-bold text-white fs-6">Yonex BG66 Ultimax</div>
                                    <div class="text-white-50 small">Đường kính 0.65mm &bull; Âm thanh nổ to, trợ lực tối đa</div>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="cyber-string-card" onclick="selectStringV2(this, 'Yonex BG65 (0.70mm) - Bền bỉ kinh điển', 120000)">
                                    <div class="d-flex justify-content-between align-items-start mb-1">
                                        <span class="badge bg-primary text-white fw-bold">BỀN BỈ</span>
                                        <span class="text-success fw-bold font-mono">120.000 đồng</span>
                                    </div>
                                    <div class="fw-bold text-white fs-6">Yonex BG65 Tiêu Chuẩn</div>
                                    <div class="text-white-50 small">Đường kính 0.70mm &bull; Bền bỉ kinh điển, giữ cân cực lâu</div>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="cyber-string-card" onclick="selectStringV2(this, 'Yonex BG80 (0.68mm) - Âm thanh vang, lực đập mạnh', 170000)">
                                    <div class="d-flex justify-content-between align-items-start mb-1">
                                        <span class="badge bg-danger text-white fw-bold">TẤN CÔNG</span>
                                        <span class="text-success fw-bold font-mono">170.000 đồng</span>
                                    </div>
                                    <div class="fw-bold text-white fs-6">Yonex BG80</div>
                                    <div class="text-white-50 small">Đường kính 0.68mm &bull; Mặt nhám bám cầu, cú Smash uy lực</div>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="cyber-string-card" onclick="selectStringV2(this, 'Yonex Exbolt 65 (0.65mm) - Nhanh, nảy và siêu bền', 190000)">
                                    <div class="d-flex justify-content-between align-items-start mb-1">
                                        <span class="badge bg-warning text-dark fw-bold">FORGED FIBER</span>
                                        <span class="text-success fw-bold font-mono">190.000 đồng</span>
                                    </div>
                                    <div class="fw-bold text-white fs-6">Yonex Exbolt 65</div>
                                    <div class="text-white-50 small">Đường kính 0.65mm &bull; Sợi rèn thế hệ mới, thoát cầu siêu tốc</div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- BƯỚC 3: MỨC CĂNG & KIỂU ĐAN -->
                    <div class="card cyber-card-dark p-4 mb-4">
                        <div class="d-flex align-items-center justify-content-between mb-3 pb-3 border-bottom border-white border-opacity-10">
                            <h5 class="fw-bold mb-0 text-white d-flex align-items-center gap-2">
                                <span class="badge bg-success rounded-circle px-2 py-1 fs-6">3</span>
                                Mức Căng &amp; Kiểu Đan
                            </h5>
                        </div>

                        <div class="row align-items-center mb-3">
                            <div class="col-sm-6">
                                <label class="form-label text-white-50 small fw-bold">MỨC CĂNG ĐIỆN TỬ (KG):</label>
                                <div class="d-flex align-items-center gap-2">
                                    <input type="number" name="soKyCangKg" id="inputTensionKgV2" class="form-control form-control-lg bg-dark text-success fw-bold font-mono text-center border-secondary" style="width: 120px;" min="8.0" max="14.0" step="0.1" value="10.5" oninput="syncTensionV2(this.value)">
                                    <span class="fs-4 fw-bold">Kg</span>
                                    <span class="badge bg-dark text-info border border-info border-opacity-25 font-mono ms-2 px-3 py-2" id="displayLbsV2">≈ 23.1 Lbs</span>
                                </div>
                            </div>
                            <div class="col-sm-6 mt-3 mt-sm-0">
                                <label class="form-label text-white-50 small fw-bold">KIỂU ĐAN:</label>
                                <select class="form-select bg-dark text-white border-secondary" name="kieuDan" id="selectKieuDanV2">
                                    <option value="Đan 4 Nút Chuẩn Thi Đấu Yonex" selected>Đan 4 Nút Yonex Chuẩn Thi Đấu</option>
                                    <option value="Đan 4 Nút Haribito Nhật Bản">Đan 4 Nút Haribito Nhật Bản</option>
                                    <option value="Đan 2 Nút Tiêu Chuẩn">Đan 2 Nút Tiêu Chuẩn</option>
                                </select>
                            </div>
                        </div>

                        <div class="mb-0">
                            <label class="form-label text-white-50 small fw-bold">GHI CHÚ KỸ THUẬT:</label>
                            <textarea class="form-control bg-dark text-white border-secondary" name="ghiChu" rows="2" placeholder="Yêu cầu kiểm tra gen, cân gấp..."></textarea>
                        </div>
                    </div>
                </div>

                <!-- Cột phải: Thông tin liên hệ & Bảng giá -->
                <div class="col-lg-5">
                    <div class="card cyber-card-dark p-4 mb-4">
                        <h5 class="fw-bold mb-3 text-white"><i class="bi bi-person-fill text-success me-2"></i>Thông Tin Người Đặt</h5>
                        <div class="mb-3">
                            <label class="form-label text-white-50 small fw-bold">Họ và Tên</label>
                            <input type="text" class="form-control bg-dark text-white border-secondary" name="tenKhachHang" value="${not empty currentUser ? currentUser.hoTen : 'Nguyễn Tiến Đạt'}" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label text-white-50 small fw-bold">Số Điện Thoại</label>
                            <input type="tel" class="form-control bg-dark text-white border-secondary font-mono" name="soDienThoai" value="${not empty currentUser ? currentUser.soDienThoai : '0914340309'}" required>
                        </div>
                        <div class="mb-0">
                            <label class="form-label text-white-50 small fw-bold">Showroom Gửi Vợt</label>
                            <select class="form-select bg-dark text-white border-secondary" name="chiNhanhNhanVot">
                                <option value="Showroom Đà Nẵng: 498/6 Nguyễn Tri Phương" selected>Showroom Đà Nẵng: 498/6 Nguyễn Tri Phương</option>
                                <option value="Showroom Hà Nội: 125 Cầu Giấy">Showroom Hà Nội: 125 Cầu Giấy</option>
                                <option value="Showroom TP.HCM: 580 Lê Hồng Phong">Showroom TP.HCM: 580 Lê Hồng Phong</option>
                            </select>
                        </div>
                    </div>

                    <div class="card cyber-card-dark p-4 mb-4 border-success border-opacity-50">
                        <h5 class="fw-bold mb-3 text-success d-flex align-items-center gap-2">
                            <i class="bi bi-calculator-fill"></i>
                            Tóm Tắt Chi Phí Tạm Tính
                        </h5>
                        <div class="d-flex justify-content-between mb-2">
                            <span class="text-white-50">Tiền cước:</span>
                            <span class="fw-bold font-mono text-white" id="summaryStringCostV2">170,000 đồng</span>
                        </div>
                        <div class="d-flex justify-content-between mb-2">
                            <span class="text-white-50">Công máy điện tử Yonex:</span>
                            <span class="fw-bold font-mono text-white">30,000 đồng</span>
                        </div>
                        <div class="d-flex justify-content-between mb-3">
                            <span class="text-white-50">Bảo dưỡng gen:</span>
                            <span class="badge bg-success-subtle text-success border border-success-subtle">0 đồng (FREE)</span>
                        </div>
                        <div class="p-3 bg-dark rounded-3 border border-secondary mb-3">
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="fw-bold text-white-50">TỔNG CỘNG:</span>
                                <span class="fw-bold text-success font-mono fs-3" id="summaryTotalV2">200,000 đồng</span>
                            </div>
                        </div>

                        <button type="submit" class="btn btn-success w-100 py-3 rounded-pill fw-bold fs-5 shadow-lg">
                            <i class="bi bi-send-check-fill me-2"></i> Xác Nhận Đặt Lịch Ngay
                        </button>
                    </div>
                </div>
            </div>
        </form>
    </main>

    <jsp:include page="/views/layout/footer_v2.jsp" />
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        var priceV2 = 170000;
        var laborV2 = 30000;

        function handleSelectRacketV2(sel) {
            var name = sel.options[sel.selectedIndex].getAttribute('data-name');
            var id = sel.options[sel.selectedIndex].getAttribute('data-id') || '0';
            if (name) {
                document.getElementById('inputTenVotV2').value = name;
                document.getElementById('hiddenMaSanPhamV2').value = id;
            }
        }

        function selectStringV2(el, name, pr) {
            document.querySelectorAll('.cyber-string-card').forEach(function(c) { c.classList.remove('active'); });
            el.classList.add('active');
            document.getElementById('hiddenLoaiCuocV2').value = name;
            priceV2 = pr;
            document.getElementById('summaryStringCostV2').innerText = priceV2.toLocaleString('vi-VN') + ' đồng';
            document.getElementById('summaryTotalV2').innerText = (priceV2 + laborV2).toLocaleString('vi-VN') + ' đồng';
        }

        function syncTensionV2(val) {
            var num = parseFloat(val) || 10.5;
            document.getElementById('displayLbsV2').innerText = '≈ ' + (num * 2.20462).toFixed(1) + ' Lbs';
        }
    </script>
</body>
</html>
