package com.javaweb.service;

import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import com.javaweb.utils.LoginSecurityManager;

import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.util.Objects;
import java.util.function.Function;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Nghiệp vụ xác minh danh tính 3 yếu tố (Email/Username + SĐT + CCCD/Ngày sinh)
 * để người dùng chưa đăng nhập nhận thông báo cấp lại mật khẩu từ Admin an toàn offline.
 */
public class PasswordNotificationLookupService {

    private static final String LOCK_KEY_PREFIX = "pwlookup:";
    private static final String GENERIC_ERROR_MESSAGE =
            "Thông tin xác minh chưa chính xác hoặc tài khoản hiện chưa có thông báo cấp lại mật khẩu mới.";
    private static final Pattern TEMP_PW_PATTERN =
            Pattern.compile("Mật khẩu mới(?: ngẫu nhiên)?\\s*:\\s*([^\\r\\n]+)");

    private final UserDAO userDAO;
    private final ThongBaoDAO thongBaoDAO;
    private final Function<String, String> resetTokenGenerator;

    public static final class LookupResult {
        private final boolean success;
        private final String errorMessage;
        private final ThongBao notification;
        private final String temporaryPassword;
        private final String accountEmail;
        private final String resetToken;

        private LookupResult(
                boolean success,
                String errorMessage,
                ThongBao notification,
                String temporaryPassword,
                String accountEmail,
                String resetToken
        ) {
            this.success = success;
            this.errorMessage = errorMessage;
            this.notification = notification;
            this.temporaryPassword = temporaryPassword;
            this.accountEmail = accountEmail;
            this.resetToken = resetToken;
        }

        public static LookupResult fail(String errorMessage) {
            return new LookupResult(false, errorMessage, null, null, null, null);
        }

        public static LookupResult ok(
                ThongBao notification,
                String temporaryPassword,
                String accountEmail,
                String resetToken
        ) {
            return new LookupResult(true, null, notification, temporaryPassword, accountEmail, resetToken);
        }

        public boolean isSuccess() { return success; }
        public String getErrorMessage() { return errorMessage; }
        public ThongBao getNotification() { return notification; }
        public String getTemporaryPassword() { return temporaryPassword; }
        public String getAccountEmail() { return accountEmail; }
        public String getResetToken() { return resetToken; }
    }

    public PasswordNotificationLookupService() {
        this(new UserDAO(), new ThongBaoDAO(), PasswordResetService::generateToken);
    }

    public PasswordNotificationLookupService(
            UserDAO userDAO,
            ThongBaoDAO thongBaoDAO,
            Function<String, String> resetTokenGenerator
    ) {
        this.userDAO = Objects.requireNonNull(userDAO);
        this.thongBaoDAO = Objects.requireNonNull(thongBaoDAO);
        this.resetTokenGenerator = Objects.requireNonNull(resetTokenGenerator);
    }

    /**
     * Xác minh 3 yếu tố và trả về thông báo cấp lại mật khẩu mới nhất chưa đọc (chỉ xem 1 lần).
     */
    public LookupResult lookupAdminResetNotification(String identifier, String phone, String verifySecret) {
        if (identifier == null || identifier.trim().isEmpty()
                || phone == null || phone.trim().isEmpty()
                || verifySecret == null || verifySecret.trim().isEmpty()) {
            return LookupResult.fail("Vui lòng nhập đầy đủ Email/Username, Số điện thoại và CCCD hoặc Ngày sinh.");
        }

        String cleanId = identifier.trim();
        String lockKey = LOCK_KEY_PREFIX + cleanId.toLowerCase();
        if (LoginSecurityManager.isAccountLocked(lockKey)) {
            long waitSeconds = LoginSecurityManager.getRemainingLockSeconds(lockKey);
            return LookupResult.fail(
                    "Bạn đã xác minh sai quá 5 lần liên tiếp. Vui lòng thử lại sau " + waitSeconds + " giây."
            );
        }

        NguoiDung user = cleanId.contains("@")
                ? userDAO.findByEmail(cleanId)
                : userDAO.findByUsername(cleanId);

        if (user == null || "Locked".equalsIgnoreCase(user.getTrangThai()) || !matchesIdentity(user, phone, verifySecret)) {
            LoginSecurityManager.recordLoginFailure(lockKey);
            return LookupResult.fail(GENERIC_ERROR_MESSAGE);
        }

        ThongBao unreadResetNotif = thongBaoDAO.getLatestUnreadPasswordResetNotification(user.getMaNguoiDung());
        if (unreadResetNotif == null) {
            LoginSecurityManager.recordLoginFailure(lockKey);
            return LookupResult.fail(GENERIC_ERROR_MESSAGE);
        }

        LoginSecurityManager.recordLoginSuccess(lockKey);

        // Đánh dấu đã đọc sau khi chủ tài khoản xác minh hợp lệ để tránh người khác tra cứu lại công khai
        thongBaoDAO.markAsRead(unreadResetNotif.getMaThongBao(), user.getMaNguoiDung());

        String tempPassword = extractTemporaryPassword(unreadResetNotif.getNoiDung());
        String token = resetTokenGenerator.apply(user.getEmail());

        return LookupResult.ok(unreadResetNotif, tempPassword, user.getEmail(), token);
    }

    private boolean matchesIdentity(NguoiDung user, String rawPhone, String rawSecret) {
        String storedPhone = user.getSoDienThoai() != null ? user.getSoDienThoai().trim() : "";
        if (storedPhone.isEmpty() || !storedPhone.equals(rawPhone.trim())) {
            return false;
        }

        String cleanSecret = rawSecret.trim();
        String storedCccd = user.getCccd() != null ? user.getCccd().trim() : "";
        if (!storedCccd.isEmpty()) {
            return storedCccd.equals(cleanSecret);
        }

        // Fallback theo ngày sinh đối với tài khoản không khai báo CCCD khi đăng ký
        if (user.getNgaySinh() == null) {
            return false;
        }
        LocalDate expectedDob = user.getNgaySinh().toLocalDate();
        LocalDate parsedSecretDate = parseFlexibleDate(cleanSecret);
        return parsedSecretDate != null && expectedDob.equals(parsedSecretDate);
    }

    private static LocalDate parseFlexibleDate(String input) {
        String[] patterns = {"yyyy-MM-dd", "dd/MM/yyyy", "dd-MM-yyyy"};
        for (String pattern : patterns) {
            try {
                return LocalDate.parse(input, DateTimeFormatter.ofPattern(pattern));
            } catch (DateTimeParseException ignored) {
            }
        }
        return null;
    }

    public static String extractTemporaryPassword(String content) {
        if (content == null || content.isEmpty()) {
            return null;
        }
        Matcher matcher = TEMP_PW_PATTERN.matcher(content);
        if (matcher.find()) {
            String candidate = matcher.group(1).trim();
            return candidate.isEmpty() ? null : candidate;
        }
        return null;
    }
}
