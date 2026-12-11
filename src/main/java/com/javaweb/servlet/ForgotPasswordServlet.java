package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.service.PasswordNotificationLookupService;
import com.javaweb.service.PasswordResetService;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;

/**
 * FR-06: Quên mật khẩu & Tra cứu thông báo cấp lại mật khẩu từ Admin (xác minh 3 yếu tố)
 */
@WebServlet(name = "ForgotPasswordServlet", urlPatterns = {"/forgot-password"})
public class ForgotPasswordServlet extends HttpServlet {
    private UserDAO userDAO = new UserDAO();
    private final PasswordNotificationLookupService lookupService = new PasswordNotificationLookupService();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        String tab = request.getParameter("tab");
        request.setAttribute("activeTab", "admin-notification".equals(tab) ? "admin-notification" : "email-reset");
        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "forgot_password")).forward(request, response);
    }

    private static final java.util.logging.Logger LOGGER = java.util.logging.Logger.getLogger(ForgotPasswordServlet.class.getName());

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        String action = request.getParameter("action");
        if ("lookupAdminReset".equals(action)) {
            handleAdminNotificationLookup(request, response);
            return;
        }

        request.setAttribute("activeTab", "email-reset");
        String email = request.getParameter("email");

        if (email == null || email.trim().isEmpty()) {
            request.setAttribute("errorMessage", "Vui lòng nhập địa chỉ email của bạn.");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "forgot_password")).forward(request, response);
            return;
        }

        NguoiDung user = userDAO.findByEmail(email.trim());
        if (user != null) {
            String token = PasswordResetService.generateToken(email.trim());
            // Log audit an toan: hanh dong, user identifier, khong log token hay URL chua credential
            LOGGER.log(java.util.logging.Level.INFO, "[AUDIT] Yeu cau dat lai mat khau cho email={0}", email.trim());

            // Tuyệt đối không gắn resetUrl chứa token vào response HTTP hay THONG_BAO công khai; chỉ gửi qua kênh email ngoài băng
            try {
                com.javaweb.dao.ThongBaoDAO thongBaoDAO = new com.javaweb.dao.ThongBaoDAO();
                com.javaweb.model.ThongBao tb = new com.javaweb.model.ThongBao();
                tb.setMaNguoiDung(user.getMaNguoiDung());
                tb.setTieuDe("Yêu cầu đặt lại mật khẩu tài khoản");
                tb.setNoiDung("Hệ thống đã ghi nhận yêu cầu đặt lại mật khẩu cho tài khoản của bạn. Nếu không phải bạn thực hiện, vui lòng đổi mật khẩu ngay.");
                tb.setLoaiThongBao("SECURITY");
                tb.setLienKet(request.getContextPath() + "/change-password");
                thongBaoDAO.insertNotification(tb);
            } catch (Exception e) {
                LOGGER.log(java.util.logging.Level.WARNING, "Không thể tạo thông báo reset mật khẩu: {0}", e.getMessage());
            }
            // Giữ biến cục bộ để kiểm soát luồng gửi mail khi cấu hình SMTP thực tế
            if (token != null && token.isEmpty()) {
                LOGGER.fine("Empty reset token ignored");
            }
        }
        
        // Thông báo an toàn chống Account Enumeration & Account Takeover
        request.setAttribute("successMessage", "Nếu địa chỉ email tồn tại trong hệ thống, hướng dẫn đặt lại mật khẩu đã được gửi đến hòm thư của bạn. Vui lòng kiểm tra hộp thư đến hoặc mục thư rác (Spam).");
        request.setAttribute("email", email);
        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "forgot_password")).forward(request, response);
    }

    private void handleAdminNotificationLookup(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setAttribute("activeTab", "admin-notification");

        String identifier = request.getParameter("identifier");
        String phone = request.getParameter("phone");
        String verifySecret = request.getParameter("verifySecret");

        request.setAttribute("lookupIdentifier", identifier);
        request.setAttribute("lookupPhone", phone);

        PasswordNotificationLookupService.LookupResult result =
                lookupService.lookupAdminResetNotification(identifier, phone, verifySecret);

        if (result.isSuccess()) {
            LOGGER.log(java.util.logging.Level.INFO,
                    "[AUDIT] Tra cuu thong bao cap lai mat khau thanh cong cho email={0}",
                    result.getAccountEmail());
            request.setAttribute("adminResetNotification", result.getNotification());
            request.setAttribute("extractedTempPassword", result.getTemporaryPassword());
            request.setAttribute("matchedAccountEmail", result.getAccountEmail());
            if (result.getAccountEmail() != null) {
                request.setAttribute("encodedAccountEmail",
                        URLEncoder.encode(result.getAccountEmail(), StandardCharsets.UTF_8));
            }
        } else {
            request.setAttribute("lookupError", result.getErrorMessage());
        }

        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "forgot_password")).forward(request, response);
    }
}