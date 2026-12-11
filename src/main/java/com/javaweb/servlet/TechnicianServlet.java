package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.BaoHanhSanPhamDAO;
import com.javaweb.dao.DichVuDanCuocDAO;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.model.BaoHanhSanPham;
import com.javaweb.model.DichVuDanCuoc;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.math.BigDecimal;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 * Phân hệ Bàn Làm Việc Kỹ Thuật Viên (Technician Workbench & Command Center)
 * Hỗ trợ kỹ thuật viên chuyên trách:
 * - Tiếp nhận, lên máy đan cước vợt điện tử (Victor C-7032 Pro), ghi nhận số kg thực tế, kiểu 2/4 nút/Haribito.
 * - Thẩm định bảo hành khung vợt (nứt, gãy, sụp gen, va chạm cạch vợt).
 * - Tự động phát hành thông báo (THONG_BAO) đồng bộ về Quản trị viên (Admin) và Khách hàng (Customer).
 */
@WebServlet(name = "TechnicianServlet", urlPatterns = {"/technician", "/technician/", "/technician/workbench", "/technician/tasks"})
public class TechnicianServlet extends HttpServlet {
    private static final Logger LOGGER = Logger.getLogger(TechnicianServlet.class.getName());

    private final DichVuDanCuocDAO stringingDAO = new DichVuDanCuocDAO();
    private final BaoHanhSanPhamDAO warrantyDAO = new BaoHanhSanPhamDAO();
    private final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private final LogHeThongDAO logDAO = new LogHeThongDAO();
    private final com.javaweb.dao.UserDAO userDAO = new com.javaweb.dao.UserDAO();

    private static final java.util.Set<String> ALLOWED_STRINGING_STATUSES = java.util.Set.of(
            DichVuDanCuoc.STATUS_AWAITING_QUOTE,
            DichVuDanCuoc.STATUS_AWAITING_PAYMENT,
            DichVuDanCuoc.STATUS_PAID,
            DichVuDanCuoc.STATUS_RECEIVED,
            DichVuDanCuoc.STATUS_STRINGING,
            DichVuDanCuoc.STATUS_COMPLETED,
            DichVuDanCuoc.STATUS_DELIVERED
    );

    private static final java.util.Set<String> ALLOWED_WARRANTY_STATUSES = java.util.Set.of(
            BaoHanhSanPham.STATUS_ACTIVE,
            BaoHanhSanPham.STATUS_EXPIRED,
            BaoHanhSanPham.STATUS_REJECTED,
            BaoHanhSanPham.STATUS_PROCESSING,
            "DUOC_BAO_HANH",
            "TU_CHOI_BAO_HANH",
            "DA_THAY_MOI"
    );

    private void notifyAdmins(String title, String content, String link) {
        List<NguoiDung> admins = userDAO.getAdminUsers();
        if (admins != null && !admins.isEmpty()) {
            for (NguoiDung admin : admins) {
                ThongBao tb = new ThongBao();
                tb.setMaNguoiDung(admin.getMaNguoiDung());
                tb.setTieuDe(title);
                tb.setNoiDung(content);
                tb.setLoaiThongBao("ADMIN_ALERT");
                tb.setLienKet(link);
                thongBaoDAO.insertNotification(tb);
            }
        }
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;

        // Kiểm tra quyền hạn Kỹ Thuật Viên hoặc Admin
        if (currentUser == null) {
            response.sendRedirect(request.getContextPath() + "/login?returnUrl=" + request.getContextPath() + "/technician");
            return;
        }

        if (!currentUser.isTechnicianOrAdmin()) {
            request.setAttribute("deniedPath", request.getRequestURI());
            request.setAttribute("userRole", currentUser.getVaiTro());
            request.setAttribute("userName", currentUser.getHoTen());
            response.setStatus(HttpServletResponse.SC_FORBIDDEN);
            request.getRequestDispatcher(ViewResolver.resolve(request, "error", "403")).forward(request, response);
            return;
        }

        // Lấy danh sách phiếu đan vợt
        List<DichVuDanCuoc> tickets = stringingDAO.getAllTickets();
        // Lấy danh sách hồ sơ bảo hành
        List<BaoHanhSanPham> warranties = warrantyDAO.getAllWarranties();

        // Thống kê KPI
        int countWaiting = stringingDAO.countTicketsByStatus(DichVuDanCuoc.STATUS_RECEIVED);
        int countStringing = stringingDAO.countTicketsByStatus(DichVuDanCuoc.STATUS_STRINGING);
        int countCompleted = stringingDAO.countTicketsByStatus(DichVuDanCuoc.STATUS_COMPLETED);
        int countDelivered = stringingDAO.countTicketsByStatus(DichVuDanCuoc.STATUS_DELIVERED);

        int countWarrantyActive = warrantyDAO.countWarrantiesByStatus(BaoHanhSanPham.STATUS_ACTIVE);
        int countWarrantyProcessing = warrantyDAO.countWarrantiesByStatus(BaoHanhSanPham.STATUS_PROCESSING);

        request.setAttribute("tickets", tickets);
        request.setAttribute("warranties", warranties);
        request.setAttribute("countWaiting", countWaiting);
        request.setAttribute("countStringing", countStringing);
        request.setAttribute("countCompleted", countCompleted);
        request.setAttribute("countDelivered", countDelivered);
        request.setAttribute("countWarrantyActive", countWarrantyActive);
        request.setAttribute("countWarrantyProcessing", countWarrantyProcessing);
        request.setAttribute("currentTech", currentUser);
        request.setAttribute("csrfToken", com.javaweb.utils.CSRFUtils.getToken(session));

        request.getRequestDispatcher(ViewResolver.resolve(request, "technician", "workbench")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;

        if (currentUser == null) {
            response.sendRedirect(request.getContextPath() + "/login?returnUrl=" + request.getContextPath() + "/technician");
            return;
        }

        if (!currentUser.isTechnicianOrAdmin()) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Bạn không có quyền kỹ thuật viên để thực hiện thao tác này.");
            return;
        }

        if (!com.javaweb.utils.CSRFUtils.validateToken(request)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String action = request.getParameter("action");
        String techName = (currentUser.getHoTen() != null && !currentUser.getHoTen().trim().isEmpty())
                ? currentUser.getHoTen()
                : "Kỹ Thuật Viên Cầu Lông";

        if ("assignSelf".equalsIgnoreCase(action)) {
            try {
                int ticketId = Integer.parseInt(request.getParameter("id"));
                stringingDAO.assignTechnician(ticketId, techName);
                stringingDAO.updateStatus(ticketId, DichVuDanCuoc.STATUS_STRINGING);
                DichVuDanCuoc ticket = stringingDAO.getTicketById(ticketId);

                if (ticket != null) {
                    if (ticket.getMaKhachHang() > 0) {
                        ThongBao tbCustomer = new ThongBao();
                        tbCustomer.setMaNguoiDung(ticket.getMaKhachHang());
                        tbCustomer.setTieuDe("⚡ KTV " + techName + " đã tiếp nhận căng cước vợt #" + ticketId);
                        tbCustomer.setNoiDung("Kỹ thuật viên " + techName + " đã tiếp nhận phiếu đan và chuẩn bị đưa cây vợt " +
                                ticket.getTenVot() + " lên máy căng điện tử.");
                        tbCustomer.setLoaiThongBao("STRINGING");
                        tbCustomer.setLienKet(request.getContextPath() + "/customer/command-center");
                        thongBaoDAO.insertNotification(tbCustomer);
                    }
                    notifyAdmins(
                            "⚡ KTV " + techName + " nhận đan phiếu #" + ticketId,
                            "Kỹ thuật viên " + techName + " đã tiếp nhận đan phiếu #" + ticketId + " (Vợt: " + ticket.getTenVot() + ").",
                            request.getContextPath() + "/admin/stringing"
                    );
                }

                logDAO.insertLog(currentUser.getMaNguoiDung(), "KTV " + techName + " nhận đan phiếu #" + ticketId, "DICH_VU_DAN_CUOC");
                session.setAttribute("successMessage", "KTV " + techName + " đã tiếp nhận phiếu đan #" + ticketId + " thành công!");
            } catch (Exception e) {
                LOGGER.log(Level.SEVERE, "Lỗi tiếp nhận phiếu đan: " + e.getMessage(), e);
                session.setAttribute("errorMessage", "Lỗi tiếp nhận: Dữ liệu yêu cầu không hợp lệ.");
            }
        } else if ("updateStringing".equalsIgnoreCase(action)) {
            try {
                int ticketId = Integer.parseInt(request.getParameter("id"));
                String newStatus = request.getParameter("trangThai");
                if (newStatus == null || !ALLOWED_STRINGING_STATUSES.contains(newStatus.trim().toUpperCase())) {
                    session.setAttribute("errorMessage", "Trạng thái đan vợt không hợp lệ.");
                    response.sendRedirect(request.getContextPath() + "/technician");
                    return;
                }
                newStatus = newStatus.trim().toUpperCase();
                String notes = request.getParameter("ghiChu");
                String knotStyle = request.getParameter("kieuDan");
                String tensionStr = request.getParameter("soKyCangKg");
                String customTech = request.getParameter("kyThuatVien");
                String executor = (customTech != null && !customTech.trim().isEmpty()) ? customTech.trim() : techName;
                BigDecimal tensionKg = null;
                if (tensionStr != null && !tensionStr.trim().isEmpty()) {
                    tensionKg = new BigDecimal(tensionStr.trim());
                }

                stringingDAO.updateByTechnician(ticketId, newStatus, executor, notes, tensionKg, knotStyle);
                DichVuDanCuoc ticket = stringingDAO.getTicketById(ticketId);

                if (ticket != null) {
                    if (ticket.getMaKhachHang() > 0) {
                        ThongBao tbCustomer = new ThongBao();
                        tbCustomer.setMaNguoiDung(ticket.getMaKhachHang());

                        if (DichVuDanCuoc.STATUS_STRINGING.equalsIgnoreCase(newStatus)) {
                            tbCustomer.setTieuDe("⚡ Vợt #" + ticketId + " đã được KTV tiếp nhận lên máy đan");
                            tbCustomer.setNoiDung("Kỹ thuật viên " + techName + " đang tiến hành căng cước cây vợt " + ticket.getTenVot() +
                                    " trên máy điện tử theo đúng thông số yêu cầu (" + ticket.getSoKyCangKg() + " kg - " + ticket.getKieuDan() + ").");
                        } else if (DichVuDanCuoc.STATUS_COMPLETED.equalsIgnoreCase(newStatus)) {
                            tbCustomer.setTieuDe("🏸 Vợt #" + ticketId + " đã đan xong hoàn tất!");
                            tbCustomer.setNoiDung("Kỹ thuật viên " + techName + " đã hoàn thành đan cước cây vợt " + ticket.getTenVot() +
                                    " (" + ticket.getSoKyCangKg() + " kg, dây " + ticket.getLoaiCuoc() + "). Ghi chú KTV: " +
                                    (notes != null && !notes.trim().isEmpty() ? notes : "Mặt cước đanh nổ, gen bảo vệ chuẩn hãng") +
                                    ". Kính mời bạn ghé shop kiểm tra và nhận vợt!");
                        } else if (DichVuDanCuoc.STATUS_DELIVERED.equalsIgnoreCase(newStatus)) {
                            tbCustomer.setTieuDe("✅ Vợt #" + ticketId + " đã bàn giao thành công");
                            tbCustomer.setNoiDung("Cảm ơn bạn đã tin tưởng dịch vụ căng cước tại shop. Chúc bạn có những trận cầu thăng hoa cùng cây vợt " + ticket.getTenVot() + "!");
                        } else {
                            tbCustomer.setTieuDe("ℹ️ Cập nhật tiến độ đan vợt #" + ticketId);
                            tbCustomer.setNoiDung("Trạng thái mới: " + newStatus + ". Người thực hiện: KTV " + techName);
                        }
                        tbCustomer.setLoaiThongBao("STRINGING");
                        tbCustomer.setLienKet(request.getContextPath() + "/customer/command-center");
                        thongBaoDAO.insertNotification(tbCustomer);
                    }

                    notifyAdmins(
                            "⚙️ KTV " + techName + " cập nhật vé đan #" + ticketId + " ➔ " + newStatus,
                            "Kỹ thuật viên " + techName + " đã cập nhật phiếu đan #" + ticketId + " của khách " +
                                    ticket.getTenKhachHang() + " (" + ticket.getSoDienThoai() + ") - Vợt: " + ticket.getTenVot() +
                                    ". Ghi chú: " + (notes != null ? notes : "Bình thường"),
                            request.getContextPath() + "/admin/stringing"
                    );
                }

                logDAO.insertLog(currentUser.getMaNguoiDung(), "KTV " + techName + " cập nhật phiếu đan #" + ticketId + " (" + newStatus + ")", "DICH_VU_DAN_CUOC");
                session.setAttribute("successMessage", "Đã cập nhật phiếu đan #" + ticketId + " thành công và tự động đồng bộ gửi thông báo đến Khách hàng & Admin!");
            } catch (Exception e) {
                LOGGER.log(Level.SEVERE, "Lỗi cập nhật phiếu đan vợt bởi KTV: " + e.getMessage(), e);
                session.setAttribute("errorMessage", "Lỗi cập nhật phiếu đan: Dữ liệu yêu cầu không hợp lệ.");
            }
        } else if ("updateWarranty".equalsIgnoreCase(action)) {
            try {
                int warrantyId = Integer.parseInt(request.getParameter("id"));
                String newStatus = request.getParameter("trangThai");
                if (newStatus == null || !ALLOWED_WARRANTY_STATUSES.contains(newStatus.trim().toUpperCase())) {
                    session.setAttribute("errorMessage", "Trạng thái bảo hành không hợp lệ.");
                    response.sendRedirect(request.getContextPath() + "/technician");
                    return;
                }
                newStatus = newStatus.trim().toUpperCase();
                String rawAssessment = request.getParameter("ketQuaThamDinh");
                String assessment = (rawAssessment != null && !rawAssessment.trim().isEmpty())
                        ? rawAssessment.trim()
                        : "Đã kiểm tra thẩm định kỹ thuật";
                String ngayHenTraStr = request.getParameter("ngayHenTra");

                java.sql.Timestamp ngayHenTraTs = null;
                if (ngayHenTraStr != null && !ngayHenTraStr.trim().isEmpty()) {
                    try {
                        String cleanDate = ngayHenTraStr.trim();
                        if (cleanDate.length() == 10) {
                            ngayHenTraTs = java.sql.Timestamp.valueOf(cleanDate + " 17:00:00");
                        } else if (cleanDate.contains("T")) {
                            ngayHenTraTs = java.sql.Timestamp.valueOf(cleanDate.replace("T", " ") + (cleanDate.length() == 16 ? ":00" : ""));
                        } else {
                            ngayHenTraTs = java.sql.Timestamp.valueOf(cleanDate);
                        }
                    } catch (Exception ignored) {
                    }
                }

                warrantyDAO.updateWarrantyStatus(warrantyId, newStatus, "KTV " + techName + " giám định: " + assessment, ngayHenTraTs);
                BaoHanhSanPham w = warrantyDAO.getWarrantyById(warrantyId);

                if (w != null) {
                    String henTraText = (w.getNgayHenTra() != null)
                            ? " | Ngày hẹn trả vợt: " + w.getNgayHenTraFormatted()
                            : "";

                    if (w.getMaKhachHang() > 0) {
                        ThongBao tbCustomer = new ThongBao();
                        tbCustomer.setMaNguoiDung(w.getMaKhachHang());
                        tbCustomer.setTieuDe("🛡️ Kết quả thẩm định bảo hành vợt " + w.getTenSanPham() + " [" + w.getMaPhieuBaoHanh() + "]");
                        tbCustomer.setNoiDung("Kỹ thuật viên " + techName + " đã hoàn tất thẩm định hồ sơ bảo hành (Serial: " + w.getSerialVot() + "). " +
                                "Kết luận: " + assessment + henTraText + " ➔ Trạng thái: " + w.getTrangThaiDienGiai());
                        tbCustomer.setLoaiThongBao("WARRANTY");
                        tbCustomer.setLienKet(request.getContextPath() + "/order-history");
                        thongBaoDAO.insertNotification(tbCustomer);
                    }

                    notifyAdmins(
                            "🛡️ KTV " + techName + " báo cáo kết quả thẩm định bảo hành [" + w.getMaPhieuBaoHanh() + "]",
                            "Hồ sơ bảo hành #" + w.getMaPhieuBaoHanh() + " (Serial: " + w.getSerialVot() + " - " + w.getTenSanPham() + ") " +
                                    "đã được KTV thẩm định: " + assessment + henTraText + " ➔ Trạng thái: " + newStatus,
                            request.getContextPath() + "/admin/warranty?serial=" + w.getSerialVot()
                    );
                }

                logDAO.insertLog(currentUser.getMaNguoiDung(), "KTV " + techName + " thẩm định bảo hành #" + warrantyId + " (" + newStatus + ")", "BAO_HANH_SAN_PHAM");
                session.setAttribute("successMessage", "Đã lưu kết quả thẩm định bảo hành #" + warrantyId + ", hẹn ngày trả và gửi thông báo đến Khách hàng & Admin!");
            } catch (Exception e) {
                LOGGER.log(Level.SEVERE, "Lỗi thẩm định bảo hành bởi KTV: " + e.getMessage(), e);
                session.setAttribute("errorMessage", "Lỗi thẩm định bảo hành: Dữ liệu yêu cầu không hợp lệ.");
            }
        }

        response.sendRedirect(request.getContextPath() + "/technician");
    }
}
