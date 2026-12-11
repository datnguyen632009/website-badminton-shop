package com.javaweb.servlet;

import com.javaweb.dao.NhaCungCapDAO;
import com.javaweb.model.NhaCungCap;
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
import java.util.List;

/**
 * AdminSupplierServlet - Quản lý Nhà cung cấp & Đại lý phân phối (NHA_CUNG_CAP).
 */
@WebServlet(name = "AdminSupplierServlet", urlPatterns = {"/admin/suppliers", "/admin/suppliers/", "/admin/supplier", "/admin/nhacungcap"})
public class AdminSupplierServlet extends HttpServlet {
    private final NhaCungCapDAO supplierDAO = new NhaCungCapDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null) {
            return;
        }
        AdminServletHelper.applyThemeFlag(request);
        String keyword = request.getParameter("q");
        List<NhaCungCap> suppliers = (keyword != null && !keyword.trim().isEmpty())
                ? supplierDAO.searchSuppliers(keyword.trim())
                : supplierDAO.getAllSuppliers();
        long activeCount = suppliers.stream().filter(s -> s.getTrangThai() == 1).count();

        request.setAttribute("suppliers", suppliers);
        request.setAttribute("searchQuery", keyword != null ? keyword.trim() : "");
        request.setAttribute("activeCount", activeCount);
        request.getRequestDispatcher("/views/admin/suppliers.jsp").forward(request, response);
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
            if ("create".equals(action) || "update".equals(action)) {
                handleSaveSupplier(request, admin, "update".equals(action));
            } else if ("toggleStatus".equals(action)) {
                int id = Integer.parseInt(request.getParameter("maNCC"));
                if (supplierDAO.toggleSupplierStatus(id)) {
                    AdminServletHelper.recordAudit(request, admin, "NHA_CUNG_CAP", "TOGGLE_SUPPLIER", "Đổi trạng thái NCC #" + id);
                    request.getSession().setAttribute("successMessage", "Đã đổi trạng thái nhà cung cấp #" + id + "!");
                } else {
                    request.getSession().setAttribute("errorMessage", "Không tìm thấy nhà cung cấp #" + id + "!");
                }
            } else if ("delete".equals(action)) {
                int id = Integer.parseInt(request.getParameter("maNCC"));
                if (supplierDAO.delete(id)) {
                    AdminServletHelper.recordAudit(request, admin, "NHA_CUNG_CAP", "DELETE_SUPPLIER", "Xóa NCC #" + id);
                    request.getSession().setAttribute("successMessage", "Đã xóa nhà cung cấp #" + id + "!");
                } else {
                    request.getSession().setAttribute("errorMessage", "Không thể xóa nhà cung cấp (có thể đang được phiếu nhập kho tham chiếu).");
                }
            } else {
                request.getSession().setAttribute("errorMessage", "Thao tác không hợp lệ.");
            }
        } catch (NumberFormatException e) {
            request.getSession().setAttribute("errorMessage", "Mã nhà cung cấp không hợp lệ!");
        }
        response.sendRedirect(request.getContextPath() + "/admin/suppliers");
    }

    private void handleSaveSupplier(HttpServletRequest request, NguoiDung admin, boolean isUpdate) {
        String tenNCC = safeTrim(request.getParameter("tenNCC"));
        String maSoThue = safeTrim(request.getParameter("maSoThue"));
        String sdt = safeTrim(request.getParameter("soDienThoai"));
        String email = safeTrim(request.getParameter("email"));
        String diaChi = safeTrim(request.getParameter("diaChi"));
        String hangPhanPhoi = safeTrim(request.getParameter("hangPhanPhoi"));

        if (tenNCC.length() < 2 || tenNCC.length() > 255) {
            request.getSession().setAttribute("errorMessage", "Tên nhà cung cấp phải từ 2 đến 255 ký tự!");
            return;
        }
        if (!email.isEmpty() && !ValidationUtils.isValidEmail(email)) {
            request.getSession().setAttribute("errorMessage", "Email nhà cung cấp không đúng định dạng!");
            return;
        }
        if (!sdt.isEmpty() && !sdt.matches("^[0-9+\\-\\s]{8,20}$")) {
            request.getSession().setAttribute("errorMessage", "Số điện thoại nhà cung cấp không hợp lệ!");
            return;
        }

        NhaCungCap ncc;
        if (isUpdate) {
            int id = Integer.parseInt(request.getParameter("maNCC"));
            ncc = supplierDAO.getSupplierById(id);
            if (ncc == null) {
                request.getSession().setAttribute("errorMessage", "Không tìm thấy nhà cung cấp cần cập nhật!");
                return;
            }
        } else {
            ncc = new NhaCungCap();
            ncc.setTrangThai(1);
        }

        ncc.setTenNCC(ValidationUtils.escapeHtml(tenNCC));
        ncc.setMaSoThue(ValidationUtils.escapeHtml(maSoThue));
        ncc.setSoDienThoai(sdt);
        ncc.setEmail(email);
        ncc.setDiaChi(ValidationUtils.escapeHtml(diaChi));
        ncc.setHangPhanPhoi(ValidationUtils.escapeHtml(hangPhanPhoi));

        boolean ok = isUpdate ? supplierDAO.updateSupplier(ncc) : supplierDAO.createSupplier(ncc);
        if (ok) {
            AdminServletHelper.recordAudit(request, admin, "NHA_CUNG_CAP",
                    isUpdate ? "UPDATE_SUPPLIER" : "CREATE_SUPPLIER",
                    ncc.getTenNCC() + " (#" + ncc.getMaNCC() + ")");
            request.getSession().setAttribute("successMessage",
                    (isUpdate ? "Đã cập nhật nhà cung cấp " : "Đã thêm nhà cung cấp ") + ncc.getTenNCC() + "!");
        } else {
            request.getSession().setAttribute("errorMessage", "Không thể lưu thông tin nhà cung cấp!");
        }
    }

    private String safeTrim(String val) {
        return val != null ? val.trim() : "";
    }
}
