package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.ContactDAO;
import com.javaweb.dao.TinNhanAdminDAO;
import com.javaweb.model.LienHe;
import com.javaweb.model.TinNhanAdmin;
import com.javaweb.utils.ValidationUtils;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;

@WebServlet(name = "ContactServlet", urlPatterns = {"/contact"})
public class ContactServlet extends HttpServlet {
    private ContactDAO contactDAO = new ContactDAO();
    private final TinNhanAdminDAO tinNhanAdminDAO = new TinNhanAdminDAO();
    private final com.javaweb.dao.ThongBaoDAO thongBaoDAO = new com.javaweb.dao.ThongBaoDAO();
    private final com.javaweb.dao.UserDAO userDAO = new com.javaweb.dao.UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        String hoTen = request.getParameter("hoTen");
        String soDienThoai = request.getParameter("soDienThoai");
        String email = request.getParameter("email");
        String chuDe = request.getParameter("chuDe");
        String noiDung = request.getParameter("noiDung");

        // Giữ lại giá trị người dùng đã nhập
        request.setAttribute("hoTen", hoTen);
        request.setAttribute("soDienThoai", soDienThoai);
        request.setAttribute("email", email);
        request.setAttribute("chuDe", chuDe);
        request.setAttribute("noiDung", noiDung);

        if (hoTen == null || hoTen.trim().isEmpty() || 
            soDienThoai == null || soDienThoai.trim().isEmpty() ||
            email == null || email.trim().isEmpty() ||
            noiDung == null || noiDung.trim().isEmpty()) {
            
            request.setAttribute("errorMessage", "Vui lòng điền đầy đủ các thông tin bắt buộc.");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
            return;
        }

        // Defense-in-depth: Validate CSRF if session exists
        jakarta.servlet.http.HttpSession session = request.getSession(false);
        if (session != null) {
            String sessionCsrf = (String) session.getAttribute("csrfToken");
            String requestCsrf = request.getParameter("csrfToken");
            if (sessionCsrf != null && requestCsrf != null && !sessionCsrf.equals(requestCsrf)) {
                request.setAttribute("errorMessage", "Phiên gửi yêu cầu không hợp lệ (CSRF verification failed).");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
                return;
            }
        }

        hoTen = hoTen.trim();
        soDienThoai = soDienThoai.trim();
        email = email.trim();
        chuDe = chuDe != null ? chuDe.trim() : "";
        noiDung = noiDung.trim();

        if (!com.javaweb.utils.ValidationUtils.isValidFullName(hoTen)) {
            request.setAttribute("errorMessage", "Họ tên không hợp lệ (Phải có từ 2 đến 100 ký tự)!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
            return;
        }

        // Validation số điện thoại theo ValidationUtils
        if (!com.javaweb.utils.ValidationUtils.isValidPhone(soDienThoai)) {
            request.setAttribute("errorMessage", "Số điện thoại không hợp lệ (Phải bắt đầu bằng 0 và có 10-11 chữ số)!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
            return;
        }

        // Validation Email theo ValidationUtils
        if (!com.javaweb.utils.ValidationUtils.isValidEmail(email)) {
            request.setAttribute("errorMessage", "Địa chỉ Email không hợp lệ (Ví dụ: name@example.com)!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
            return;
        }

        // Giới hạn độ dài văn bản phòng chống buffer overflow / DoS
        if (chuDe.length() > 200) {
            request.setAttribute("errorMessage", "Chủ đề không được vượt quá 200 ký tự!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
            return;
        }
        if (noiDung.length() > 3000) {
            request.setAttribute("errorMessage", "Nội dung liên hệ không được vượt quá 3000 ký tự!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
            return;
        }

        // Sanitize chống XSS / HTML Injection
        String sanitizedHoTen = ValidationUtils.escapeHtml(hoTen != null ? hoTen.trim() : "");
        String sanitizedChuDe = ValidationUtils.escapeHtml(chuDe != null ? chuDe.trim() : "");
        String sanitizedNoiDung = ValidationUtils.escapeHtml(noiDung != null ? noiDung.trim() : "");

        LienHe lh = new LienHe();
        lh.setHoTen(sanitizedHoTen);
        lh.setSoDienThoai(soDienThoai);
        lh.setEmail(email);
        lh.setChuDeCanHoTro(sanitizedChuDe);
        lh.setNoiDungChiTiet(sanitizedNoiDung);

        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
        int createdContactId = contactDAO.insertContactAndReturnId(lh);
        boolean isSuccess = createdContactId > 0;
        if (isSuccess) {
            TinNhanAdmin initialMsg = new TinNhanAdmin();
            initialMsg.setMaLienHe(createdContactId);
            initialMsg.setGuiTu(sanitizedHoTen);
            initialMsg.setEmailGuiTu(email);
            initialMsg.setNoiDung(sanitizedNoiDung);
            initialMsg.setTuAdmin(false);
            initialMsg.setDaDoc(false);
            tinNhanAdminDAO.insertMessage(initialMsg);

            try {
                thongBaoDAO.notifyAdmins(
                        userDAO.getAdminUsers(),
                        "CONTACT",
                        "Tin nhắn liên hệ mới từ " + hoTen,
                        "Khách hàng " + hoTen + " (" + email + ") vừa gửi yêu cầu hỗ trợ"
                                + (!chuDe.isEmpty() ? (" về \"" + chuDe + "\"") : "") + ".",
                        request.getContextPath() + "/admin/contacts");
            } catch (Exception ignored) {}
        }

        if (isAjax) {
            if (isSuccess) {
                com.javaweb.utils.AjaxResponseUtil.writeSuccess(
                    response,
                    "Cảm ơn bạn! Tin nhắn đã được gửi thành công. Chúng tôi sẽ liên hệ lại sớm.",
                    java.util.Map.of("email", email)
                );
            } else {
                com.javaweb.utils.AjaxResponseUtil.writeError(
                    response,
                    HttpServletResponse.SC_INTERNAL_SERVER_ERROR,
                    "CONTACT_SAVE_FAILED",
                    "Đã xảy ra lỗi khi gửi tin nhắn, vui lòng thử lại sau."
                );
            }
            return;
        }

        if (isSuccess) {
            request.removeAttribute("hoTen");
            request.removeAttribute("soDienThoai");
            request.removeAttribute("email");
            request.removeAttribute("chuDe");
            request.removeAttribute("noiDung");
            request.setAttribute("successMessage", "Cảm ơn bạn! Tin nhắn đã được gửi thành công. Chúng tôi sẽ liên hệ lại sớm.");
        } else {
            request.setAttribute("errorMessage", "Đã xảy ra lỗi khi gửi tin nhắn, vui lòng thử lại sau.");
        }

        request.getRequestDispatcher(ViewResolver.resolve(request, "client/info", "contact")).forward(request, response);
    }
}
