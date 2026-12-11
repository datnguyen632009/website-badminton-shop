<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>${not empty banner ? 'Cập Nhật' : 'Thêm'} Banner - Admin Badminton Shop</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
    <!-- Google Fonts Outfit & Plus Jakarta Sans & JetBrains Mono -->
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Open+Sans:ital,wght@0,300..800;1,300..800&family=Roboto:wght@300;400;500;700;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/admin.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/admin-modern.css?v=20260923_v5">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css?v=20260924_v1">
    <style>
        body { font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; background: #060911; color: #f8fafc; }
        h1, h2, h3, h4, h5, h6, .heading-font { font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; color: #f8fafc; }
        .font-mono { font-family: 'JetBrains Mono', monospace; }
        .form-label { color: #e2e8f0 !important; font-weight: 700; font-size: 0.85rem; letter-spacing: 0.5px; }
        .form-control {
            background-color: rgba(15, 23, 42, 0.75) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            border-radius: 14px;
        }
        .form-control:focus {
            background-color: rgba(15, 23, 42, 0.95) !important;
            border-color: #10b981 !important;
            box-shadow: 0 0 16px rgba(16, 185, 129, 0.35) !important;
        }
        .form-control::placeholder {
            color: rgba(148, 163, 184, 0.6) !important;
        }
        .input-group-text {
            background-color: rgba(15, 23, 42, 0.85) !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            color: #10b981 !important;
        }
        .preset-chip {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            background: rgba(16, 185, 129, 0.12);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.25);
            cursor: pointer;
            transition: all 0.2s;
        }
        .preset-chip:hover {
            background: rgba(16, 185, 129, 0.25);
            color: #ffffff;
            transform: translateY(-1px);
        }
    </style>
<link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/fullscreen-responsive-2026.css">
    <!-- CYBER V2 REVOLUTION ULTRA LUXURY ENGINE -->
    <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/cyber-v2-revolution.css?v=20261208_3">
</head>
<body class="cyber-body">
<div class="admin-shell">
    <jsp:include page="/views/layout/sidebar_admin_v2.jsp" />

    <div class="admin-main-wrap">
        <jsp:include page="/views/layout/admin_header_v2.jsp" />

        <main class="admin-main-content">
            <div class="w-100 mb-4">
                <div class="d-flex justify-content-between align-items-center mb-4">
                    <div>
                        <nav aria-label="breadcrumb">
                            <ol class="breadcrumb mb-1" style="font-size: 0.8rem;">
                                <li class="breadcrumb-item"><a href="${pageContext.request.contextPath}/admin/dashboard" class="text-decoration-none" style="color: #059669;">Dashboard</a></li>
                                <li class="breadcrumb-item"><a href="${pageContext.request.contextPath}/admin/banners" class="text-decoration-none" style="color: #059669;">Banners</a></li>
                                <li class="breadcrumb-item active text-muted">${not empty banner ? 'Cập Nhật' : 'Thêm'}</li>
                            </ol>
                        </nav>
                        <h3 class="fw-bold mb-0 text-white">${not empty banner ? 'Cập Nhật' : 'Thêm Mới'} Banner</h3>
                    </div>
                    <a href="${pageContext.request.contextPath}/admin/banners" class="btn btn-outline-secondary rounded-pill px-3">
                        <i class="bi bi-arrow-left"></i> Quay lại
                    </a>
                </div>

                <div class="card admin-glass-card admin-form-card border-0 rounded-4 overflow-hidden shadow-sm">
                    <div class="card-body p-4 p-md-5">
                        <form action="${pageContext.request.contextPath}/admin/banners/${not empty banner ? 'edit' : 'add'}" method="POST">
                            <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}">
                            <c:if test="${not empty banner}">
                                <input type="hidden" name="id" value="${banner.id}">
                            </c:if>
                            
                            <div class="row g-4">
                                <div class="col-lg-7">
                                    <div class="mb-3">
                                        <label for="title" class="form-label fw-bold text-light small text-uppercase">Tiêu Đề Banner <span class="text-danger">*</span></label>
                                        <input type="text" class="form-control rounded-3 py-2.5" id="title" name="title" 
                                               value="${banner.title}" required placeholder="VD: Yonex Astrox 88D Pro Giảm Giá">
                                    </div>
                                    
                                    <div class="mb-3">
                                        <div class="d-flex justify-content-between align-items-center mb-1">
                                            <label for="imageUrl" class="form-label fw-bold text-light small text-uppercase mb-0">Đường Dẫn Hình Ảnh (URL) <span class="text-danger">*</span></label>
                                            <span class="badge bg-dark-subtle text-muted border rounded-pill" style="font-size:0.7rem;">Khuyên dùng: 1200x450 px</span>
                                        </div>
                                        <div class="input-group">
                                            <span class="input-group-text border-end-0"><i class="bi bi-image text-emerald"></i></span>
                                            <input type="text" class="form-control rounded-end-3 py-2.5 border-start-0" id="imageUrl" name="imageUrl" 
                                                   value="${banner.imageUrl}" required placeholder="https://cdn.com/banner.jpg hoặc assets/img/banner.jpg"
                                                   oninput="updateBannerPreview(this.value)">
                                        </div>
                                        <div class="d-flex flex-wrap gap-2 mt-2">
                                            <span class="text-muted small align-self-center me-1">Ảnh mẫu:</span>
                                            <span class="preset-chip" onclick="document.getElementById('imageUrl').value='assets/img/hero_banner.png'; updateBannerPreview('assets/img/hero_banner.png');"><i class="bi bi-image"></i> Hero Banner 2026</span>
                                            <span class="preset-chip" onclick="document.getElementById('imageUrl').value='assets/img/login_bg.png'; updateBannerPreview('assets/img/login_bg.png');"><i class="bi bi-image"></i> Cyber Badminton Arena</span>
                                        </div>
                                    </div>
                                    
                                    <div class="mb-3">
                                        <label for="link" class="form-label fw-bold text-light small text-uppercase">Liên Kết Khi Click (Link) <span class="text-danger">*</span></label>
                                        <div class="input-group">
                                            <span class="input-group-text border-end-0"><i class="bi bi-link-45deg text-emerald"></i></span>
                                            <input type="text" class="form-control rounded-end-3 py-2.5 border-start-0" id="link" name="link" 
                                                   value="${banner.link}" required placeholder="VD: /products hoặc /product/detail?id=1">
                                        </div>
                                    </div>
                                    
                                    <div class="mb-4 pt-2">
                                        <div class="form-check form-switch p-0 ps-5">
                                            <input class="form-check-input ms-n5" type="checkbox" role="switch" id="active" name="active" value="true" 
                                                   <c:if test="${empty banner || banner.active}">checked</c:if>>
                                            <label class="form-check-label fw-semibold text-light" for="active">Kích hoạt hiển thị banner trên trang chủ</label>
                                            <div class="text-muted small">Banner sẽ được hiển thị trên thanh carousel trang chủ nếu bật.</div>
                                        </div>
                                    </div>
                                </div>

                                <div class="col-lg-5">
                                    <label class="form-label fw-bold text-light small text-uppercase mb-2">Xem Trước Banner (Live Preview)</label>
                                    <div class="border border-secondary-subtle rounded-4 p-3 bg-dark-subtle text-center position-relative overflow-hidden" style="min-height: 220px; display: flex; flex-direction: column; align-items: center; justify-content: center; background: rgba(15, 23, 42, 0.6) !important;">
                                        <div id="previewPlaceholder" class="${not empty banner.imageUrl ? 'd-none' : ''} text-muted py-4">
                                            <i class="bi bi-card-image fs-1 d-block mb-2 text-secondary opacity-50"></i>
                                            <span class="small fw-semibold">Nhập URL để xem trước banner</span>
                                        </div>
                                        <img id="bannerPreviewImg" 
                                             src="${not empty banner.imageUrl ? banner.imageUrl : ''}" 
                                             alt="Xem trước banner" 
                                             class="img-fluid rounded-3 shadow-sm ${empty banner.imageUrl ? 'd-none' : ''}" 
                                             style="max-height: 180px; width: 100%; object-fit: cover;"
                                             onerror="handleBannerPreviewError()">
                                        <div id="previewErrorMsg" class="d-none text-danger small mt-2">
                                            <i class="bi bi-exclamation-circle me-1"></i> Không thể tải hình ảnh từ URL này
                                        </div>
                                    </div>
                                </div>
                            </div>
                            
                            <div class="d-flex justify-content-end gap-2 pt-4 border-top mt-4">
                                <a href="${pageContext.request.contextPath}/admin/banners" class="btn btn-light border rounded-pill px-4 fw-semibold text-secondary">
                                    Hủy bỏ
                                </a>
                                <button type="submit" class="btn text-white px-5 py-2.5 fw-bold rounded-pill shadow-sm" style="background: linear-gradient(135deg, #059669, #10b981); border: none;">
                                    <i class="bi bi-save me-1.5"></i> ${not empty banner ? 'Cập Nhật' : 'Lưu Banner Mới'}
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

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
    function updateBannerPreview(url) {
        const previewImg = document.getElementById('bannerPreviewImg');
        const placeholder = document.getElementById('previewPlaceholder');
        const errorMsg = document.getElementById('previewErrorMsg');
        
        if (!url || url.trim() === '') {
            previewImg.classList.add('d-none');
            placeholder.classList.remove('d-none');
            errorMsg.classList.add('d-none');
            return;
        }
        
        errorMsg.classList.add('d-none');
        placeholder.classList.add('d-none');
        previewImg.classList.remove('d-none');
        previewImg.src = url.trim();
    }
    
    function handleBannerPreviewError() {
        const previewImg = document.getElementById('bannerPreviewImg');
        const errorMsg = document.getElementById('previewErrorMsg');
        previewImg.classList.add('d-none');
        errorMsg.classList.remove('d-none');
    }
</script>
    <!-- CYBER V2 REVOLUTION JAVASCRIPT ENGINE -->
    <script src="${pageContext.request.contextPath}/Javascript/ui/cyber-v2-revolution.js" defer></script>
</body>
</html>