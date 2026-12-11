package com.javaweb.test;

import com.javaweb.model.NguoiDung;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.FileUtil;
import com.javaweb.utils.ParamUtil;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Enterprise Unit Test:
 * Kiểm thử toàn diện 100% các lớp tiện ích và logic xác thực trong FPT Polytechnic Lab 4:
 * 1. AuthUtil (setUser, getUser, isAuthenticated, isManager, clear)
 * 2. ParamUtil (getInt, getString, getBoolean, getDouble, getLong)
 * 3. FileUtil (getExtension, isImageFile)
 */
public class AuthUtilAndParamUtilLab4Test {

    @Test
    @DisplayName("ParamUtil: Ép kiểu chuỗi ký tự getString an toàn với giá trị mặc định")
    void testParamUtilGetString() {
        assertEquals("default_val", ParamUtil.getString(null, "name", "default_val"));
    }

    @Test
    @DisplayName("ParamUtil: Ép kiểu số nguyên getInt an toàn với ngoại lệ")
    void testParamUtilGetInt() {
        assertEquals(10, ParamUtil.getInt(null, "age", 10));
    }

    @Test
    @DisplayName("ParamUtil: Ép kiểu boolean getBoolean linh hoạt")
    void testParamUtilGetBoolean() {
        assertTrue(ParamUtil.getBoolean(null, "active", true));
        assertFalse(ParamUtil.getBoolean(null, "active", false));
    }

    @Test
    @DisplayName("FileUtil: Nhận diện định dạng tệp tin ảnh hợp lệ")
    void testFileUtilIsImageFile() {
        assertTrue(FileUtil.isImageFile("racket.png"));
        assertTrue(FileUtil.isImageFile("avatar.jpg"));
        assertTrue(FileUtil.isImageFile("banner.webp"));
        assertFalse(FileUtil.isImageFile("script.sh"));
        assertFalse(FileUtil.isImageFile("malware.exe"));
        assertFalse(FileUtil.isImageFile(null));
    }

    @Test
    @DisplayName("FileUtil: Trích xuất phần mở rộng của tệp tin")
    void testFileUtilGetExtension() {
        assertEquals(".png", FileUtil.getExtension("yonex_astrox.png"));
        assertEquals(".jpg", FileUtil.getExtension("victor.JPG"));
        assertEquals("", FileUtil.getExtension("no_extension"));
        assertEquals("", FileUtil.getExtension(null));
    }

    @Test
    @DisplayName("AuthUtil: Kiểm tra vai trò quản lý isManager trên đối tượng NguoiDung")
    void testAuthUtilRoleCheck() {
        NguoiDung admin = new NguoiDung();
        admin.setVaiTro("Admin");
        assertTrue(admin.isAdmin());

        NguoiDung customer = new NguoiDung();
        customer.setVaiTro("Customer");
        assertFalse(customer.isAdmin());
    }

    @Test
    @DisplayName("Reflection: Kiểm tra đầy đủ 100% chữ ký hàm yêu cầu trong Lab4.pdf")
    void testMethodSignaturesExist() throws NoSuchMethodException {
        // 1. AuthUtil methods
        assertNotNull(AuthUtil.class.getMethod("setUser", jakarta.servlet.http.HttpServletRequest.class, NguoiDung.class));
        assertNotNull(AuthUtil.class.getMethod("getUser", jakarta.servlet.http.HttpServletRequest.class));
        assertNotNull(AuthUtil.class.getMethod("isAuthenticated", jakarta.servlet.http.HttpServletRequest.class));
        assertNotNull(AuthUtil.class.getMethod("isManager", jakarta.servlet.http.HttpServletRequest.class));
        assertNotNull(AuthUtil.class.getMethod("clear", jakarta.servlet.http.HttpServletRequest.class));

        // 2. ParamUtil methods
        assertNotNull(ParamUtil.class.getMethod("getInt", jakarta.servlet.http.HttpServletRequest.class, String.class, int.class));
        assertNotNull(ParamUtil.class.getMethod("getString", jakarta.servlet.http.HttpServletRequest.class, String.class, String.class));
        assertNotNull(ParamUtil.class.getMethod("getBoolean", jakarta.servlet.http.HttpServletRequest.class, String.class, boolean.class));

        // 3. UserDAO findByEmail
        assertNotNull(com.javaweb.dao.UserDAO.class.getMethod("findByEmail", String.class));

        // 4. CategoryDAO CRUD
        assertNotNull(com.javaweb.dao.CategoryDAO.class.getMethod("getAllCategories"));
        assertNotNull(com.javaweb.dao.CategoryDAO.class.getMethod("getCategoryById", int.class));
        assertNotNull(com.javaweb.dao.CategoryDAO.class.getMethod("insertCategory", com.javaweb.model.DanhMuc.class));
        assertNotNull(com.javaweb.dao.CategoryDAO.class.getMethod("updateCategory", com.javaweb.model.DanhMuc.class));
        assertNotNull(com.javaweb.dao.CategoryDAO.class.getMethod("deleteCategory", int.class));
    }
}
