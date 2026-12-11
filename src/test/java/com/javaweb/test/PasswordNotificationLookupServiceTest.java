package com.javaweb.test;

import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import com.javaweb.service.PasswordNotificationLookupService;
import com.javaweb.service.PasswordNotificationLookupService.LookupResult;
import com.javaweb.utils.LoginSecurityManager;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.nio.file.Files;
import java.nio.file.Path;
import java.sql.Date;
import java.util.concurrent.atomic.AtomicInteger;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Unit tests for offline 3-factor admin password-reset notification lookup (Cách 2).
 */
@DisplayName("PasswordNotificationLookupService Tests")
class PasswordNotificationLookupServiceTest {

    private static final class StubUserDAO extends UserDAO {
        private final NguoiDung fixture;

        private StubUserDAO(NguoiDung fixture) {
            this.fixture = fixture;
        }

        @Override
        public NguoiDung findByEmail(String email) {
            if (fixture != null && fixture.getEmail() != null && fixture.getEmail().equalsIgnoreCase(email)) {
                return fixture;
            }
            return null;
        }

        @Override
        public NguoiDung findByUsername(String username) {
            if (fixture != null && fixture.getUsername() != null && fixture.getUsername().equalsIgnoreCase(username)) {
                return fixture;
            }
            return null;
        }
    }

    private static final class StubThongBaoDAO extends ThongBaoDAO {
        private final ThongBao unreadNotification;
        private final AtomicInteger markAsReadCalls = new AtomicInteger();
        private int lastMarkedNotificationId = -1;
        private int lastMarkedUserId = -1;

        private StubThongBaoDAO(ThongBao unreadNotification) {
            this.unreadNotification = unreadNotification;
        }

        @Override
        public ThongBao getLatestUnreadPasswordResetNotification(int userId) {
            if (unreadNotification != null && unreadNotification.getMaNguoiDung() == userId && !unreadNotification.isDaDoc()) {
                return unreadNotification;
            }
            return null;
        }

        @Override
        public boolean markAsRead(int notificationId, int userId) {
            markAsReadCalls.incrementAndGet();
            lastMarkedNotificationId = notificationId;
            lastMarkedUserId = userId;
            if (unreadNotification != null && unreadNotification.getMaThongBao() == notificationId) {
                unreadNotification.setDaDoc(true);
            }
            return true;
        }
    }

    @BeforeEach
    void setUp() {
        LoginSecurityManager.resetForTesting();
    }

    @AfterEach
    void tearDown() {
        LoginSecurityManager.resetForTesting();
    }

    private static NguoiDung createActiveUser(String cccd, Date birthDate) {
        NguoiDung user = new NguoiDung();
        user.setMaNguoiDung(201);
        user.setEmail("member201@badminton.vn");
        user.setUsername("member201");
        user.setSoDienThoai("0914340309");
        user.setCccd(cccd);
        user.setNgaySinh(birthDate);
        user.setTrangThai("Active");
        return user;
    }

    private static ThongBao createUnreadResetNotification(int userId, String content) {
        ThongBao tb = new ThongBao();
        tb.setMaThongBao(88);
        tb.setMaNguoiDung(userId);
        tb.setTieuDe("Admin đã cấp lại mật khẩu mới");
        tb.setNoiDung(content);
        tb.setLoaiThongBao("SECURITY");
        tb.setLienKet("/change-password");
        tb.setDaDoc(false);
        return tb;
    }

    @Test
    @DisplayName("Should return temp password, reset token, and mark notification read when Email + Phone + CCCD match")
    void shouldReturnNotificationAndMarkReadWhenEmailPhoneAndCccdMatch() {
        // Arrange
        NguoiDung user = createActiveUser("048209002281", Date.valueOf("2000-08-20"));
        ThongBao notif = createUnreadResetNotification(
                201,
                "Quản trị viên đã đặt lại mật khẩu tài khoản của bạn. Mật khẩu mới: Abc@9876\nVui lòng đổi ngay."
        );
        StubThongBaoDAO thongBaoDAO = new StubThongBaoDAO(notif);
        PasswordNotificationLookupService service = new PasswordNotificationLookupService(
                new StubUserDAO(user),
                thongBaoDAO,
                email -> "tok-" + email
        );

        // Act
        LookupResult result = service.lookupAdminResetNotification("  member201@badminton.vn ", "0914340309", "048209002281");

        // Assert
        assertTrue(result.isSuccess());
        assertNull(result.getErrorMessage());
        assertEquals("Abc@9876", result.getTemporaryPassword());
        assertEquals("member201@badminton.vn", result.getAccountEmail());
        assertEquals("tok-member201@badminton.vn", result.getResetToken());
        assertNotNull(result.getNotification());
        assertEquals(1, thongBaoDAO.markAsReadCalls.get());
        assertEquals(88, thongBaoDAO.lastMarkedNotificationId);
        assertEquals(201, thongBaoDAO.lastMarkedUserId);
    }

    @Test
    @DisplayName("Should verify via Username + Phone + birth date (dd/MM/yyyy and yyyy-MM-dd) when CCCD is empty")
    void shouldVerifyViaUsernameAndBirthDateWhenCccdMissing() {
        // Arrange
        NguoiDung user = createActiveUser("", Date.valueOf("2000-08-20"));
        ThongBao notifDdMmYyyy = createUnreadResetNotification(
                201,
                "Mật khẩu mới ngẫu nhiên: Xyz#2026"
        );
        PasswordNotificationLookupService serviceDdMmYyyy = new PasswordNotificationLookupService(
                new StubUserDAO(user),
                new StubThongBaoDAO(notifDdMmYyyy),
                email -> "tok-1"
        );

        ThongBao notifIso = createUnreadResetNotification(
                201,
                "Mật khẩu mới: Qwe!4321"
        );
        PasswordNotificationLookupService serviceIso = new PasswordNotificationLookupService(
                new StubUserDAO(user),
                new StubThongBaoDAO(notifIso),
                email -> "tok-2"
        );

        // Act
        LookupResult ddMmResult = serviceDdMmYyyy.lookupAdminResetNotification("member201", "0914340309", "20/08/2000");
        LookupResult isoResult = serviceIso.lookupAdminResetNotification("member201", "0914340309", "2000-08-20");

        // Assert
        assertTrue(ddMmResult.isSuccess());
        assertEquals("Xyz#2026", ddMmResult.getTemporaryPassword());
        assertTrue(isoResult.isSuccess());
        assertEquals("Qwe!4321", isoResult.getTemporaryPassword());
    }

    @Test
    @DisplayName("Should fail with generic error when phone or secret mismatches without marking notification read")
    void shouldRejectWrongPhoneOrSecretWithoutMarkingRead() {
        // Arrange
        NguoiDung user = createActiveUser("048209002281", Date.valueOf("2000-08-20"));
        ThongBao notif = createUnreadResetNotification(201, "Mật khẩu mới: Abc@9876");
        StubThongBaoDAO thongBaoDAO = new StubThongBaoDAO(notif);
        PasswordNotificationLookupService service = new PasswordNotificationLookupService(
                new StubUserDAO(user),
                thongBaoDAO,
                email -> "tok"
        );

        // Act
        LookupResult wrongPhone = service.lookupAdminResetNotification("member201@badminton.vn", "0999999999", "048209002281");
        LookupResult wrongCccd = service.lookupAdminResetNotification("member201@badminton.vn", "0914340309", "000000000000");

        // Assert
        assertFalse(wrongPhone.isSuccess());
        assertTrue(wrongPhone.getErrorMessage().contains("chưa chính xác"));
        assertFalse(wrongCccd.isSuccess());
        assertTrue(wrongCccd.getErrorMessage().contains("chưa chính xác"));
        assertEquals(0, thongBaoDAO.markAsReadCalls.get());
        assertFalse(notif.isDaDoc());
    }

    @Test
    @DisplayName("Should lock pwlookup key for brute-force protection after 5 failed attempts")
    void shouldLockLookupAfterFiveConsecutiveFailures() {
        // Arrange
        NguoiDung user = createActiveUser("048209002281", Date.valueOf("2000-08-20"));
        ThongBao notif = createUnreadResetNotification(201, "Mật khẩu mới: Abc@9876");
        StubThongBaoDAO thongBaoDAO = new StubThongBaoDAO(notif);
        PasswordNotificationLookupService service = new PasswordNotificationLookupService(
                new StubUserDAO(user),
                thongBaoDAO,
                email -> "tok"
        );

        // Act: 5 failed attempts
        for (int i = 0; i < 5; i++) {
            LookupResult attempt = service.lookupAdminResetNotification("member201@badminton.vn", "0914340309", "wrong-" + i);
            assertFalse(attempt.isSuccess());
        }
        LookupResult sixthAttemptEvenWithValidSecret = service.lookupAdminResetNotification(
                "member201@badminton.vn", "0914340309", "048209002281"
        );

        // Assert
        assertFalse(sixthAttemptEvenWithValidSecret.isSuccess());
        assertTrue(sixthAttemptEvenWithValidSecret.getErrorMessage().contains("5 lần liên tiếp"));
        assertTrue(LoginSecurityManager.isAccountLocked("pwlookup:member201@badminton.vn"));
        assertTrue(LoginSecurityManager.getRemainingLockSeconds("pwlookup:member201@badminton.vn") > 0);
        assertEquals(0, thongBaoDAO.markAsReadCalls.get());
    }

    @Test
    @DisplayName("Should reject Locked account even when all 3 verification factors match")
    void shouldRejectLockedAccountStatus() {
        // Arrange
        NguoiDung lockedUser = createActiveUser("048209002281", Date.valueOf("2000-08-20"));
        lockedUser.setTrangThai("Locked");
        StubThongBaoDAO thongBaoDAO = new StubThongBaoDAO(createUnreadResetNotification(201, "Mật khẩu mới: Abc@9876"));
        PasswordNotificationLookupService service = new PasswordNotificationLookupService(
                new StubUserDAO(lockedUser),
                thongBaoDAO,
                email -> "tok"
        );

        // Act
        LookupResult result = service.lookupAdminResetNotification("member201@badminton.vn", "0914340309", "048209002281");

        // Assert
        assertFalse(result.isSuccess());
        assertEquals(0, thongBaoDAO.markAsReadCalls.get());
    }

    @Test
    @DisplayName("Should fail cleanly when verified account has no unread password-reset notification or missing inputs")
    void shouldFailWhenNoUnreadNotificationOrMissingInputs() {
        // Arrange
        NguoiDung user = createActiveUser("048209002281", Date.valueOf("2000-08-20"));
        PasswordNotificationLookupService service = new PasswordNotificationLookupService(
                new StubUserDAO(user),
                new StubThongBaoDAO(null),
                email -> "tok"
        );

        // Act
        LookupResult blankInput = service.lookupAdminResetNotification(" ", "0914340309", "048209002281");
        LookupResult noUnread = service.lookupAdminResetNotification("member201@badminton.vn", "0914340309", "048209002281");

        // Assert
        assertFalse(blankInput.isSuccess());
        assertTrue(blankInput.getErrorMessage().contains("Vui lòng nhập đầy đủ"));
        assertFalse(noUnread.isSuccess());
        assertFalse(noUnread.getErrorMessage().contains("Đã xác minh đúng danh tính"));
        assertTrue(noUnread.getErrorMessage().contains("chưa có thông báo cấp lại mật khẩu mới"));
    }

    @Test
    @DisplayName("Should wire admin-notification lookup tab across ForgotPasswordServlet and V1/V2 JSP views")
    void shouldExposeAdminNotificationLookupRoutesInServletAndV1V2Jsps() throws Exception {
        // Arrange
        String servlet = Files.readString(Path.of("src/main/java/com/javaweb/servlet/ForgotPasswordServlet.java"));
        String loginV1 = Files.readString(Path.of("src/main/webapp/views/client/login_v1.jsp"));
        String loginV2 = Files.readString(Path.of("src/main/webapp/views/client/login_v2.jsp"));
        String forgotV1 = Files.readString(Path.of("src/main/webapp/views/client/forgot_password_v1.jsp"));
        String forgotV2 = Files.readString(Path.of("src/main/webapp/views/client/forgot_password_v2.jsp"));

        // Assert Servlet routing and SEC-07 guard
        assertTrue(servlet.contains("admin-notification"));
        assertTrue(servlet.contains("lookupAdminReset"));
        assertFalse(servlet.contains("resetUrl}"));
        assertFalse(servlet.contains("token}"));

        // Assert V1 & V2 Login entry links
        assertTrue(loginV1.contains("tab=admin-notification"));
        assertTrue(loginV2.contains("tab=admin-notification"));

        // Assert V1 & V2 Forgot Password 3-factor UI and copyable password box
        for (String jsp : new String[]{forgotV1, forgotV2}) {
            assertTrue(jsp.contains("lookupAdminReset"));
            assertTrue(jsp.contains("recoveredTempPw"));
            assertTrue(jsp.contains("identifier"));
            assertTrue(jsp.contains("verifySecret"));
            assertTrue(jsp.contains("name=\"phone\""));
        }
    }
}
