package com.javaweb.servlet;

import com.javaweb.dao.CaLamViecDAO;
import com.javaweb.model.CaLamViec;
import com.javaweb.model.NguoiDung;
import com.javaweb.utils.AdminServletHelper;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.ValidationUtils;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.math.BigDecimal;
import java.util.List;

/**
 * AdminShiftServlet - Quản lý Ca làm việc & Chốt sổ két tiền POS (CA_LAM_VIEC).
 */
@WebServlet(name = "AdminShiftServlet", urlPatterns = {"/admin/shifts", "/admin/shifts/", "/admin/shift", "/admin/pos"})
public class AdminShiftServlet extends HttpServlet {
    private final CaLamViecDAO shiftDAO = new CaLamViecDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null) {
            return;
        }
        AdminServletHelper.applyThemeFlag(request);
        List<CaLamViec> shifts = shiftDAO.getAllShifts();
        CaLamViec openShift = shiftDAO.getCurrentOpenShift(admin.getMaNguoiDung());
        if (openShift == null) {
            openShift = shiftDAO.getCurrentOpenShift(0);
        }

        long openCount = shifts.stream().filter(s -> CaLamViec.STATUS_OPEN.equals(s.getTrangThai())).count();
        request.setAttribute("shifts", shifts);
        request.setAttribute("openShift", openShift);
        request.setAttribute("openCount", openCount);
        request.setAttribute("closedCount", shifts.size() - openCount);
        request.getRequestDispatcher("/views/admin/shifts.jsp").forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null || !AdminServletHelper.verifyCsrf(request, response)) {
            return;
        }

        String action = request.getParameter("action");
        try {
            if ("openShift".equals(action)) {
                handleOpenShift(request, admin);
            } else if ("addRevenue".equals(action)) {
                handleAddRevenue(request, admin);
            } else if ("closeShift".equals(action)) {
                handleCloseShift(request, admin);
            } else {
                request.getSession().setAttribute("errorMessage", "Thao tác ca làm việc không hợp lệ.");
            }
        } catch (NumberFormatException e) {
            request.getSession().setAttribute("errorMessage", "Giá trị số tiền hoặc mã ca không hợp lệ!");
        }
        response.sendRedirect(request.getContextPath() + "/admin/shifts");
    }

    private void handleOpenShift(HttpServletRequest request, NguoiDung admin) {
        if (shiftDAO.getCurrentOpenShift(admin.getMaNguoiDung()) != null) {
            request.getSession().setAttribute("errorMessage", "Bạn đang có một ca làm việc chưa chốt. Hãy chốt ca hiện tại trước!");
            return;
        }
        BigDecimal openingCash = parseNonNegativeMoney(request.getParameter("tienMatDauCa"));
        if (openingCash == null) {
            request.getSession().setAttribute("errorMessage", "Tiền mặt đầu ca phải là số >= 0!");
            return;
        }
        String rawName = request.getParameter("tenNhanVien");
        String staffName = (rawName != null && !rawName.trim().isEmpty())
                ? ValidationUtils.escapeHtml(rawName.trim())
                : (admin.getHoTen() != null ? admin.getHoTen() : "Admin");

        CaLamViec shift = new CaLamViec(0, admin.getMaNguoiDung(), staffName, openingCash);
        if (shiftDAO.openShift(shift)) {
            AdminServletHelper.recordAudit(request, admin, "CA_LAM_VIEC", "OPEN_SHIFT",
                    "Mở ca #" + shift.getMaCa() + " (" + staffName + "), Đầu ca=" + openingCash);
            request.getSession().setAttribute("successMessage", "Đã mở ca làm việc #" + shift.getMaCa() + " thành công!");
        } else {
            request.getSession().setAttribute("errorMessage", "Không thể mở ca làm việc trong CSDL!");
        }
    }

    private void handleAddRevenue(HttpServletRequest request, NguoiDung admin) {
        int maCa = Integer.parseInt(request.getParameter("maCa"));
        CaLamViec shift = shiftDAO.getShiftById(maCa);
        if (shift == null || !CaLamViec.STATUS_OPEN.equals(shift.getTrangThai())) {
            request.getSession().setAttribute("errorMessage", "Ca làm việc không tồn tại hoặc đã chốt!");
            return;
        }
        BigDecimal cash = parseNonNegativeMoney(request.getParameter("cashAmount"));
        BigDecimal bank = parseNonNegativeMoney(request.getParameter("bankAmount"));
        if (cash == null || bank == null || (cash.compareTo(BigDecimal.ZERO) == 0 && bank.compareTo(BigDecimal.ZERO) == 0)) {
            request.getSession().setAttribute("errorMessage", "Vui lòng nhập doanh thu >= 0 hợp lệ!");
            return;
        }
        if (shiftDAO.updateShiftRevenue(maCa, cash, bank)) {
            AdminServletHelper.recordAudit(request, admin, "CA_LAM_VIEC", "ADD_REVENUE",
                    "Ca #" + maCa + " +TM:" + cash + ", +CK:" + bank);
            request.getSession().setAttribute("successMessage", "Đã ghi nhận doanh thu vào ca #" + maCa + "!");
        } else {
            request.getSession().setAttribute("errorMessage", "Cập nhật doanh thu thất bại!");
        }
    }

    private void handleCloseShift(HttpServletRequest request, NguoiDung admin) {
        int maCa = Integer.parseInt(request.getParameter("maCa"));
        CaLamViec shift = shiftDAO.getShiftById(maCa);
        if (shift == null || !CaLamViec.STATUS_OPEN.equals(shift.getTrangThai())) {
            request.getSession().setAttribute("errorMessage", "Ca làm việc không tồn tại hoặc đã được chốt trước đó!");
            return;
        }
        BigDecimal countedCash = parseNonNegativeMoney(request.getParameter("tienMatKiemKeCuoiCa"));
        if (countedCash == null) {
            request.getSession().setAttribute("errorMessage", "Tiền kiểm kê cuối ca phải là số >= 0!");
            return;
        }
        String noteRaw = request.getParameter("ghiChuGiaiTrinh");
        String note = noteRaw != null ? ValidationUtils.escapeHtml(noteRaw.trim()) : "";
        if (note.length() > 500) {
            note = note.substring(0, 500);
        }
        if (shiftDAO.closeShift(maCa, countedCash, note)) {
            AdminServletHelper.recordAudit(request, admin, "CA_LAM_VIEC", "CLOSE_SHIFT",
                    "Chốt ca #" + maCa + ", Kiểm kê=" + countedCash);
            request.getSession().setAttribute("successMessage", "Đã chốt sổ ca #" + maCa + " và tính chênh lệch két tiền!");
        } else {
            request.getSession().setAttribute("errorMessage", "Không thể chốt ca làm việc!");
        }
    }

    private BigDecimal parseNonNegativeMoney(String raw) {
        if (raw == null || raw.trim().isEmpty()) {
            return BigDecimal.ZERO;
        }
        BigDecimal val = new BigDecimal(raw.trim());
        return val.compareTo(BigDecimal.ZERO) < 0 ? null : val;
    }
}
