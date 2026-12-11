package com.javaweb.test;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.nio.file.Files;
import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Security regression tests ensuring plaintext/reversible password vaults are removed,
 * /admin/users shows only PBKDF2 status badges, and one-time reset flashes are never sent in URL query params.
 */
@DisplayName("Admin User Password Security Regression Tests")
class AdminPasswordSyncServiceTest {

    @Test
    @DisplayName("Should completely eliminate AdminPasswordSyncService, UserPasswordReferenceDAO, and plaintext ?tempPw= URLs")
    void shouldEliminateReversiblePasswordVaultAndUrlTempPw() throws Exception {
        // Arrange
        Path refDao = Path.of("src/main/java/com/javaweb/dao/UserPasswordReferenceDAO.java");
        Path syncSvc = Path.of("src/main/java/com/javaweb/service/AdminPasswordSyncService.java");
        String adminServlet = Files.readString(Path.of("src/main/java/com/javaweb/servlet/AdminUserServlet.java"));
        String userDao = Files.readString(Path.of("src/main/java/com/javaweb/dao/UserDAO.java"));
        String jspV1 = Files.readString(Path.of("src/main/webapp/views/admin/manage_user_v1.jsp"));
        String jspV2 = Files.readString(Path.of("src/main/webapp/views/admin/manage_user_v2.jsp"));

        // Assert removed vulnerable artifacts
        assertFalse(Files.exists(refDao), "UserPasswordReferenceDAO must be deleted");
        assertFalse(Files.exists(syncSvc), "AdminPasswordSyncService must be deleted");

        // Assert servlet and DAO do not reference plaintext vault or leak tempPw in URL
        assertFalse(adminServlet.contains("AdminPasswordSyncService"));
        assertFalse(adminServlet.contains("userPasswordDisplayMap"));
        assertFalse(adminServlet.contains("&tempPw="), "Random reset password must use session flash instead of URL query param");
        assertTrue(adminServlet.contains("tempResetPasswordFlash"));

        assertFalse(userDao.contains("UserPasswordReferenceDAO"));
        assertFalse(userDao.contains("recordPasswordReferenceSafely"));
        assertFalse(userDao.contains("findByIdForPasswordSync"));
        assertFalse(userDao.contains(": \"123456\""), "insertUserByAdmin must generate a random password, not '123456'");

        // Assert V1 & V2 JSP display PBKDF2 indicator only, without data-pw or URL param.tempPw
        for (String jsp : new String[] { jspV1, jspV2 }) {
            assertTrue(jsp.contains("PBKDF2"), "Admin user table should keep PBKDF2 security indicator");
            assertTrue(jsp.contains("tempResetPasswordFlash"));
            assertTrue(jsp.contains("<c:remove var=\"tempResetPasswordFlash\""), "Session flash must clear immediately after display");
            assertFalse(jsp.contains("param.tempPw"), "JSP must not read plaintext password from URL query string");
            assertFalse(jsp.contains("userPasswordDisplayMap"));
            assertFalse(jsp.contains("data-pw="));
            assertFalse(jsp.contains("toggleUserPassword"));
            assertFalse(jsp.contains("toggleModalUserPw"));
            assertFalse(jsp.contains("Datnguyen2009@"));
            assertFalse(jsp.contains("u.matKhau"));
        }
    }
}
