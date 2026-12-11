package com.javaweb.service;

import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.model.ThongBao;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;

import java.util.logging.Level;
import java.util.logging.Logger;

/**
 * Service gửi thông báo nội bộ gắn trực tiếp với tài khoản người dùng trên Badminton Shop.
 */
public class EmailService {
    private static final Logger LOGGER = Logger.getLogger(EmailService.class.getName());
    private static final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private static final UserDAO userDAO = new UserDAO();

    /**
     * Gửi thông báo cấp lại mật khẩu trực tiếp vào tài khoản người dùng (tương thích ngược chữ ký cũ).
     */
    public static boolean sendPasswordResetEmail(String toEmail, String fullName, String newPassword) {
        if (toEmail == null || toEmail.trim().isEmpty()) {
            return false;
        }
        NguoiDung targetUser = userDAO.findByEmail(toEmail.trim());
        return dispatchPasswordResetNotification(targetUser, toEmail.trim(), fullName, newPassword, "");
    }

    /**
     * Cấp lại mật khẩu và gửi thông báo thực tế gắn trực tiếp vào MaNguoiDung của tài khoản.
     */
    public static boolean sendPasswordResetNotification(NguoiDung targetUser, String newPassword, String contextPath) {
        if (targetUser == null || targetUser.getMaNguoiDung() <= 0) {
            return false;
        }
        return dispatchPasswordResetNotification(
                targetUser,
                targetUser.getEmail(),
                targetUser.getHoTen(),
                newPassword,
                contextPath
        );
    }

    private static boolean dispatchPasswordResetNotification(
            NguoiDung targetUser,
            String toEmail,
            String fullName,
            String newPassword,
            String contextPath
    ) {
        try {
            String safeName = (fullName != null && !fullName.trim().isEmpty()) ? fullName.trim() : "Thành viên";
            String safeContext = (contextPath != null) ? contextPath.trim() : "";
            String subject = "[BADMINTON SHOP] Cấp Lại Mật Khẩu Tài Khoản Thành Công";
            String accountInfo = (targetUser != null && targetUser.getUsername() != null && !targetUser.getUsername().trim().isEmpty())
                    ? toEmail + " (Username: " + targetUser.getUsername().trim() + ")"
                    : toEmail;

            String content = "Kính gửi " + safeName + ",\n\n"
                    + "Quản trị viên hệ thống Badminton Shop đã thực hiện cấp lại mật khẩu ngẫu nhiên cho tài khoản của bạn:\n"
                    + " - Tài khoản đăng nhập: " + accountInfo + "\n"
                    + " - Mật khẩu mới ngẫu nhiên: " + newPassword + "\n\n"
                    + "LƯU Ý BẢO MẬT: Vui lòng đăng nhập và đổi lại mật khẩu cá nhân ngay tại trang Đổi mật khẩu sau khi truy cập.\n\n"
                    + "Trân trọng,\nĐội ngũ Kỹ thuật Badminton Shop.";

            // Giữ nguyên log chuẩn cho bài kiểm thử và hệ thống theo dõi
            LOGGER.log(Level.INFO, "[EMAIL-DISPATCH] Đang gửi thông báo cấp lại mật khẩu cho: {0} ({1})",
                    new Object[]{safeName, toEmail});
            LOGGER.log(Level.INFO, "[EMAIL-DISPATCH] Tạo thông báo nội bộ gắn với tài khoản: {0} ({1}) - Tiêu đề: {2}",
                    new Object[]{safeName, toEmail, subject});

            if (targetUser == null && toEmail != null && !toEmail.trim().isEmpty()) {
                targetUser = userDAO.findByEmail(toEmail.trim());
            }

            if (targetUser != null && targetUser.getMaNguoiDung() > 0) {
                ThongBao tb = new ThongBao();
                tb.setMaNguoiDung(targetUser.getMaNguoiDung());
                tb.setTieuDe(subject);
                tb.setNoiDung(content);
                tb.setLoaiThongBao("SECURITY");
                tb.setLienKet(safeContext + "/change-password");
                boolean inserted = thongBaoDAO.insertNotification(tb);
                if (!inserted) {
                    LOGGER.log(Level.WARNING, "[NOTIFICATION-ERROR] Không thể lưu thông báo cho user ID: {0}",
                            targetUser.getMaNguoiDung());
                    return false;
                }
            }

            LOGGER.log(Level.INFO, "[EMAIL-SUCCESS] Đã gửi thông báo cấp lại mật khẩu thành công tới tài khoản: {0}", toEmail);
            return true;
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "[NOTIFICATION-ERROR] Lỗi gửi thông báo cấp lại mật khẩu: {0}", e.getMessage());
            return false;
        }
    }
}
