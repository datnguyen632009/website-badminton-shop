package com.javaweb.test.selenium;

/**
 * Lớp tập trung dữ liệu kiểm thử (TestData) cho toàn bộ bộ test Selenium BadmintonShop.
 * Giúp tách riêng dữ liệu đầu vào khỏi mã nguồn kiểm thử để dễ bảo trì và tái sử dụng.
 */
public final class TestData {

    private TestData() {
    }

    // Địa chỉ hệ thống đang chạy trên Apache Tomcat
    public static final String BASE_URL = System.getProperty("app.baseUrl", "http://localhost:8080/badmintonshop.vn");
    public static final String LOGIN_URL = BASE_URL + "/login";
    public static final String REGISTER_URL = BASE_URL + "/register";
    public static final String ADMIN_PRODUCTS_URL = BASE_URL + "/admin/products";
    public static final String LOGOUT_URL = BASE_URL + "/logout";

    // Tài khoản hợp lệ dùng kiểm thử Đăng nhập & Phân quyền
    public static final String ADMIN_EMAIL = "admin@badminton.com";
    public static final String ADMIN_PASS = "admin123";
    public static final String CUSTOMER_EMAIL = "datnguyen632009@gmail.com";
    public static final String CUSTOMER_PASS = "Datnguyen2009@";

    // Dữ liệu địa chỉ chuẩn tại Đà Nẵng dùng khi kiểm thử Đăng ký
    public static final String REG_PROVINCE = "Đà Nẵng";
    public static final String REG_DISTRICT = "Thanh Khê";
    public static final String REG_WARD = "Phường Thanh Khê";
    public static final String REG_STREET = "137 Nguyễn Thị Thập";

    // Dữ liệu sản phẩm dùng cho chuỗi kiểm thử CRUD Admin
    public static final String CREATED_PRODUCT_NAME = "Vợt Cầu Lông Yonex Astrox 100ZZ Selenium Test";
    public static final String SEARCH_KEYWORD = "Astrox+100ZZ+Selenium";
    public static final String INITIAL_PRICE = "4250000";
    public static final String INITIAL_STOCK = "15";
    public static final String UPDATED_PRICE = "4590000";
    public static final String UPDATED_STOCK = "20";
    public static final String INVALID_NEGATIVE_PRICE = "-50000";
}

