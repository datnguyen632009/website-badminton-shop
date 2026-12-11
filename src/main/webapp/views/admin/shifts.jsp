<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <jsp:include page="/views/layout/admin_adaptive_head.jsp">
        <jsp:param name="pageTitle" value="Quản Lý Ca Làm Việc POS" />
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
                        <span class="vip-hologram-tag mb-2 d-inline-block"><i class="bi bi-clock-history me-1"></i>CA_LAM_VIEC</span>
                        <h2 class="fw-bold mb-1">Quản Lý Ca Làm Việc &amp; Chốt Sổ Két Tiền POS</h2>
                        <p class="text-white-50 mb-0 small">Theo dõi mở ca, doanh thu tiền mặt/chuyển khoản, kiểm kê cuối ca và tự động tính chênh lệch.</p>
                    </div>
                    <div class="d-flex gap-2">
                        <span class="badge bg-success px-3 py-2 rounded-pill font-mono">Đang mở: ${openCount}</span>
                        <span class="badge bg-dark bg-opacity-50 border px-3 py-2 rounded-pill font-mono">Đã chốt: ${closedCount}</span>
                    </div>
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
                <c:choose>
                    <c:when test="${empty openShift}">
                        <div class="col-12">
                            <div class="card border-0 shadow-sm rounded-4 p-4 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                                <h6 class="fw-bold mb-3"><i class="bi bi-play-circle-fill text-success me-1"></i>Mở Ca Làm Việc Mới</h6>
                                <form action="${pageContext.request.contextPath}/admin/shifts" method="POST" class="row g-3 align-items-end">
                                    <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                    <input type="hidden" name="action" value="openShift" />
                                    <div class="col-md-5"><label class="form-label small fw-bold">Nhân viên trực ca</label><input type="text" name="tenNhanVien" class="form-control" value="${fn:escapeXml(sessionScope.user.hoTen)}" required /></div>
                                    <div class="col-md-4"><label class="form-label small fw-bold">Tiền mặt đầu ca (đồng)</label><input type="number" name="tienMatDauCa" class="form-control font-mono" value="1000000" min="0" step="1000" required /></div>
                                    <div class="col-md-3 d-grid"><button type="submit" class="btn btn-success rounded-pill fw-bold">Mở Ca Ngay</button></div>
                                </form>
                            </div>
                        </div>
                    </c:when>
                    <c:otherwise>
                        <div class="col-lg-6">
                            <div class="card border-0 shadow-sm rounded-4 p-4 h-100 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                                <div class="d-flex justify-content-between align-items-center mb-3">
                                    <h6 class="fw-bold mb-0"><i class="bi bi-cash-coin text-success me-1"></i>Ghi Doanh Thu Ca #${openShift.maCa} (${fn:escapeXml(openShift.tenNhanVien)})</h6>
                                    <span class="badge bg-success rounded-pill">ĐANG MỞ</span>
                                </div>
                                <form action="${pageContext.request.contextPath}/admin/shifts" method="POST" class="row g-2 align-items-end">
                                    <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                    <input type="hidden" name="action" value="addRevenue" />
                                    <input type="hidden" name="maCa" value="${openShift.maCa}" />
                                    <div class="col-sm-4"><label class="form-label small fw-bold">Tiền mặt (+)</label><input type="number" name="cashAmount" class="form-control form-control-sm font-mono" value="0" min="0" step="1000" /></div>
                                    <div class="col-sm-4"><label class="form-label small fw-bold">Chuyển khoản (+)</label><input type="number" name="bankAmount" class="form-control form-control-sm font-mono" value="0" min="0" step="1000" /></div>
                                    <div class="col-sm-4 d-grid"><button type="submit" class="btn btn-primary btn-sm rounded-pill fw-bold">Cộng Doanh Thu</button></div>
                                </form>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="card border-0 shadow-sm rounded-4 p-4 h-100 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                                <h6 class="fw-bold mb-3"><i class="bi bi-lock-fill text-warning me-1"></i>Chốt Sổ Cuối Ca #${openShift.maCa}</h6>
                                <form action="${pageContext.request.contextPath}/admin/shifts" method="POST" class="row g-2 align-items-end">
                                    <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                    <input type="hidden" name="action" value="closeShift" />
                                    <input type="hidden" name="maCa" value="${openShift.maCa}" />
                                    <div class="col-sm-4"><label class="form-label small fw-bold">Tiền kiểm kê</label><input type="number" name="tienMatKiemKeCuoiCa" class="form-control form-control-sm font-mono" min="0" step="1000" required /></div>
                                    <div class="col-sm-5"><label class="form-label small fw-bold">Ghi chú giải trình</label><input type="text" name="ghiChuGiaiTrinh" class="form-control form-control-sm" placeholder="Khớp két / ghi chú..." /></div>
                                    <div class="col-sm-3 d-grid"><button type="submit" class="btn btn-warning btn-sm rounded-pill fw-bold">Chốt Ca</button></div>
                                </form>
                            </div>
                        </div>
                    </c:otherwise>
                </c:choose>
            </div>

            <div class="card border-0 shadow-sm rounded-4 overflow-hidden ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead><tr><th class="ps-4">Mã Ca</th><th>Nhân Viên</th><th>Giờ Mở / Đóng</th><th class="text-end">Đầu Ca</th><th class="text-end">DT Tiền Mặt</th><th class="text-end">DT CK</th><th class="text-end">Kiểm Kê</th><th class="text-end">Chênh Lệch</th><th class="pe-4 text-center">Trạng Thái</th></tr></thead>
                        <tbody>
                        <c:forEach var="s" items="${shifts}">
                            <tr>
                                <td class="ps-4 font-mono fw-bold">#${s.maCa}</td>
                                <td>${fn:escapeXml(s.tenNhanVien)}</td>
                                <td class="small font-mono">
                                    <div><fmt:formatDate value="${s.gioMoCa}" pattern="dd/MM HH:mm"/></div>
                                    <c:if test="${not empty s.gioDongCa}"><div class="text-muted"><fmt:formatDate value="${s.gioDongCa}" pattern="dd/MM HH:mm"/></div></c:if>
                                </td>
                                <td class="text-end font-mono"><fmt:formatNumber value="${s.tienMatDauCa}" type="number"/> đ</td>
                                <td class="text-end font-mono text-success"><fmt:formatNumber value="${s.doanhThuTienMat}" type="number"/> đ</td>
                                <td class="text-end font-mono text-info"><fmt:formatNumber value="${s.doanhThuChuyenKhoan}" type="number"/> đ</td>
                                <td class="text-end font-mono"><fmt:formatNumber value="${s.tienMatKiemKeCuoiCa}" type="number"/> đ</td>
                                <td class="text-end font-mono fw-bold ${s.chenhLech lt 0 ? 'text-danger' : 'text-success'}"><fmt:formatNumber value="${s.chenhLech}" type="number"/> đ</td>
                                <td class="pe-4 text-center"><span class="badge ${s.trangThai eq 'DANG_MO' ? 'bg-success' : 'bg-secondary'} rounded-pill">${fn:escapeXml(s.trangThai)}</span></td>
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
