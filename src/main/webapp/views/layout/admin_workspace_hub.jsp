<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<%@ taglib prefix="fmt" uri="jakarta.tags.fmt" %>
<%@ taglib prefix="fn" uri="jakarta.tags.functions" %>

<c:set var="isV2Theme" value="${param.themeVariant eq 'v2'}" />
<c:set var="cardCls" value="${isV2Theme ? 'cyber-card border border-secondary border-opacity-25 text-white' : 'card border-0 shadow-sm rounded-4 bg-white'}" />
<c:set var="subBoxCls" value="${isV2Theme ? 'bg-dark bg-opacity-50 border-secondary border-opacity-25 text-white' : 'bg-light border text-dark'}" />
<c:set var="mutedCls" value="${isV2Theme ? 'text-white-50' : 'text-muted'}" />

<div id="adminWorkspaceHub" class="mt-4"
     data-context-path="${pageContext.request.contextPath}"
     data-csrf="${fn:escapeXml(sessionScope.csrfToken)}">
    <div class="${cardCls} p-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
            <div>
                <h5 class="fw-bold mb-1 ${isV2Theme ? 'text-white' : 'text-dark'}">
                    <i class="bi bi-sliders2-vertical text-success me-2"></i>Không Gian Làm Việc Admin &amp; Nhật Ký Hệ Thống
                    <span id="workspaceStatusMsg" class="small fw-semibold ms-2"></span>
                </h5>
                <p class="small mb-0 ${mutedCls}">
                    Đồng bộ 5 bảng CSDL: Tùy chọn cá nhân, Lối tắt nhanh, Widget, Nhật ký Audit &amp; Tin nhắn Admin.
                </p>
            </div>
            <div class="d-flex flex-wrap gap-2">
                <a href="${pageContext.request.contextPath}/admin/suppliers" class="btn btn-sm btn-outline-primary rounded-pill px-3 fw-semibold">
                    <i class="bi bi-truck me-1"></i>Nhà Cung Cấp
                </a>
                <a href="${pageContext.request.contextPath}/admin/shifts" class="btn btn-sm btn-outline-warning rounded-pill px-3 fw-semibold">
                    <i class="bi bi-clock-history me-1"></i>Ca Làm Việc POS
                </a>
                <a href="${pageContext.request.contextPath}/admin/system-config" class="btn btn-sm btn-outline-info rounded-pill px-3 fw-semibold">
                    <i class="bi bi-sliders2 me-1"></i>Cấu Hình Hệ Thống
                </a>
                <a href="${pageContext.request.contextPath}/admin/contacts" class="btn btn-sm btn-outline-success rounded-pill px-3 fw-semibold">
                    <i class="bi bi-chat-dots me-1"></i>Mở Hộp Thư Liên Hệ
                </a>
            </div>
        </div>

        <div class="row g-3">
            <div class="col-lg-6">
                <div class="p-3 rounded-3 border ${subBoxCls} h-100">
                    <h6 class="fw-bold mb-2"><i class="bi bi-lightning-charge-fill text-warning me-1"></i>Lối Tắt Nhanh (Quick Actions)</h6>
                    <div class="d-flex flex-wrap gap-2 mb-3">
                        <c:forEach var="qa" items="${quickActions}">
                            <div class="d-inline-flex align-items-center gap-1 px-2.5 py-1.5 rounded-pill border ${isV2Theme ? 'border-secondary bg-dark text-white' : 'bg-white text-dark'}">
                                <input type="checkbox" class="form-check-input ws-qa-toggle m-0" data-id="${qa.maAction}" ${qa.kichHoat ? 'checked' : ''} title="Bật/Tắt lối tắt" />
                                <a href="${pageContext.request.contextPath}${fn:escapeXml(qa.duongDan)}" class="text-decoration-none small fw-semibold ${isV2Theme ? 'text-info' : 'text-success'} ${qa.kichHoat ? '' : 'opacity-50 text-decoration-line-through'}">
                                    <i class="bi ${fn:escapeXml(qa.iconClass)} me-1"></i>${fn:escapeXml(qa.tieuDeAction)}
                                </a>
                                <button type="button" class="btn btn-link btn-sm p-0 text-danger ws-qa-delete" data-id="${qa.maAction}" title="Xóa">
                                    <i class="bi bi-x"></i>
                                </button>
                            </div>
                        </c:forEach>
                    </div>
                    <form id="workspaceAddQuickActionForm" class="row g-2 align-items-center">
                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                        <div class="col-5">
                            <input type="text" name="tieuDeAction" class="form-control form-control-sm" placeholder="Tên lối tắt..." required />
                        </div>
                        <div class="col-5">
                            <input type="text" name="duongDan" class="form-control form-control-sm" placeholder="/admin/..." required />
                        </div>
                        <div class="col-2 d-grid">
                            <button type="submit" class="btn btn-success btn-sm"><i class="bi bi-plus-lg"></i></button>
                        </div>
                    </form>
                </div>
            </div>

            <div class="col-lg-6">
                <div class="p-3 rounded-3 border ${subBoxCls} h-100">
                    <h6 class="fw-bold mb-2"><i class="bi bi-layout-wtf text-primary me-1"></i>Tùy Chọn Workspace &amp; Widget</h6>
                    <form id="workspacePrefForm" class="row g-2 align-items-center mb-3">
                        <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
                        <div class="col-4">
                            <select name="themeMode" class="form-select form-select-sm" title="Chế độ giao diện">
                                <option value="light" ${workspacePrefs.themeMode eq 'light' ? 'selected' : ''}>V1 Emerald Light</option>
                                <option value="dark" ${workspacePrefs.themeMode eq 'dark' ? 'selected' : ''}>V2 Cyber Dark</option>
                            </select>
                        </div>
                        <div class="col-4">
                            <select name="chartTimeRange" class="form-select form-select-sm" title="Kỳ biểu đồ mặc định">
                                <option value="7days" ${workspacePrefs.chartTimeRange eq '7days' ? 'selected' : ''}>7 ngày</option>
                                <option value="30days" ${workspacePrefs.chartTimeRange eq '30days' ? 'selected' : ''}>30 ngày</option>
                                <option value="all" ${workspacePrefs.chartTimeRange eq 'all' ? 'selected' : ''}>Tất cả</option>
                            </select>
                        </div>
                        <div class="col-4 d-flex align-items-center justify-content-between gap-2">
                            <div class="form-check form-switch m-0">
                                <input class="form-check-input" type="checkbox" name="compactMode" id="wsCompactSwitch" ${workspacePrefs.compactMode ? 'checked' : ''} />
                                <label class="form-check-label small" for="wsCompactSwitch">Gọn</label>
                            </div>
                            <button type="submit" class="btn btn-primary btn-sm px-3">Lưu</button>
                        </div>
                    </form>
                    <div class="d-flex flex-wrap gap-2">
                        <c:forEach var="wd" items="${dashboardWidgets}">
                            <label class="form-check form-check-inline px-2.5 py-1 rounded-3 border m-0 small ${isV2Theme ? 'border-secondary bg-dark' : 'bg-white'}">
                                <input class="form-check-input ws-widget-toggle me-1" type="checkbox" data-code="${fn:escapeXml(wd.maWidgetCode)}" ${wd.trangThaiHienThi ? 'checked' : ''} />
                                <span>${fn:escapeXml(wd.tenWidget)}</span>
                            </label>
                        </c:forEach>
                    </div>
                </div>
            </div>

            <div class="col-lg-6">
                <div class="p-3 rounded-3 border ${subBoxCls} h-100">
                    <h6 class="fw-bold mb-2"><i class="bi bi-journal-check text-info me-1"></i>Nhật Ký Thao Tác (Audit Log)</h6>
                    <div class="small" style="max-height: 150px; overflow-y: auto;">
                        <c:if test="${empty auditLogs}"><div class="${mutedCls} fst-italic">Chưa có bản ghi thao tác nào.</div></c:if>
                        <c:forEach var="al" items="${auditLogs}">
                            <div class="py-1 border-bottom border-secondary border-opacity-10 d-flex justify-content-between gap-2">
                                <span><strong>[${fn:escapeXml(al.module)}]</strong> ${fn:escapeXml(al.hanhDong)}: ${fn:escapeXml(al.chiTiet)}</span>
                                <span class="font-mono ${mutedCls} text-nowrap"><fmt:formatDate value="${al.thoiGian}" pattern="dd/MM HH:mm"/></span>
                            </div>
                        </c:forEach>
                    </div>
                </div>
            </div>

            <div class="col-lg-6">
                <div class="p-3 rounded-3 border ${subBoxCls} h-100">
                    <h6 class="fw-bold mb-2"><i class="bi bi-envelope-paper text-success me-1"></i>Tin Nhắn Admin Gần Đây</h6>
                    <div class="small" style="max-height: 150px; overflow-y: auto;">
                        <c:if test="${empty recentAdminMessages}"><div class="${mutedCls} fst-italic">Chưa có tin nhắn nào trong TIN_NHAN_ADMIN.</div></c:if>
                        <c:forEach var="tm" items="${recentAdminMessages}">
                            <div class="py-1 border-bottom border-secondary border-opacity-10 d-flex justify-content-between gap-2">
                                <span class="text-truncate">
                                    <span class="badge ${tm.tuAdmin ? 'bg-success' : 'bg-info text-dark'} me-1">${tm.tuAdmin ? 'Admin' : 'Khách'}</span>
                                    <strong>${fn:escapeXml(tm.guiTu)}:</strong> ${fn:escapeXml(tm.noiDung)}
                                </span>
                                <span class="font-mono ${mutedCls} text-nowrap"><fmt:formatDate value="${tm.ngayGui}" pattern="dd/MM HH:mm"/></span>
                            </div>
                        </c:forEach>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
