package com.javaweb.servlet;

import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.service.ProvinceService;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.ParamUtil;
import com.javaweb.utils.ValidationUtils;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.List;

/**
 * FR-26: Quản lý người dùng đầy đủ Full CRUD cho Quản trị viên (Admin).
 * Hỗ trợ Thêm mới, Chỉnh sửa, Xem danh sách, Đổi quyền, Khóa/Mở khóa, Xóa an
 * toàn.
 */
@WebServlet(name = "AdminUserServlet", urlPatterns = { "/admin/users" })
public class AdminUserServlet extends HttpServlet {
    private UserDAO userDAO = new UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        if (AuthUtil.requireAdmin(request, response) == null) {
            return;
        }

        String keyword = request.getParameter("keyword");
        String hoTen = request.getParameter("hoTen");
        String email = request.getParameter("email");
        String trangThai = request.getParameter("trangThai");

        int page = Math.max(1, ParamUtil.getInt(request, "page", 1));
        int pageSize = 10; // Chuẩn 10 bản ghi/trang theo đề bài Lab 5

        List<NguoiDung> users;
        int totalUsers;

        if ((hoTen != null && !hoTen.trim().isEmpty()) || (email != null && !email.trim().isEmpty())
                || (trangThai != null && !trangThai.trim().isEmpty())) {
            users = userDAO.searchUsersWithFilter(hoTen, email, trangThai, page, pageSize);
            totalUsers = userDAO.countUsersWithFilter(hoTen, email, trangThai);
            request.setAttribute("hoTen", hoTen);
            request.setAttribute("email", email);
            request.setAttribute("trangThai", trangThai);
        } else if (keyword != null && !keyword.trim().isEmpty()) {
            users = userDAO.searchUsers(keyword.trim());
            totalUsers = users.size();
            request.setAttribute("keyword", keyword);
        } else {
            users = userDAO.searchUsersWithFilter(null, null, null, page, pageSize);
            totalUsers = userDAO.countUsersWithFilter(null, null, null);
        }

        int totalPages = (int) Math.ceil((double) totalUsers / pageSize);
        for (NguoiDung u : users) {
            u.setMatKhau(null);
            u.setSalt(null);
        }
        request.setAttribute("users", users);
        request.setAttribute("currentPage", page);
        request.setAttribute("totalPages", Math.max(1, totalPages));
        request.setAttribute("totalUsers", totalUsers);
        request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_user")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");

        NguoiDung currentUser = AuthUtil.requireAdmin(request, response);
        if (currentUser == null) {
            return;
        }
        HttpSession session = request.getSession(false);

        // Validate CSRF Token
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (sessionCsrf == null || requestCsrf == null || !sessionCsrf.equals(requestCsrf)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String action = request.getParameter("action");

        try {
            if ("create".equals(action)) {
                String hoTen = request.getParameter("hoTen");
                String email = request.getParameter("email");
                String matKhau = request.getParameter("matKhau");
                String soDienThoai = request.getParameter("soDienThoai");
                String diaChi = request.getParameter("diaChi");
                String cccd = request.getParameter("cccd");
                String vaiTro = request.getParameter("vaiTro");
                String trangThai = request.getParameter("trangThai");
                String diemThuongStr = request.getParameter("diemThuong");

                if (hoTen == null || hoTen.trim().isEmpty() ||
                        email == null || email.trim().isEmpty() ||
                        matKhau == null || matKhau.trim().isEmpty() ||
                        soDienThoai == null || soDienThoai.trim().isEmpty()) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=missing_fields");
                    return;
                }

                hoTen = hoTen.trim();
                email = email.trim();
                soDienThoai = soDienThoai.trim();
                String province = request.getParameter("province");
                String ward = request.getParameter("ward");
                String street = request.getParameter("street");
                String district = request.getParameter("district");
                if (province != null && !province.trim().isEmpty()) {
                    diaChi = ProvinceService.getInstance().formatAddressWithHistoricalSupport(street, ward, district,
                            province);
                } else {
                    diaChi = diaChi != null ? diaChi.trim() : "";
                }
                cccd = cccd != null ? cccd.trim() : "";
                vaiTro = normalizeRole(vaiTro);
                trangThai = ("Locked".equalsIgnoreCase(trangThai)) ? "Locked" : "Active";
                int diemThuong = 0;
                try {
                    if (diemThuongStr != null && !diemThuongStr.trim().isEmpty()) {
                        diemThuong = Integer.parseInt(diemThuongStr.trim());
                    }
                } catch (Exception ignored) {
                }

                // Validate phone
                if (!ValidationUtils.isValidPhone(soDienThoai)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_phone");
                    return;
                }

                // Validate password
                if (!ValidationUtils.isValidPassword(matKhau)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=password_invalid");
                    return;
                }

                // Check duplicate email
                if (userDAO.checkEmailExist(email)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=email_exists");
                    return;
                }

                // Check duplicate phone (Admin phone exception rule)
                if (!userDAO.checkPhoneAvailable(soDienThoai, 0, vaiTro)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=phone_exists");
                    return;
                }

                // CCCD validation if provided
                if (!cccd.isEmpty() && !cccd.matches("^[0-9]{12}$")) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_cccd");
                    return;
                }

                // Mã số thuế (MST)
                String maSoThue = request.getParameter("maSoThue");
                if (maSoThue == null || maSoThue.trim().isEmpty()) {
                    maSoThue = request.getParameter("MST");
                }
                if ((maSoThue == null || maSoThue.trim().isEmpty()) && !cccd.isEmpty()) {
                    maSoThue = cccd;
                }
                if (maSoThue != null && !maSoThue.trim().isEmpty()) {
                    maSoThue = maSoThue.trim().toUpperCase();
                    if (!ValidationUtils.isValidTaxCode(maSoThue)) {
                        response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_mst");
                        return;
                    }
                } else {
                    maSoThue = null;
                }

                NguoiDung newUser = new NguoiDung();
                newUser.setHoTen(hoTen);
                newUser.setEmail(email);
                newUser.setMatKhau(matKhau); // Plaintext compatible
                newUser.setSoDienThoai(soDienThoai);
                newUser.setDiaChi(diaChi);
                newUser.setCccd(cccd.isEmpty() ? null : cccd);
                newUser.setMaSoThue(maSoThue);
                newUser.setVaiTro(vaiTro);
                newUser.setTrangThai(trangThai);
                newUser.setDiemThuong(diemThuong);

                String dobStr = request.getParameter("dob");
                if (dobStr == null || dobStr.trim().isEmpty()) {
                    dobStr = request.getParameter("ngaySinh");
                }
                if (dobStr != null && !dobStr.trim().isEmpty()) {
                    try {
                        newUser.setNgaySinh(java.sql.Date.valueOf(dobStr.trim()));
                    } catch (Exception ignored) {
                    }
                }

                boolean success = userDAO.insertUserByAdmin(newUser);
                if (success) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?message=created");
                } else {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=create_failed");
                }
                return;

            } else if ("update".equals(action)) {
                int id = Integer.parseInt(request.getParameter("id"));
                String hoTen = request.getParameter("hoTen");
                String email = request.getParameter("email");
                String matKhau = request.getParameter("matKhau"); // Optional
                String soDienThoai = request.getParameter("soDienThoai");
                String diaChi = request.getParameter("diaChi");
                String cccd = request.getParameter("cccd");
                String vaiTro = request.getParameter("vaiTro");
                String trangThai = request.getParameter("trangThai");

                if (hoTen == null || hoTen.trim().isEmpty() ||
                        email == null || email.trim().isEmpty() ||
                        soDienThoai == null || soDienThoai.trim().isEmpty()) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=missing_fields");
                    return;
                }

                hoTen = hoTen.trim();
                email = email.trim();
                soDienThoai = soDienThoai.trim();
                String province = request.getParameter("province");
                String ward = request.getParameter("ward");
                String street = request.getParameter("street");
                String district = request.getParameter("district");
                if (province != null && !province.trim().isEmpty()) {
                    diaChi = ProvinceService.getInstance().formatAddressWithHistoricalSupport(street, ward, district,
                            province);
                } else {
                    diaChi = diaChi != null ? diaChi.trim() : "";
                }
                cccd = cccd != null ? cccd.trim() : "";
                vaiTro = normalizeRole(vaiTro);
                trangThai = ("Locked".equalsIgnoreCase(trangThai)) ? "Locked" : "Active";

                // Self-demotion & Self-lockout Defense
                NguoiDung curAdmin = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
                if (curAdmin != null && curAdmin.getMaNguoiDung() == id) {
                    if (!"Admin".equalsIgnoreCase(vaiTro)) {
                        response.sendRedirect(request.getContextPath() + "/admin/users?error=self_demote_forbidden");
                        return;
                    }
                    if ("Locked".equalsIgnoreCase(trangThai)) {
                        response.sendRedirect(request.getContextPath() + "/admin/users?error=self_lock_forbidden");
                        return;
                    }
                }

                // Validate phone
                if (!ValidationUtils.isValidPhone(soDienThoai)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_phone");
                    return;
                }

                // Check duplicate email
                NguoiDung existingByEmail = userDAO.findByEmail(email);
                if (existingByEmail != null && existingByEmail.getMaNguoiDung() != id) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=email_exists");
                    return;
                }

                // Check duplicate phone (Admin phone exception rule)
                if (!userDAO.checkPhoneAvailable(soDienThoai, id, vaiTro)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=phone_exists");
                    return;
                }

                // CCCD validation if provided
                if (!cccd.isEmpty() && !cccd.matches("^[0-9]{12}$")) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_cccd");
                    return;
                }

                // Mã số thuế (MST)
                String maSoThue = request.getParameter("maSoThue");
                if (maSoThue == null || maSoThue.trim().isEmpty()) {
                    maSoThue = request.getParameter("MST");
                }
                if ((maSoThue == null || maSoThue.trim().isEmpty()) && !cccd.isEmpty()) {
                    maSoThue = cccd;
                }
                if (maSoThue != null && !maSoThue.trim().isEmpty()) {
                    maSoThue = maSoThue.trim().toUpperCase();
                    if (!ValidationUtils.isValidTaxCode(maSoThue)) {
                        response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_mst");
                        return;
                    }
                } else {
                    maSoThue = null;
                }

                if (matKhau != null && !matKhau.trim().isEmpty()) {
                    if (!ValidationUtils.isValidPassword(matKhau.trim())) {
                        response.sendRedirect(request.getContextPath() + "/admin/users?error=password_invalid");
                        return;
                    }
                }

                NguoiDung updateUser = new NguoiDung();
                updateUser.setMaNguoiDung(id);
                updateUser.setHoTen(hoTen);
                updateUser.setEmail(email);
                if (matKhau != null && !matKhau.trim().isEmpty()) {
                    updateUser.setMatKhau(matKhau.trim());
                } else {
                    updateUser.setMatKhau(null); // Keep old password
                }
                updateUser.setSoDienThoai(soDienThoai);
                updateUser.setDiaChi(diaChi);
                updateUser.setCccd(cccd.isEmpty() ? null : cccd);
                updateUser.setMaSoThue(maSoThue);
                updateUser.setVaiTro(vaiTro);
                updateUser.setTrangThai(trangThai);

                String dobStr = request.getParameter("dob");
                if (dobStr == null || dobStr.trim().isEmpty()) {
                    dobStr = request.getParameter("ngaySinh");
                }
                if (dobStr != null && !dobStr.trim().isEmpty()) {
                    try {
                        updateUser.setNgaySinh(java.sql.Date.valueOf(dobStr.trim()));
                    } catch (Exception ignored) {
                    }
                }

                boolean success = userDAO.updateUserByAdmin(updateUser);
                if (success) {
                    // Đồng bộ MST sang các hóa đơn bán hàng snapshot nếu là Customer
                    try {
                        new com.javaweb.dao.HoaDonDAO().syncCustomerTaxCode(updateUser.getMaNguoiDung(),
                                updateUser.getMaSoThue());
                    } catch (Exception ignored) {
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/users?message=updated");
                } else {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=update_failed");
                }
                return;

            } else if ("toggleStatus".equals(action)) {
                boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
                int id = Integer.parseInt(request.getParameter("id"));
                String status = request.getParameter("status");
                NguoiDung curAdmin = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
                if (curAdmin != null && curAdmin.getMaNguoiDung() == id && "Locked".equalsIgnoreCase(status)) {
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN,
                                "SELF_LOCK_FORBIDDEN", "Không thể tự khóa tài khoản đang đăng nhập.");
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=self_lock_forbidden");
                    return;
                }
                boolean ok = userDAO.updateUserStatus(id, status);
                if (isAjax) {
                    if (ok) {
                        com.javaweb.utils.AjaxResponseUtil.writeSuccess(response,
                                "Cập nhật trạng thái tài khoản thành công!", java.util.Map.of("id", id, "status",
                                        status != null ? status : "", "displayValue", status != null ? status : ""));
                    } else {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST,
                                "STATUS_UPDATE_FAILED", "Cập nhật trạng thái tài khoản thất bại.");
                    }
                    return;
                }
                response.sendRedirect(
                        request.getContextPath() + "/admin/users?message=" + (ok ? "status_updated" : "update_failed"));
                return;
            } else if ("changeRole".equals(action)) {
                boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
                int id = Integer.parseInt(request.getParameter("id"));
                String role = request.getParameter("role");
                if (role == null || (!role.equalsIgnoreCase("Admin") && !role.equalsIgnoreCase("Technician") && !role.equalsIgnoreCase("Customer"))) {
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST,
                                "INVALID_ROLE", "Vai trò không hợp lệ.");
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_role");
                    return;
                }
                NguoiDung curAdmin = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
                if (curAdmin != null && curAdmin.getMaNguoiDung() == id && !"Admin".equalsIgnoreCase(role)) {
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN,
                                "SELF_DEMOTE_FORBIDDEN", "Không thể tự hạ quyền tài khoản đang đăng nhập.");
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=self_demote_forbidden");
                    return;
                }
                role = normalizeRole(role);
                boolean ok = userDAO.updateUserRole(id, role);
                if (isAjax) {
                    if (ok) {
                        com.javaweb.utils.AjaxResponseUtil.writeSuccess(response,
                                "Cập nhật vai trò người dùng thành công!",
                                java.util.Map.of("id", id, "role", role, "displayValue", role));
                    } else {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST,
                                "ROLE_UPDATE_FAILED", "Cập nhật vai trò thất bại.");
                    }
                    return;
                }
                response.sendRedirect(
                        request.getContextPath() + "/admin/users?message=" + (ok ? "role_updated" : "update_failed"));
                return;
            } else if ("delete".equals(action)) {
                boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
                int id = Integer.parseInt(request.getParameter("id"));
                NguoiDung curAdmin = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
                if (curAdmin != null && curAdmin.getMaNguoiDung() == id) {
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN,
                                "SELF_DELETE_FORBIDDEN", "Không thể tự xóa tài khoản đang đăng nhập.");
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=self_delete_forbidden");
                    return;
                }
                if (userDAO.hasOrders(id)) {
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_CONFLICT,
                                "USER_HAS_ORDERS", "Không thể xóa tài khoản đã có lịch sử đơn hàng.");
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=has_orders");
                } else {
                    boolean ok = userDAO.deleteUser(id);
                    if (isAjax) {
                        if (ok) {
                            com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, "Đã xóa tài khoản thành công!",
                                    java.util.Map.of("id", id, "action", "delete"));
                        } else {
                            com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST,
                                    "USER_DELETE_FAILED", "Xóa tài khoản thất bại.");
                        }
                        return;
                    }
                    response.sendRedirect(
                            request.getContextPath() + "/admin/users?message=" + (ok ? "deleted" : "delete_failed"));
                }
                return;
            } else if ("resetPassword".equals(action)) {
                int id;
                try {
                    id = Integer.parseInt(request.getParameter("id"));
                } catch (Exception e) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_id");
                    return;
                }

                NguoiDung target = userDAO.findById(id);
                if (target == null) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=user_not_found");
                    return;
                }

                String matKhau = request.getParameter("matKhau");
                String confirmPassword = request.getParameter("confirmPassword");

                if (matKhau == null || matKhau.isEmpty() || confirmPassword == null || confirmPassword.isEmpty()) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=password_missing");
                    return;
                }

                // Password rules: >= 8 chars, contains letter and number, case-sensitive, no
                // trim/normalize
                if (!ValidationUtils.isValidPassword(matKhau)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=password_invalid");
                    return;
                }

                if (!ValidationUtils.isPasswordMatching(matKhau, confirmPassword)) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=password_mismatch");
                    return;
                }

                boolean updated = userDAO.updatePassword(id, matKhau);
                if (updated) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?message=password_reset");
                } else {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=reset_failed");
                }
                return;
            } else if ("randomResetPassword".equals(action)) {
                // LAB 5 - BÀI 3: Random mật khẩu mới cho nhân viên, lưu DB và gửi qua Email
                int id;
                try {
                    id = Integer.parseInt(request.getParameter("id"));
                } catch (Exception e) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_id");
                    return;
                }

                NguoiDung target = userDAO.findById(id);
                if (target == null) {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=user_not_found");
                    return;
                }

                // 1. Sinh mật khẩu ngẫu nhiên an toàn (độ dài 10 ký tự, có chữ hoa, thường, số,
                // ký tự đặc biệt)
                String rawRandomPassword = com.javaweb.utils.PasswordUtil.generateRandomPassword(10);

                // 2. Lưu mật khẩu vừa sinh vào Database (mã hóa chuẩn PBKDF2WithHmacSHA256 kèm
                // Salt)
                boolean updated = userDAO.updatePassword(id, rawRandomPassword);

                // 3. Gửi thông báo thật gắn trực tiếp vào tài khoản người dùng & ghi log hệ
                // thống
                if (updated) {
                    boolean notified = com.javaweb.service.EmailService.sendPasswordResetNotification(
                            target, rawRandomPassword, request.getContextPath());
                    try {
                        new com.javaweb.dao.LogHeThongDAO().insertLog(
                                currentUser.getMaNguoiDung(),
                                "Cấp lại mật khẩu ngẫu nhiên & gửi thông báo cho tài khoản #" + id + " ("
                                        + target.getEmail() + ")",
                                "NGUOI_DUNG");
                    } catch (Exception ignored) {
                    }
                    if (notified) {
                        request.getSession().setAttribute("tempResetPasswordFlash", rawRandomPassword);
                        response.sendRedirect(request.getContextPath()
                                + "/admin/users?message=password_random_reset_success");
                    } else {
                        response.sendRedirect(request.getContextPath() + "/admin/users?error=reset_failed");
                    }
                } else {
                    response.sendRedirect(request.getContextPath() + "/admin/users?error=reset_failed");
                }
                return;
            }
        } catch (Exception e) {
            response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_data");
            return;
        }

        response.sendRedirect(request.getContextPath() + "/admin/users");
    }

    private static String normalizeRole(String rawRole) {
        if ("Admin".equalsIgnoreCase(rawRole)) {
            return "Admin";
        }
        if ("Technician".equalsIgnoreCase(rawRole)) {
            return "Technician";
        }
        return "Customer";
    }
}
