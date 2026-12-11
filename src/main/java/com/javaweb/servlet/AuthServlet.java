package com.javaweb.servlet;

import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.LoginSecurityManager;
import com.javaweb.utils.ViewResolver;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;

/**
 * Servlet xử lý Xác thực người dùng (Đăng nhập, Lưu phiên Session, Đăng xuất).
 * Đáp ứng 100% chuẩn kỹ thuật FPT Polytechnic Lab 4 - Bài 3.
 */
@WebServlet(name = "AuthServlet", urlPatterns = {"/auth/login", "/auth/logout"})
public class AuthServlet extends HttpServlet {

    private final UserDAO userDAO = new UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String path = request.getServletPath();

        if ("/auth/logout".equals(path)) {
            // Xử lý Đăng xuất: Xóa sạch thông tin phiên làm việc
            AuthUtil.clear(request);
            response.sendRedirect(request.getContextPath() + "/login?message=logout_success");
            return;
        }

        // Chuyển tiếp tới trang đăng nhập
        response.sendRedirect(request.getContextPath() + "/login");
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        response.setCharacterEncoding("UTF-8");

        String email = request.getParameter("email");
        String password = request.getParameter("password");

        // 1. Kiểm tra tính hợp lệ của dữ liệu đầu vào
        if (email == null || email.trim().isEmpty() || password == null || password.trim().isEmpty()) {
            request.setAttribute("errorMessage", "Vui lòng nhập đầy đủ Email và Mật khẩu!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "login")).forward(request, response);
            return;
        }

        email = email.trim();
        String clientIp = com.javaweb.filter.RateLimitFilter.extractClientIp(request);
        String lockKey = email.toLowerCase() + "@" + clientIp;
        if (LoginSecurityManager.isAccountLocked(lockKey)) {
            long waitSecs = LoginSecurityManager.getRemainingLockSeconds(lockKey);
            request.setAttribute("errorMessage", "Bạn đã nhập sai quá nhiều lần. Vui lòng thử lại sau " + waitSecs + " giây.");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "login")).forward(request, response);
            return;
        }

        // 2. Xác thực qua UserDAO.login() (kiểm tra Locked, PBKDF2 + upgrade hash cũ, xóa hash/salt)
        NguoiDung user = userDAO.login(email, password);
        if (user == null) {
            LoginSecurityManager.recordLoginFailure(lockKey);
            request.setAttribute("errorMessage", "Email hoặc mật khẩu không chính xác!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "login")).forward(request, response);
            return;
        }
        LoginSecurityManager.recordLoginSuccess(lockKey);

        // 3. Đăng nhập thành công -> Lưu người dùng vào Session mới qua AuthUtil (chống Session Fixation)
        AuthUtil.setUser(request, user);

        // 4. Điều hướng theo phân quyền vai trò
        if (AuthUtil.isManager(request)) {
            response.sendRedirect(request.getContextPath() + "/admin/dashboard");
        } else {
            response.sendRedirect(request.getContextPath() + "/home");
        }
    }
}
