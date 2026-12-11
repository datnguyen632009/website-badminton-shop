<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <jsp:include page="/views/layout/admin_adaptive_head.jsp">
        <jsp:param name="pageTitle" value="Cấu Hình Hệ Thống" />
    </jsp:include>
</head>
<body class="${isV2Theme ? 'cyber-body' : 'bg-light'}">
<div class="admin-shell">
    <jsp:include page="${isV2Theme ? '/views/layout/sidebar_admin_v2.jsp' : '/views/layout/sidebar_admin_v1.jsp'}" />
    <div class="admin-main-wrap">
        <jsp:include page="${isV2Theme ? '/views/layout/admin_header_v2.jsp' : '/views/layout/admin_header_v1.jsp'}" />
        <main class="admin-main-content">
            <div class="admin-hero-banner admin-hero-banner-vip border-beam-pro position-relative overflow-hidden mb-4 p-4 text-white">
                <div class="d-flex flex-wrap justify-content-between align-items-center gap-3">
                    <div>
                        <span class="vip-hologram-tag mb-2 d-inline-block"><i class="bi bi-sliders2 me-1"></i>SYSTEM_CONFIG</span>
                        <h2 class="fw-bold mb-1">Cấu Hình Tham Số Hệ Thống &amp; Kill-Switch</h2>
                        <p class="text-white-50 mb-0 small">Quản lý cờ bảo trì, ngắt cổng thanh toán, ngưỡng Freeship và thuế suất VAT trực tiếp từ CSDL.</p>
                    </div>
                    <span class="badge bg-dark bg-opacity-50 border px-3 py-2 rounded-pill font-mono">${fn:length(configs)} tham số</span>
                </div>
            </div>

            <c:if test="${not empty sessionScope.successMessage}">
                <div class="alert alert-success alert-dismissible fade show rounded-4 shadow-sm mb-3">${fn:escapeXml(sessionScope.successMessage)}<button type="button" class="btn-close" data-bs-dismiss="alert"></button></div>
                <c:remove var="successMessage" scope="session" />
            </c:if>
            <c:if test="${not empty sessionScope.errorMessage}">
                <div class="alert alert-danger alert-dismissible fade show rounded-4 shadow-sm mb-3">${fn:escapeXml(sessionScope.errorMessage)}<button type="button" class="btn-close" data-bs-dismiss="alert"></button></div>
                <c:remove var="errorMessage" scope="session" />
            </c:if>

            <div class="row g-3 mb-4">
                <div class="col-md-6">
                    <div class="card border-0 shadow-sm rounded-4 p-3 h-100 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                        <div class="d-flex justify-content-between align-items-center">
                            <div>
                                <h6 class="fw-bold mb-1"><i class="bi bi-cone-striped text-warning me-1"></i>Chế Độ Bảo Trì (Maintenance Mode)</h6>
                                <small class="${isV2Theme ? 'text-white-50' : 'text-muted'}">Trạng thái: <strong class="${maintenanceMode ? 'text-danger' : 'text-success'}">${maintenanceMode ? 'ĐANG BẬT' : 'HOẠT ĐỘNG BÌNH THƯỜNG'}</strong></small>
                            </div>
                            <form action="${pageContext.request.contextPath}/admin/system-config" method="POST">
                                <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                <input type="hidden" name="action" value="toggleFlag" />
                                <input type="hidden" name="configKey" value="SYSTEM_MAINTENANCE_MODE" />
                                <button type="submit" class="btn btn-sm ${maintenanceMode ? 'btn-success' : 'btn-warning'} rounded-pill px-3 fw-bold">
                                    ${maintenanceMode ? 'Tắt Bảo Trì' : 'Bật Bảo Trì'}
                                </button>
                            </form>
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="card border-0 shadow-sm rounded-4 p-3 h-100 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                        <div class="d-flex justify-content-between align-items-center">
                            <div>
                                <h6 class="fw-bold mb-1"><i class="bi bi-shield-exclamation text-danger me-1"></i>Kill-Switch Cổng Thanh Toán</h6>
                                <small class="${isV2Theme ? 'text-white-50' : 'text-muted'}">Trạng thái: <strong class="${paymentKillSwitch ? 'text-danger' : 'text-success'}">${paymentKillSwitch ? 'ĐANG NGẮT KHẨN CẤP' : 'BÌNH THƯỜNG'}</strong></small>
                            </div>
                            <form action="${pageContext.request.contextPath}/admin/system-config" method="POST">
                                <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                <input type="hidden" name="action" value="toggleFlag" />
                                <input type="hidden" name="configKey" value="PAYMENT_KILL_SWITCH" />
                                <button type="submit" class="btn btn-sm ${paymentKillSwitch ? 'btn-success' : 'btn-danger'} rounded-pill px-3 fw-bold">
                                    ${paymentKillSwitch ? 'Mở Lại Thanh Toán' : 'Ngắt Thanh Toán'}
                                </button>
                            </form>
                        </div>
                    </div>
                </div>
            </div>

            <div class="card border-0 shadow-sm rounded-4 mb-4 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                <div class="card-body p-4">
                    <h6 class="fw-bold mb-3"><i class="bi bi-plus-circle text-success me-1"></i>Thêm / Cập Nhật Tham Số</h6>
                    <form action="${pageContext.request.contextPath}/admin/system-config" method="POST" class="row g-2 align-items-end">
                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                        <input type="hidden" name="action" value="saveConfig" />
                        <div class="col-md-3"><label class="form-label small fw-bold">Khóa (ConfigKey)</label><input type="text" name="configKey" class="form-control font-mono" placeholder="VD: STORE_HOTLINE" required /></div>
                        <div class="col-md-3"><label class="form-label small fw-bold">Giá trị (ConfigValue)</label><input type="text" name="configValue" class="form-control" required /></div>
                        <div class="col-md-4"><label class="form-label small fw-bold">Mô tả</label><input type="text" name="description" class="form-control" /></div>
                        <div class="col-md-2 d-grid"><button type="submit" class="btn btn-success fw-bold rounded-pill">Lưu Tham Số</button></div>
                    </form>
                </div>
            </div>

            <div class="card border-0 shadow-sm rounded-4 overflow-hidden ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead><tr><th class="ps-4">ConfigKey</th><th>Giá Trị Hiện Tại</th><th>Mô Tả</th><th>Cập Nhật Bởi</th><th class="pe-4 text-end">Lưu Nhanh</th></tr></thead>
                        <tbody>
                        <c:forEach var="cfg" items="${configs}">
                            <tr>
                                <td class="ps-4 font-mono fw-bold text-primary">${fn:escapeXml(cfg.configKey)}</td>
                                <td>
                                    <form action="${pageContext.request.contextPath}/admin/system-config" method="POST" class="d-flex gap-2 align-items-center">
                                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                        <input type="hidden" name="action" value="saveConfig" />
                                        <input type="hidden" name="configKey" value="${fn:escapeXml(cfg.configKey)}" />
                                        <input type="hidden" name="description" value="${fn:escapeXml(cfg.description)}" />
                                        <input type="text" name="configValue" value="${fn:escapeXml(cfg.configValue)}" class="form-control form-control-sm font-mono" required />
                                        <button type="submit" class="btn btn-sm btn-outline-success rounded-pill px-3">Lưu</button>
                                    </form>
                                </td>
                                <td class="small">${fn:escapeXml(cfg.description)}</td>
                                <td class="small font-mono">${fn:escapeXml(cfg.updatedBy)}</td>
                                <td class="pe-4 text-end small font-mono"><fmt:formatDate value="${cfg.lastUpdated}" pattern="dd/MM/yyyy HH:mm" /></td>
                            </tr>
                        </c:forEach>
                        </tbody>
                    </table>
                </div>
            </div>
        </main>
        <jsp:include page="${isV2Theme ? '/views/layout/footer_v2.jsp' : '/views/layout/footer_v1.jsp'}" />
    </div>
</div>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<c:if test="${isV2Theme}"><script src="${pageContext.request.contextPath}/Javascript/ui/cyber-v2-revolution.js" defer></script></c:if>
</body>
</html>
