package com.javaweb.servlet;

import com.javaweb.connect.DBConnection;
import com.javaweb.dao.DiscountDAO;
import com.javaweb.model.MaGiamGia;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 * NewsletterServlet - Xử lý đăng ký nhận bản tin.
 * Lưu email đăng ký vào SQL NGUOI_DANG_KY_BAN_TIN và chỉ trả về voucher thật đang có trong MA_GIAM_GIA.
 */
@WebServlet(name = "NewsletterServlet", urlPatterns = {"/newsletter"})
public class NewsletterServlet extends HttpServlet {
    private static final Logger LOGGER = Logger.getLogger(NewsletterServlet.class.getName());
    private final DiscountDAO discountDAO = new DiscountDAO();
    private static volatile boolean subscriberTableInitialized = false;

    @Override
    public void init() throws ServletException {
        super.init();
        ensureSubscriberTableExists();
    }

    private static synchronized void ensureSubscriberTableExists() {
        if (subscriberTableInitialized) {
            return;
        }
        String sql = "IF OBJECT_ID('NGUOI_DANG_KY_BAN_TIN', 'U') IS NULL " +
                "CREATE TABLE NGUOI_DANG_KY_BAN_TIN (" +
                "    MaDangKy INT IDENTITY(1,1) PRIMARY KEY," +
                "    Email VARCHAR(255) NOT NULL UNIQUE," +
                "    NgayDangKy DATETIME DEFAULT GETDATE()," +
                "    TrangThai NVARCHAR(50) DEFAULT N'Đang đăng ký'" +
                ")";
        try (Connection conn = DBConnection.getConnection()) {
            if (conn != null) {
                try (Statement stmt = conn.createStatement()) {
                    stmt.executeUpdate(sql);
                    subscriberTableInitialized = true;
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "[NewsletterServlet] Không thể khởi tạo bảng NGUOI_DANG_KY_BAN_TIN: " + e.getMessage());
        }
    }

    private SaveResult saveSubscriberEmail(String email) {
        ensureSubscriberTableExists();
        String normalized = email.trim().toLowerCase();
        String checkSql = "SELECT 1 FROM NGUOI_DANG_KY_BAN_TIN WHERE LOWER(Email) = ?";
        String insertSql = "INSERT INTO NGUOI_DANG_KY_BAN_TIN (Email) VALUES (?)";
        try (Connection conn = DBConnection.getConnection()) {
            if (conn == null) {
                return SaveResult.DB_ERROR;
            }
            try (PreparedStatement checkPs = conn.prepareStatement(checkSql)) {
                checkPs.setString(1, normalized);
                try (ResultSet rs = checkPs.executeQuery()) {
                    if (rs.next()) {
                        return SaveResult.ALREADY_SUBSCRIBED;
                    }
                }
            }
            try (PreparedStatement insertPs = conn.prepareStatement(insertSql)) {
                insertPs.setString(1, normalized);
                insertPs.executeUpdate();
                return SaveResult.SAVED;
            }
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "[NewsletterServlet] Lỗi lưu email đăng ký bản tin: " + e.getMessage());
            return SaveResult.DB_ERROR;
        }
    }

    private MaGiamGia findRealActiveVoucher() {
        try {
            List<MaGiamGia> discounts = discountDAO.getAllDiscounts();
            if (discounts == null) {
                return null;
            }
            for (MaGiamGia mg : discounts) {
                if (mg != null && mg.isActive() && !mg.isFlashSale() && mg.getMaCode() != null && !mg.getMaCode().isBlank()) {
                    return mg;
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.FINE, "[NewsletterServlet] Lỗi truy vấn MA_GIAM_GIA: " + e.getMessage());
        }
        return null;
    }

    private enum SaveResult {
        SAVED, ALREADY_SUBSCRIBED, DB_ERROR
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");
        response.setContentType("application/json;charset=UTF-8");
        response.setCharacterEncoding("UTF-8");
        PrintWriter out = response.getWriter();

        String email = request.getParameter("email");
        if (!com.javaweb.utils.ValidationUtils.isValidEmail(email)) {
            out.print("{\"success\": false, \"message\": \"Vui lòng nhập địa chỉ email hợp lệ (Ví dụ: name@example.com).\"}");
            return;
        }

        SaveResult saveResult = saveSubscriberEmail(email);
        if (saveResult == SaveResult.DB_ERROR) {
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.print("{\"success\": false, \"message\": \"Không thể lưu thông tin đăng ký vào lúc này. Vui lòng thử lại sau!\"}");
            return;
        }

        MaGiamGia activeVoucher = findRealActiveVoucher();
        if (activeVoucher != null) {
            String safeCode = activeVoucher.getMaCode().trim().replace("\"", "");
            String prefix = (saveResult == SaveResult.ALREADY_SUBSCRIBED)
                    ? "Email của bạn đã được đăng ký nhận bản tin trước đó! Mã ưu đãi đang áp dụng trên hệ thống: "
                    : "Đăng ký thành công! Mã ưu đãi đang mở trên hệ thống: ";
            out.print("{\"success\": true, \"code\": \"" + safeCode + "\", \"message\": \"" + prefix + safeCode + "\"}");
        } else {
            String msg = (saveResult == SaveResult.ALREADY_SUBSCRIBED)
                    ? "Email của bạn đã đăng ký nhận bản tin ưu đãi từ SMASH Badminton!"
                    : "Đăng ký nhận bản tin thành công! Bạn sẽ nhận thông báo ngay khi cửa hàng phát hành ưu đãi mới.";
            out.print("{\"success\": true, \"message\": \"" + msg + "\"}");
        }
    }
}
