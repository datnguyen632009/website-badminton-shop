<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <jsp:include page="/views/layout/admin_adaptive_head.jsp">
        <jsp:param name="pageTitle" value="Quản Lý Nhà Cung Cấp" />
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
                        <span class="vip-hologram-tag mb-2 d-inline-block"><i class="bi bi-truck me-1"></i>NHA_CUNG_CAP</span>
                        <h2 class="fw-bold mb-1">Quản Lý Nhà Cung Cấp &amp; Đại Lý Phân Phối</h2>
                        <p class="text-white-50 mb-0 small">Danh bạ hãng phân phối Yonex, Victor, Li-Ning, Mizuno phục vụ nhập kho và xuất chứng từ.</p>
                    </div>
                    <span class="badge bg-success px-3 py-2 rounded-pill font-mono">Đang hợp tác: ${activeCount}/${fn:length(suppliers)}</span>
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

            <div class="card border-0 shadow-sm rounded-4 mb-4 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                <div class="card-body p-4">
                    <h6 class="fw-bold mb-3"><i class="bi bi-building-add text-success me-1"></i>Thêm Nhà Cung Cấp Mới</h6>
                    <form action="${pageContext.request.contextPath}/admin/suppliers" method="POST" class="row g-2 align-items-end">
                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                        <input type="hidden" name="action" value="create" />
                        <div class="col-md-3"><label class="form-label small fw-bold">Tên NCC *</label><input type="text" name="tenNCC" class="form-control" required /></div>
                        <div class="col-md-2"><label class="form-label small fw-bold">Hãng phân phối</label><input type="text" name="hangPhanPhoi" class="form-control" placeholder="Yonex, Victor..." /></div>
                        <div class="col-md-2"><label class="form-label small fw-bold">Mã số thuế</label><input type="text" name="maSoThue" class="form-control font-mono" /></div>
                        <div class="col-md-2"><label class="form-label small fw-bold">SĐT</label><input type="text" name="soDienThoai" class="form-control font-mono" /></div>
                        <div class="col-md-3"><label class="form-label small fw-bold">Email</label><input type="email" name="email" class="form-control" /></div>
                        <div class="col-md-9"><label class="form-label small fw-bold">Địa chỉ kho / trụ sở</label><input type="text" name="diaChi" class="form-control" /></div>
                        <div class="col-md-3 d-grid"><button type="submit" class="btn btn-success rounded-pill fw-bold"><i class="bi bi-plus-lg me-1"></i>Thêm Nhà Cung Cấp</button></div>
                    </form>
                </div>
            </div>

            <div class="card border-0 shadow-sm rounded-4 mb-3 p-3 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                <form action="${pageContext.request.contextPath}/admin/suppliers" method="GET" class="row g-2 align-items-center">
                    <div class="col-md-9"><input type="text" name="q" value="${fn:escapeXml(searchQuery)}" class="form-control rounded-pill" placeholder="Tìm theo tên NCC, hãng phân phối, SĐT, MST..." /></div>
                    <div class="col-md-3 d-grid"><button type="submit" class="btn btn-outline-success rounded-pill fw-bold"><i class="bi bi-search me-1"></i>Tìm Kiếm</button></div>
                </form>
            </div>

            <div class="card border-0 shadow-sm rounded-4 overflow-hidden ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead><tr><th class="ps-4">ID</th><th>Nhà Cung Cấp</th><th>Hãng / MST</th><th>Liên Hệ</th><th>Trạng Thái</th><th class="pe-4 text-end">Thao Tác</th></tr></thead>
                        <tbody>
                        <c:forEach var="ncc" items="${suppliers}">
                            <tr>
                                <td class="ps-4 font-mono fw-bold">#${ncc.maNCC}</td>
                                <td><div class="fw-bold">${fn:escapeXml(ncc.tenNCC)}</div><small class="${isV2Theme ? 'text-white-50' : 'text-muted'}">${fn:escapeXml(ncc.diaChi)}</small></td>
                                <td><span class="badge bg-primary-subtle text-primary">${fn:escapeXml(ncc.hangPhanPhoi)}</span><div class="small font-mono mt-1">MST: ${fn:escapeXml(ncc.maSoThue)}</div></td>
                                <td class="small font-mono"><div>${fn:escapeXml(ncc.soDienThoai)}</div><div>${fn:escapeXml(ncc.email)}</div></td>
                                <td><span class="badge ${ncc.trangThai == 1 ? 'bg-success' : 'bg-secondary'} rounded-pill">${ncc.trangThai == 1 ? 'Hoạt động' : 'Ngừng'}</span></td>
                                <td class="pe-4 text-end text-nowrap">
                                    <button type="button" class="btn btn-sm btn-outline-primary rounded-pill" data-bs-toggle="modal" data-bs-target="#editNccModal${ncc.maNCC}">Sửa</button>
                                    <form action="${pageContext.request.contextPath}/admin/suppliers" method="POST" class="d-inline">
                                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                        <input type="hidden" name="action" value="toggleStatus" />
                                        <input type="hidden" name="maNCC" value="${ncc.maNCC}" />
                                        <button type="submit" class="btn btn-sm btn-outline-warning rounded-pill">Đổi TT</button>
                                    </form>
                                    <form action="${pageContext.request.contextPath}/admin/suppliers" method="POST" class="d-inline">
                                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                        <input type="hidden" name="action" value="delete" />
                                        <input type="hidden" name="maNCC" value="${ncc.maNCC}" />
                                        <button type="submit" class="btn btn-sm btn-outline-danger rounded-pill" onclick="return confirm('Xóa nhà cung cấp này?');">Xóa</button>
                                    </form>
                                    <div class="modal fade text-start" id="editNccModal${ncc.maNCC}" tabindex="-1" aria-hidden="true">
                                        <div class="modal-dialog modal-dialog-centered">
                                            <div class="modal-content rounded-4 ${isV2Theme ? 'bg-dark text-white border border-secondary' : ''}">
                                                <form action="${pageContext.request.contextPath}/admin/suppliers" method="POST">
                                                    <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                                    <input type="hidden" name="action" value="update" />
                                                    <input type="hidden" name="maNCC" value="${ncc.maNCC}" />
                                                    <div class="modal-header"><h6 class="modal-title fw-bold">Cập Nhật NCC #${ncc.maNCC}</h6><button type="button" class="btn-close ${isV2Theme ? 'btn-close-white' : ''}" data-bs-dismiss="modal"></button></div>
                                                    <div class="modal-body row g-2">
                                                        <div class="col-12"><label class="form-label small fw-bold">Tên NCC *</label><input type="text" name="tenNCC" value="${fn:escapeXml(ncc.tenNCC)}" class="form-control" required /></div>
                                                        <div class="col-6"><label class="form-label small fw-bold">Hãng phân phối</label><input type="text" name="hangPhanPhoi" value="${fn:escapeXml(ncc.hangPhanPhoi)}" class="form-control" /></div>
                                                        <div class="col-6"><label class="form-label small fw-bold">MST</label><input type="text" name="maSoThue" value="${fn:escapeXml(ncc.maSoThue)}" class="form-control font-mono" /></div>
                                                        <div class="col-6"><label class="form-label small fw-bold">SĐT</label><input type="text" name="soDienThoai" value="${fn:escapeXml(ncc.soDienThoai)}" class="form-control font-mono" /></div>
                                                        <div class="col-6"><label class="form-label small fw-bold">Email</label><input type="email" name="email" value="${fn:escapeXml(ncc.email)}" class="form-control" /></div>
                                                        <div class="col-12"><label class="form-label small fw-bold">Địa chỉ</label><input type="text" name="diaChi" value="${fn:escapeXml(ncc.diaChi)}" class="form-control" /></div>
                                                    </div>
                                                    <div class="modal-footer"><button type="button" class="btn btn-secondary btn-sm rounded-pill" data-bs-dismiss="modal">Đóng</button><button type="submit" class="btn btn-success btn-sm rounded-pill px-3 fw-bold">Lưu Thay Đổi</button></div>
                                                </form>
                                            </div>
                                        </div>
                                    </div>
                                </td>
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
