# BÁO CÁO THỰC HÀNH LAB 1 - DỰ ÁN JAVA 1 (JAV102)
**ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)**

| Thông tin | Chi tiết |
| :--- | :--- |
| **Môn học:** | Dự án Java 1 (Java Servlet, JSP, MVC, SQL Server) |
| **Mã môn Học :** | JAV102 - Học kỳ Fall |
| **Tác nhân phân tích:** | Khách vãng lai (Guest), Khách hàng (Customer), Quản trị viên (Admin) |
| **Kiến trúc hệ thống:** | Mô hình 3 tầng (3-Tier) - Web Server Tomcat 10.1+ - SQL Server 2022 Database |

### DANH SÁCH THÀNH VIÊN NHÓM 6 THỰC HIỆN:

| STT | Chức vụ | MSSV | Họ Và Tên |
| :---: | :---: | :---: | :--- |
| **1** | **Nhóm Trưởng** | **TD 01666** | **Nguyễn Tiến Đạt** |
| **2** | Thành Viên | TD 01725 | Nguyễn Tấn Hưng |
| **3** | Thành Viên | TD 01722 | Nguyễn Văn Phong |

---

## BÀI 1 (2 ĐIỂM): DANH SÁCH PHẠM VI CHỨC NĂNG CỦA DỰ ÁN (FUNCTIONAL REQUIREMENTS)

Dựa trên đề xuất yêu cầu khách hàng thực tế và mã nguồn **65 Java Servlets** (62 Servlet trong `com.javaweb.servlet` gồm 22 Admin Servlets hoạt động + 5 Servlet chuyển hướng đã tinh gọn + 35 Servlet vận hành/khách hàng/kỹ thuật, cộng 3 Controller Servlet trong `com.javaweb.controller`) của hệ thống Website Bán Vợt Cầu Lông Badminton Shop, toàn bộ phạm vi yêu cầu chức năng (Functional Requirements - FR) được chuẩn hóa theo 3 nhóm tác nhân chính (`Guest`, `Customer`, `Admin` kiêm vận hành `/technician`):

### 1.1. Phân hệ chức năng dành cho Khách vãng lai (Guest)
* **FR1.1 - Khám phá, Lọc & So sánh Sản phẩm (`UC03`):** Cho phép xem trang chủ/banner/flash sale, lọc theo danh mục & 5 thương hiệu (Yonex, Victor, Li-Ning, Mizuno, Apacs), mức giá min-max, độ cứng, điểm cân bằng, tìm kiếm tức thì và so sánh tối đa 4 mẫu vợt song song (`/compare`), hỗ trợ chuyển giao diện V1/V2 (`/switch-version`).
* **FR1.2 - Tin tức, Chính sách, Liên hệ & Trợ lý AI (`UC05`):** Xem bài viết tin tức cầu lông (`/news`), chính sách bảo hành & hướng dẫn kỹ thuật (`/info/*`), gửi form liên hệ hỗ trợ (`/contact`), đăng ký bản tin nhận mã `SMASH10` (`/newsletter`) và hỏi đáp trợ lý AI 24/7 (`/api/ai-copilot`, Rate Limit 30 req/60s).
* **FR1.3 - Tra cứu Bảo hành mã Laser trên Vợt (`UC04`):** Nhập mã khắc Laser trên vợt hoặc mã đơn tại `/warranty/lookup` để tra cứu nguồn gốc đại lý ủy quyền và thời hạn bảo hành điện tử 12 tháng mà không cần đăng nhập (ẩn PII chủ sở hữu nếu chưa đăng nhập).
* **FR1.4 - Đăng ký & Xác thực Tài khoản (`UC01`, `UC02`, `UC12`):** Tạo tài khoản mới (`/register`) với kiểm thực tuổi `>= 18 tuổi`, email hợp lệ, tự đồng bộ Mã số thuế từ CCCD, địa chỉ 34 tỉnh/3.321 xã, băm mật khẩu bằng **PBKDF2WithHmacSHA256** (210.000 vòng + Salt 16 byte); đăng nhập/đăng xuất (`/login`, `/auth/*`, `/logout`) và quên/đặt lại mật khẩu (`/forgot-password`, `/reset-password`).

### 1.2. Phân hệ chức năng dành cho Khách hàng Thành viên (Customer)
* **FR2.1 - Quản lý Giỏ hàng & Đặt hàng Trực tuyến (`UC06`):** Thêm sản phẩm vào giỏ hàng (`/cart`, `/cart/reorder`), đặt hàng trực tuyến (`/checkout`) qua ACID Transaction chống âm kho (`OrderDAO.placeOrder`) kèm Idempotency Token, áp dụng Mã giảm giá / Flash Sale (`MA_GIAM_GIA`), chọn thanh toán COD hoặc VietQR.
* **FR2.2 - Đặt lịch Dịch vụ Căng cước Vợt theo kg/lbs (`UC07`):** Chọn thông số căng vợt chuyên sâu (`/stringing/booking`): loại dây cước (Yonex BG65, BG80, BG66 Ultimax...), lực căng quy đổi `kg / lbs`, kiểu đan (2 nút / 4 nút) và theo dõi tiến độ máy đan thời gian thực.
* **FR2.3 - Gửi Yêu cầu Bảo hành & Đánh giá Sản phẩm (`UC08`):** Gửi hồ sơ yêu cầu giám định bảo hành khung vợt (`/warranty/claim`); chấm 1–5 sao và viết đánh giá thực tế cho sản phẩm đã mua (`/review`, kiểm soát điều kiện đã mua & lọc Stored XSS).
* **FR2.4 - Theo dõi Đơn hàng, Tra cứu & Xuất Hóa đơn Word (`UC09`):** Theo dõi lịch sử & chi tiết đơn hàng (`/order-history`, `/order-detail`), tự hủy đơn chờ xác nhận (hoàn tồn kho/mã giảm giá), tra cứu hóa đơn VAT & MST chống IDOR (`/invoice/lookup`, `/order/invoice`) và tải hóa đơn Microsoft Word `.DOCX` chuẩn OpenXML (`DocxInvoiceService`).
* **FR2.5 - Quản lý Hồ sơ, Đổi Mật khẩu, Công nợ VietQR & Thông báo (`UC10`):** Cập nhật hồ sơ `/profile/{username}`, đổi mật khẩu (`/change-password`), xem bảng tổng quan `/customer/dashboard`, thanh toán công nợ đơn hàng/đan vợt qua mã QR VietQR tại `/customer/debt`, xem lịch sử giao dịch (`/payment-history`) và hộp thư thông báo chuông (`/notifications`).
* **FR2.6 - Quản lý Danh sách Sản phẩm Yêu thích (`UC11`):** Lưu và quản lý danh mục vợt yêu thích của cá nhân tại `/wishlist` và `/wishlists`.

### 1.3. Phân hệ chức năng dành cho Quản trị viên (Admin - kiêm Kỹ thuật viên `/technician`)
* **FR3.1 - Quản lý Danh mục, Sản phẩm & Tồn kho (`UC13`, `UC14`, `UC15`):** Thêm/sửa/ẩn danh mục (`AdminCategoryServlet`), quản lý 100 mẫu vợt & thông số kỹ thuật vợt kèm đa ảnh Atomic / Soft Delete (`AdminProductServlet`), theo dõi cảnh báo tồn kho thấp & cập nhật nhanh số lượng tồn (`AdminInventoryServlet`; các tuyến nhập kho NCC & nhà cung cấp cũ đã tinh gọn).
* **FR3.2 - Quản lý Đơn hàng, Duyệt Thanh toán VietQR & Hóa đơn VAT (`UC16`, `UC17`):** Điều phối đơn hàng theo State Machine (`AdminOrderServlet`), đối soát duyệt thanh toán chuyển khoản VietQR (`AdminPaymentServlet`), quản lý & phát hành hóa đơn điện tử VAT/Word (`AdminInvoiceServlet`).
* **FR3.3 - Quản lý Tài khoản & Phân quyền Người dùng (`UC18`):** Quản lý tài khoản theo 2 vai trò chuẩn hóa (`Admin`, `Customer` theo `CHECK VaiTro IN ('Admin', 'Customer')` — Admin đồng thời vận hành `/technician`), cấp/đặt lại mật khẩu đồng bộ và khóa/mở khóa tài khoản (`AdminUserServlet`).
* **FR3.4 - Tiếp nhận, Thẩm định Bảo hành & Tiến độ Căng cước (`UC19`, `UC20`):** Xử lý khiếu nại bảo hành mã Laser vợt (`AdminWarrantyServlet`) và vận hành Bàn làm việc Kỹ thuật `/technician` (`TechnicianServlet`, `AdminStringingServlet`) cập nhật lực căng thực đạt (kg/lbs), tiến độ `TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH` và gửi thông báo hai chiều.
* **FR3.5 - Quản lý Hồ sơ Khách hàng, Điểm thưởng, Khuyến mãi, Banner, Tin tức & Liên hệ (`UC21`, `UC22`, `UC23`):** Tra cứu hồ sơ khách hàng (`AdminCustomer360Servlet` — chỉ đọc, không cấp hạn mức nợ), quản lý điểm thưởng thành viên (`AdminRewardServlet`) và thống kê Yêu thích (`AdminWishlistServlet`); quản lý Mã giảm giá/Flash Sale (`AdminDiscountServlet`), Banner (`AdminBannerServlet`), Tin tức (`AdminNewsServlet`), kiểm duyệt Đánh giá (`AdminReviewServlet`) và xử lý Liên hệ khách hàng (`AdminContactServlet`).
* **FR3.6 - Thống kê Doanh thu - Lợi nhuận, Xuất Báo cáo CSV & Nhật ký Hệ thống (`UC24`):** Theo dõi KPI tổng quan tại `/admin/dashboard` (`AdminDashboardServlet`; đã bãi bỏ `/admin/cockpit`, `/admin/shifts`, `/admin/system-config`), phân tích doanh thu - giá vốn COGS - lãi gộp (`AdminFinancialPnlServlet`), xuất báo cáo CSV (`AdminExportServlet`) và theo dõi nhật ký hệ thống `LOG_HE_THONG` (`AdminAuditLogServlet`).

---

## BÀI 2 (2 ĐIỂM): MÔ HÌNH KIẾN TRÚC TRIỂN KHAI DỰ ÁN 3 TẦNG (3-TIER ARCHITECTURE)

Hệ thống Website Bán Vợt Cầu Lông Badminton Shop được thiết kế và triển khai tuân thủ mô hình kiến trúc chuẩn 3 tầng (3-Tier Enterprise Architecture), phân tách độc lập giữa tầng giao diện, tầng xử lý nghiệp vụ và tầng lưu trữ dữ liệu.

![mo_hinh_trien_khai_3_tier.png](file:///d:/website%20badminton/docs/LAB1/mo_hinh_trien_khai_3_tier.png)
<p align="center"><b>Hình 2.1: mo_hinh_trien_khai_3_tier.png - Mô hình Kiến trúc Triển khai Dự án 3 Tầng (Client - Web Server Tomcat - SQL Server)</b></p>

### Chi tiết các tầng trong mô hình triển khai toàn bộ 100% hệ thống:

1. **Tầng 1 - Presentation Tier (Client Tier):**
   * **Môi trường & Thiết bị:** Người dùng truy cập thông qua các trình duyệt web hiện đại (Google Chrome, Microsoft Edge, Firefox, Safari) trên PC, Laptop hoặc Smartphone.
   * **Công nghệ sử dụng:** HTML5 Semantic, CSS3 Modular, Bootstrap 5 Framework, FontAwesome Icons, Vanilla JavaScript (ES6) (`cart-manager.js`, `app-error.js`, `vietnam-address.js`) cùng **143 tệp giao diện `.jsp`** hỗ trợ chuyển đổi linh hoạt giữa giao diện V1 và V2.
   * **Cơ chế tương tác:** Giao diện phản hồi Responsive, sử dụng AJAX Fetch API gửi nhận JSON (UTF-8) không cần tải lại toàn bộ trang (tìm kiếm tức thì, cập nhật giỏ hàng, tra cứu bảo hành, chat AI Copilot).

2. **Tầng 2 - Application / Business Logic Tier (Web Server):**
   * **Máy chủ ứng dụng (Web Container):** Apache Tomcat 10.1+ vận hành trên nền tảng **Java 21 (JDK 21)**.
   * **Kiến trúc phần mềm:** Mô hình MVC nhiều lớp (`Filter -> Servlet Controller -> Service -> DAO -> Model`, tổng **171 tệp Java** trong `src/main/java`).
   * **Chuỗi bộ lọc an ninh (10 tệp trong `com.javaweb.filter`: 9 WebFilter + `XSSRequestWrapper`):** `EncodingFilter`, `Utf8Filter`, `SecurityFilter`, `CSRFFilter`, `XSSFilter`, `RateLimitFilter`, `AuthFilter`, `RequestTracingFilter`, `VersionRoutingFilter`.
   * **Bộ điều khiển (Controllers):** **65 Java Servlets** (62 Servlet trong `servlet/` gồm 22 Admin Servlets hoạt động + 5 Servlet chuyển hướng đã tinh gọn + 35 Servlet vận hành/khách hàng, cộng 3 Controller Servlet trong `controller/`), gọi **16 lớp Service** và điều hướng JSP qua `ViewResolver`.
   * **Tầng trình diễn (View Engine):** Jakarta Server Pages (JSP 3.1.0) kết hợp JSTL 3.0.1 để kết xuất HTML động; `DocxInvoiceService` xuất hóa đơn `.DOCX` chuẩn OpenXML.
   * **Cơ chế bảo mật dữ liệu:** `PasswordUtil` băm mật khẩu chuẩn **PBKDF2WithHmacSHA256** (210.000 iterations, Salt 16 byte); `LoginSecurityManager` khóa tạm thời khi đăng nhập sai nhiều lần liên tiếp.

3. **Tầng 3 - Data Tier (Database Server):**
   * **Hệ quản trị cơ sở dữ liệu:** **Microsoft SQL Server 2022** (CSDL `BadmintonShopDB`, cổng mặc định 51173, driver `mssql-jdbc 13.4.0.jre11`).
   * **Cấu trúc lưu trữ:** **33 bảng vật lý** chuẩn hóa 3NF, **22 chỉ mục Non-Clustered Index**, 2 Triggers, 2 Views và 2 Stored Procedures ràng buộc toàn vẹn khóa chính/khóa ngoại.
   * **Tầng truy cập dữ liệu (DAO Pattern):** **24 lớp DAO** thực thi câu lệnh T-SQL an toàn qua `PreparedStatement` (ngăn chặn SQL Injection) và giao dịch ACID Transaction.
   * **Quản lý kết nối (Connection Pooling):** `DBConnectionPoolListener` + **HikariCP 5.1.0** tự động quản lý, tái sử dụng kết nối DB và giải phóng sạch tài nguyên khi tắt Tomcat.

---

## BÀI 3 (2 ĐIỂM): SƠ ĐỒ USE CASE CHO TỔNG QUÁT HỆ THỐNG VÀ TÁC NHÂN KHÁCH VÃNG LAI (GUEST)

### 3.1. Danh sách Use Case Tổng quát Toàn Hệ thống (24 Use Cases)
Hệ thống chuẩn hóa **24 Use Case (`UC01`–`UC24`)** tuân thủ **UML 2.5 Specification**, phân bổ thành hai cánh rõ ràng với trục xác thực trung tâm `UC02`, tích hợp đầy đủ các quan hệ **`<<include>>`** (`UC06..UC11 ..> UC02`, `UC16 ..> UC17`) và **`<<extend>>`** (`UC01 ..> UC02`, `UC12 ..> UC02`, `UC08 ..> UC09`):
* **Trục xác thực trung tâm:** `UC02: Đăng nhập, đăng xuất & xác thực hệ thống` (nối trực tiếp từ `Guest` & `Admin`), `UC12: Quên mật khẩu & cấp mật khẩu mới` (`UC12 ..> UC02 : <<extend>>`).
* **Khách vãng lai (`Guest`, kế thừa sang `Customer` qua `Customer --|> Guest`):** `UC01: Đăng ký tài khoản mới (>= 18 tuổi)` (`<<extend>> UC02`), `UC03: Tìm kiếm, lọc, xem và so sánh sản phẩm`, `UC04: Tra cứu bảo hành mã Laser trên vợt`, `UC05: Xem tin tức, chính sách, liên hệ & Trợ lý AI`.
* **Khách hàng (`Customer`, đều có `<<include>> UC02`):** `UC06: Quản lý giỏ hàng và đặt hàng trực tuyến`, `UC07: Đặt lịch dịch vụ căng cước vợt (theo kg/lbs)`, `UC08: Gửi yêu cầu bảo hành và đánh giá sản phẩm` (`<<extend>> UC09`), `UC09: Theo dõi đơn hàng, tra cứu & xuất hóa đơn Word`, `UC10: Quản lý hồ sơ, đổi mật khẩu, công nợ VietQR & thông báo`, `UC11: Quản lý danh sách sản phẩm yêu thích`.
* **Quản trị viên (`Admin` - kiêm Kỹ thuật `/technician`):** 12 Use Case quản trị vận hành thực tế từ `UC13` đến `UC24` (trong đó `UC16 ..> UC17 : <<include>>` phát hành hóa đơn VAT tự động khi duyệt thanh toán VietQR).

![so_do_usecase_render.png](file:///d:/website%20badminton/docs/LAB1/so_do_usecase_render.png)
<p align="center"><b>Hình 3.1: so_do_usecase_render.png - Sơ đồ Use Case Tổng quát Toàn Hệ thống Badminton Shop (Chuẩn 24 Use Cases UML 2.5)</b></p>

### 3.2. Sơ đồ Use Case phân rã cho tác nhân Khách vãng lai (Guest) - Đăng ký tài khoản
Khi Khách vãng lai thực hiện đăng ký tài khoản thành viên mới (`/register`), hệ thống tự động kích hoạt chuỗi 4 Use Case thành phần thông qua quan hệ bắt buộc `«include»`:
1. `Nhập thông tin cá nhân (Họ tên, SĐT, Email)`: Thu thập dữ liệu cơ bản kèm CCCD/MST và địa chỉ 34 tỉnh/thành.
2. `Xác thực PBKDF2, Tuổi >=18 & Email`: Đảm bảo đủ `>= 18 tuổi`, email đúng chuẩn Regex, SĐT/email chưa tồn tại và băm mật khẩu bằng **PBKDF2WithHmacSHA256 + Salt**.
3. `Kích hoạt & Phân quyền Customer`: Gán vai trò mặc định là `Customer` trong `NGUOI_DUNG`.
4. `Khởi tạo Giỏ hàng & Điểm VIP (0đ)`: Khởi tạo điểm thưởng ban đầu 0, hồ sơ cá nhân và giỏ hàng 1-1 sẵn sàng mua sắm.

![hinh_11_usecase_dang_ky.png](file:///d:/website%20badminton/docs/LAB1/hinh_11_usecase_dang_ky.png)
<p align="center"><b>Hình 3.2: hinh_11_usecase_dang_ky.png - Sơ đồ Use Case Phân rã: Đăng ký Thành viên (Khách vãng lai - Guest)</b></p>

### 3.3. Sơ đồ Use Case phân rã: Xác thực & Bảo mật Đăng nhập (User / Khách)
Khi người dùng đăng nhập hệ thống (`/login`), Use Case `Đăng nhập hệ thống` kết nối với các nhánh rẽ:
* Quan hệ `«include»`: Bắt buộc phải thực hiện `Xác thực PBKDF2 & Khóa Brute-force` (`PasswordUtil` kiểm tra hash mật khẩu + `LoginSecurityManager` khóa khi sai liên tiếp) và `Đăng xuất tài khoản`.
* Quan hệ `«extend»`: Cho phép rẽ nhánh sang `Quên mật khẩu & Nhận OTP` hoặc `Đăng ký tài khoản mới` nếu chưa có tài khoản.

![hinh_10_usecase_dang_nhap.png](file:///d:/website%20badminton/docs/LAB1/hinh_10_usecase_dang_nhap.png)
<p align="center"><b>Hình 3.3: hinh_10_usecase_dang_nhap.png - Sơ đồ Use Case Phân rã: Xác thực & Bảo mật Đăng nhập (Authentication)</b></p>

---

## BÀI 4 (2 ĐIỂM): SƠ ĐỒ USE CASE CHO TÁC NHÂN KHÁCH HÀNG (CUSTOMER) VÀ QUẢN TRỊ VIÊN (ADMIN)

### 4.1. Sơ đồ Use Case Phân rã cho Khách hàng: Mua hàng & Giỏ hàng Trực tuyến
Use Case trọng tâm `Mua hàng online` của Khách hàng thành viên điều phối các quan hệ:
* Quan hệ mở rộng (`«extend»`): `Áp dụng Voucher giảm giá` và `Đánh giá & Chấm sao sản phẩm` là các tác vụ bổ trợ không bắt buộc.
* Quan hệ bao hàm (`«include»`): Để hoàn tất mua hàng, hệ thống bắt buộc kích hoạt tuần tự: `Đăng nhập tài khoản` -> `Chọn vợt & thông số thực chiến` -> `Quản lý Giỏ hàng & Số lượng` -> `Nhập thông tin giao hàng` -> `Thanh toán (COD / VietQR / Công nợ ĐH)` -> `Tự động cấp mã Bảo hành Laser FRS`.

![hinh_7_usecase_mua_hang.png](file:///d:/website%20badminton/docs/LAB1/hinh_7_usecase_mua_hang.png)
<p align="center"><b>Hình 4.1: hinh_7_usecase_mua_hang.png - Sơ đồ Use Case Phân rã: Mua hàng & Giỏ hàng Trực tuyến (Customer)</b></p>

### 4.2. Sơ đồ Use Case Phân rã: Dịch vụ Kỹ thuật Căng cước Vợt theo lbs
Sơ đồ mô tả quy trình phối hợp kỹ thuật giữa Khách hàng và Quản trị viên (kiêm Bàn làm việc Kỹ thuật `/technician`):
* **Khách hàng:** Kích hoạt `Đặt lịch Dịch vụ Căng cước Vợt`, bao gồm 4 tùy chọn bắt buộc (`«include»`): `Chọn khung giờ hẹn bàn giao`, `Chọn kiểu đan 4 nút Yonex`, `Chọn lực căng lbs (20 - 30 lbs)`, `Chọn loại dây cước (BG65 / BG80)`.
* **Quản trị viên (kiêm Kỹ thuật viên):** Kích hoạt `Tiếp nhận & Cập nhật tiến độ đan vợt`, bao gồm tác vụ kiểm thử `Kiểm tra lực căng máy điện tử & Bàn giao`.

![hinh_8_usecase_cang_cuoc.png](file:///d:/website%20badminton/docs/LAB1/hinh_8_usecase_cang_cuoc.png)
<p align="center"><b>Hình 4.2: hinh_8_usecase_cang_cuoc.png - Sơ đồ Use Case Phân rã: Dịch vụ Kỹ thuật Căng cước Vợt theo lbs</b></p>

### 4.3. Sơ đồ Use Case Phân rã: Bảo hành Laser nón vợt & Hóa đơn Điện tử FRS
Sơ đồ thể hiện tính toàn vẹn giữa Khách vãng lai, Khách hàng và Quản trị viên:
* **Khách vãng lai:** Tra cứu mã nón vợt qua `Tra cứu Serial Laser nón vợt (Công khai)`, bao gồm kiểm tra `Kiểm tra Serial Laser & Đại lý ủy quyền` và `Xem chính sách bảo hành chính hãng`.
* **Khách hàng (Kế thừa từ Khách vãng lai):** Thực hiện `Gửi khiếu nại bảo hành online` (`«extend»` sang Tra cứu Serial) và `Xuất hóa đơn DOCX chuẩn FRS` (`«extend»` sang Tra cứu Serial).
* **Quản trị viên:** Thực hiện `Thẩm định Kỹ thuật & Xử lý Bảo hành`, bao hàm (`«include»`) tác vụ `Cập nhật tiến độ thẩm định Laser FRS`.

![hinh_9_usecase_bao_hanh_laser.png](file:///d:/website%20badminton/docs/LAB1/hinh_9_usecase_bao_hanh_laser.png)
<p align="center"><b>Hình 4.3: hinh_9_usecase_bao_hanh_laser.png - Sơ đồ Use Case Phân rã: Bảo hành Laser & Hóa đơn Điện tử FRS</b></p>

### 4.4. Sơ đồ Use Case Phân rã cho Quản trị viên: Quản trị Hệ thống (Admin Operations)
Sơ đồ đồng bộ 100% với 12 Use Case quản trị (`UC13`–`UC24`) đang hoạt động thực tế trong hệ thống (`22 Admin Servlets + /technician`):
* `UC13`: Quản lý Danh mục Sản phẩm (`AdminCategoryServlet`).
* `UC14`: Quản lý Sản phẩm & Thông số Kỹ thuật Vợt (`AdminProductServlet`).
* `UC15`: Quản lý Tồn kho & Cảnh báo Sắp hết hàng (`AdminInventoryServlet`).
* `UC16`: Quản lý Đơn hàng & Duyệt Thanh toán VietQR (`AdminOrderServlet`, `AdminPaymentServlet`).
* `UC17`: Quản lý & Phát hành Hóa đơn Điện tử (VAT) (`AdminInvoiceServlet`).
* `UC18`: Quản lý Tài khoản & Phân quyền Người dùng (`Admin` / `Customer`) (`AdminUserServlet`).
* `UC19`: Tiếp nhận, Thẩm định & Xử lý Bảo hành Vợt (`AdminWarrantyServlet`, `TechnicianServlet`).
* `UC20`: Tiếp nhận & Cập nhật Tiến độ Căng cước Vợt (`AdminStringingServlet`, `TechnicianServlet`).
* `UC21`: Quản lý Hồ sơ Khách hàng & Điểm thưởng Thành viên (`AdminCustomer360Servlet`, `AdminRewardServlet`, `AdminWishlistServlet`).
* `UC22`: Quản lý Mã giảm giá, Flash Sale, Banner & Tin tức (`AdminDiscountServlet`, `AdminBannerServlet`, `AdminNewsServlet`).
* `UC23`: Kiểm duyệt Đánh giá & Xử lý Liên hệ Khách hàng (`AdminReviewServlet`, `AdminContactServlet`).
* `UC24`: Thống kê Doanh thu - Lợi nhuận, Xuất Báo cáo CSV & Nhật ký Hệ thống (`AdminDashboardServlet`, `AdminFinancialPnlServlet`, `AdminExportServlet`, `AdminAuditLogServlet`).

![hinh_6_usecase_quan_tri.png](file:///d:/website%20badminton/docs/LAB1/hinh_6_usecase_quan_tri.png)
<p align="center"><b>Hình 4.4: hinh_6_usecase_quan_tri.png - Sơ đồ Use Case Phân rã: Quản trị Hệ thống (Admin Operations)</b></p>
