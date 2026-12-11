<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
<!DOCTYPE html>
<html lang="vi">
<head>
    <jsp:include page="/views/layout/admin_adaptive_head.jsp">
        <jsp:param name="pageTitle" value="Hộp Thư Thông Báo Hệ Thống" />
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
                        <span class="vip-hologram-tag mb-2 d-inline-block"><i class="bi bi-inbox-fill me-1"></i>THONG_BAO (SQL REALTIME)</span>
                        <h2 class="fw-bold mb-1">Hộp Thư Thông Báo Quản Trị</h2>
                        <p class="text-white-50 mb-0 small">Toàn bộ thông báo thật từ CSDL: đơn hàng, xác nhận chuyển khoản VietQR, liên hệ CSKH, đan vợt &amp; bảo hành.</p>
                    </div>
                    <div class="d-flex align-items-center gap-2">
                        <span class="badge bg-dark bg-opacity-50 border px-3 py-2 rounded-pill font-mono">
                            ${unreadCount} chưa đọc / ${fn:length(notifications)} tin
                        </span>
                        <c:if test="${unreadCount > 0}">
                            <form action="${pageContext.request.contextPath}/admin/notifications" method="POST" class="d-inline m-0">
                                <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                <input type="hidden" name="action" value="read-all" />
                                <button type="submit" class="btn btn-sm btn-success rounded-pill px-3 fw-bold">
                                    <i class="bi bi-check2-all me-1"></i>Đánh dấu tất cả đã đọc
                                </button>
                            </form>
                        </c:if>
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

            <div class="row g-4">
                <!-- Cột trái: Danh sách thông báo thật từ SQL THONG_BAO -->
                <div class="col-lg-8">
                    <div class="card border-0 shadow-sm rounded-4 overflow-hidden ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                        <div class="p-3 border-bottom d-flex justify-content-between align-items-center ${isV2Theme ? 'border-secondary border-opacity-25' : ''}">
                            <h6 class="fw-bold mb-0"><i class="bi bi-bell-fill text-warning me-2"></i>Danh Sách Thông Báo Thật Trong Database</h6>
                            <small class="${isV2Theme ? 'text-white-50' : 'text-muted'}">Đồng bộ trực tiếp bảng <code>THONG_BAO</code></small>
                        </div>

                        <c:choose>
                            <c:when test="${empty notifications}">
                                <div class="text-center py-5">
                                    <i class="bi bi-inbox fs-1 opacity-25 d-block mb-2"></i>
                                    <h6 class="fw-bold mb-1">Hộp thư trống!</h6>
                                    <p class="small ${isV2Theme ? 'text-white-50' : 'text-muted'} mb-0">Hiện chưa có thông báo nào trong bảng THONG_BAO cho tài khoản quản trị này.</p>
                                </div>
                            </c:when>
                            <c:otherwise>
                                <div class="list-group list-group-flush">
                                    <c:forEach var="tb" items="${notifications}">
                                        <div class="list-group-item p-3 ${isV2Theme ? 'bg-transparent text-white border-secondary border-opacity-25' : ''} ${!tb.daDoc ? (isV2Theme ? 'border-start border-4 border-info' : 'bg-success-subtle bg-opacity-25 border-start border-4 border-success') : ''}">
                                            <div class="d-flex flex-wrap justify-content-between align-items-start gap-2 mb-1">
                                                <div class="d-flex align-items-center gap-2">
                                                    <span class="badge rounded-pill ${tb.loaiThongBao == 'PAYMENT' ? 'bg-warning text-dark' : (tb.loaiThongBao == 'ORDER' ? 'bg-success' : (tb.loaiThongBao == 'CONTACT' ? 'bg-primary' : (tb.loaiThongBao == 'WARRANTY' || tb.loaiThongBao == 'ADMIN_ALERT' ? 'bg-danger' : 'bg-info text-dark')))}">
                                                        <c:choose>
                                                            <c:when test="${tb.loaiThongBao == 'INVOICE'}">Hóa đơn</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'PAYMENT'}">Thanh toán</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'CONTACT'}">Liên hệ</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'STRINGING' || tb.loaiThongBao == 'STRINGING_NEW' || tb.loaiThongBao == 'STRINGING_PAID'}">Đan vợt</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'WARRANTY' || tb.loaiThongBao == 'ADMIN_ALERT'}">Cảnh báo / Bảo hành</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'PROMOTION'}">Ưu đãi</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'SECURITY'}">Bảo mật</c:when>
                                                            <c:when test="${tb.loaiThongBao == 'SYSTEM'}">Hệ thống</c:when>
                                                            <c:otherwise>Đơn hàng</c:otherwise>
                                                        </c:choose>
                                                    </span>
                                                    <span class="fw-bold ${!tb.daDoc ? '' : 'opacity-75'}">${fn:escapeXml(tb.tieuDe)}</span>
                                                    <c:if test="${!tb.daDoc}">
                                                        <span class="badge bg-danger rounded-pill" style="font-size: 0.65rem;">Mới</span>
                                                    </c:if>
                                                </div>
                                                <small class="font-mono ${isV2Theme ? 'text-white-50' : 'text-muted'}">
                                                    <fmt:formatDate value="${tb.ngayTao}" pattern="dd/MM/yyyy HH:mm" timeZone="Asia/Ho_Chi_Minh" />
                                                </small>
                                            </div>
                                            <p class="small mb-2 ${isV2Theme ? 'text-white-50' : 'text-muted'}">${fn:escapeXml(tb.noiDung)}</p>
                                            <div class="d-flex flex-wrap gap-2">
                                                <c:if test="${not empty tb.lienKet}">
                                                    <c:set var="resolvedAdminLink"
                                                        value="${fn:startsWith(tb.lienKet, '/') and not fn:startsWith(tb.lienKet, pageContext.request.contextPath) ? pageContext.request.contextPath.concat(tb.lienKet) : tb.lienKet}" />
                                                    <a href="${fn:escapeXml(resolvedAdminLink)}" class="btn btn-sm btn-outline-info rounded-pill px-3">
                                                        <i class="bi bi-box-arrow-up-right me-1"></i>Mở liên kết
                                                    </a>
                                                </c:if>
                                                <c:if test="${!tb.daDoc}">
                                                    <form action="${pageContext.request.contextPath}/admin/notifications" method="POST" class="d-inline m-0">
                                                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                                        <input type="hidden" name="action" value="read" />
                                                        <input type="hidden" name="id" value="${tb.maThongBao}" />
                                                        <button type="submit" class="btn btn-sm btn-outline-success rounded-pill px-3">
                                                            <i class="bi bi-check2 me-1"></i>Đánh dấu đã đọc
                                                        </button>
                                                    </form>
                                                </c:if>
                                                <form action="${pageContext.request.contextPath}/admin/notifications" method="POST" class="d-inline m-0" onsubmit="return confirm('Xóa thông báo này khỏi CSDL?');">
                                                    <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                                                    <input type="hidden" name="action" value="delete" />
                                                    <input type="hidden" name="id" value="${tb.maThongBao}" />
                                                    <button type="submit" class="btn btn-sm btn-outline-danger rounded-pill px-3">
                                                        <i class="bi bi-trash me-1"></i>Xóa
                                                    </button>
                                                </form>
                                            </div>
                                        </div>
                                    </c:forEach>
                                </div>
                            </c:otherwise>
                        </c:choose>
                    </div>
                </div>

                <!-- Cột phải: Gửi thông báo thật vào SQL THONG_BAO -->
                <div class="col-lg-4">
                    <div class="card border-0 shadow-sm rounded-4 p-4 ${isV2Theme ? 'cyber-card text-white' : 'bg-white'}">
                        <h6 class="fw-bold mb-3"><i class="bi bi-send-fill text-primary me-2"></i>Gửi Thông Báo Hệ Thống</h6>
                        <form action="${pageContext.request.contextPath}/admin/notifications" method="POST" class="d-flex flex-column gap-3">
                            <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                            <input type="hidden" name="action" value="send" />

                            <div>
                                <label class="form-label small fw-semibold">Đối tượng nhận</label>
                                <select name="targetMode" id="notifTargetMode" class="form-select form-select-sm" onchange="document.getElementById('singleUserWrap').style.display = this.value === 'SINGLE_USER' ? 'block' : 'none';">
                                    <option value="SINGLE_USER">Tài khoản cụ thể</option>
                                    <option value="ALL_CUSTOMERS">Tất cả Khách hàng Active</option>
                                    <option value="ALL_ADMINS">Toàn bộ Quản trị viên</option>
                                </select>
                            </div>

                            <div id="singleUserWrap">
                                <label class="form-label small fw-semibold">Chọn người nhận</label>
                                <select name="targetUserId" class="form-select form-select-sm">
                                    <c:forEach var="u" items="${usersList}">
                                        <option value="${u.maNguoiDung}">#${u.maNguoiDung} — ${fn:escapeXml(u.hoTen)} (${fn:escapeXml(u.vaiTro)})</option>
                                    </c:forEach>
                                </select>
                            </div>

                            <div>
                                <label class="form-label small fw-semibold">Loại thông báo</label>
                                <select name="loaiThongBao" class="form-select form-select-sm">
                                    <option value="SYSTEM">Hệ thống (SYSTEM)</option>
                                    <option value="PROMOTION">Ưu đãi (PROMOTION)</option>
                                    <option value="ORDER">Đơn hàng (ORDER)</option>
                                    <option value="PAYMENT">Thanh toán (PAYMENT)</option>
                                    <option value="ADMIN_ALERT">Cảnh báo Admin (ADMIN_ALERT)</option>
                                </select>
                            </div>

                            <div>
                                <label class="form-label small fw-semibold">Tiêu đề</label>
                                <input type="text" name="tieuDe" required maxlength="200" class="form-control form-control-sm" placeholder="Nhập tiêu đề thông báo..." />
                            </div>

                            <div>
                                <label class="form-label small fw-semibold">Nội dung</label>
                                <textarea name="noiDung" required rows="3" maxlength="1000" class="form-control form-control-sm" placeholder="Nhập nội dung chi tiết..."></textarea>
                            </div>

                            <div>
                                <label class="form-label small fw-semibold">Liên kết điều hướng (tùy chọn)</label>
                                <input type="text" name="lienKet" class="form-control form-control-sm" placeholder="/order-history hoặc /admin/orders" />
                            </div>

                            <button type="submit" class="btn btn-primary rounded-pill fw-bold">
                                <i class="bi bi-send me-1"></i>Gửi &amp; Lưu Vào CSDL
                            </button>
                        </form>
                    </div>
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
