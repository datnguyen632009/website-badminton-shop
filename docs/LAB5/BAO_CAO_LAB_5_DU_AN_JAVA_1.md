# BÁO CÁO THỰC HÀNH LAB 5 - DỰ ÁN JAVA 1 (JAV102)
## ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)

**NHÓM THỰC HIỆN:**
- Nguyễn Tiến Đạt (Trưởng nhóm - TD 01666)
- Nguyễn Tấn Hưng (Thành viên - TD 01725)
- Nguyễn Văn Phong (Thành viên - TD 01722)

---

## MỤC TIÊU BÀI THỰC HÀNH LAB 5
1. Xây dựng và bổ sung chức năng tìm kiếm kết hợp phân trang thức uống (Sản phẩm Vợt cầu lông)
2. Xây dựng và bổ sung chức năng tìm kiếm kết hợp phân trang nhân viên (Tài khoản người dùng)
3. Xây dựng chức năng cấp lại mật khẩu ngẫu nhiên cho nhân viên qua Email

---

## BẢNG QUY ĐỔI ÁNH XẠ NGHIỆP VỤ GIỮA ĐỀ BÀI LAB 5 VÀ HỆ THỐNG WEBSITE BADMINTON SHOP

| Hạng mục Lab 5 | Ngữ cảnh Đề bài mẫu FPT | Ánh xạ thực tế trong Badminton Shop | Mã nguồn hiện thực hóa |
| :--- | :--- | :--- | :--- |
| **BÀI 1 (3 Điểm)**: Tìm kiếm & Phân trang Sản phẩm | Quản lý Thức uống (Tên, Loại, Trạng thái, 10 SP/trang) | **Quản lý Sản phẩm Vợt Cầu Lông & Phụ kiện** (Tên vợt, Danh mục, Trạng thái kinh doanh, 10 SP/trang) | `ProductDAO.java`, `AdminProductServlet.java`, `manage_product_v2.jsp` |
| **BÀI 2 (3 Điểm)**: Tìm kiếm & Phân trang Nhân viên | Quản lý Nhân viên (Tên, Email, Trạng thái, 10 người/trang) | **Quản lý Tài khoản Nhân viên & Khách hàng** (Admin, Kỹ thuật viên đan cước, Thu ngân trực ca, Khách hàng; lọc theo Họ tên, Email, Trạng thái, 10 người/trang) | `UserDAO.java`, `AdminUserServlet.java`, `manage_user_v2.jsp` |
| **BÀI 3 (3 Điểm)**: Cấp lại Mật khẩu qua Email | Cấp lại mật khẩu cho Nhân viên (Random, Lưu CSDL, Gửi Email) | **Quy trình 3 bước cấp lại mật khẩu an toàn** (Random mật khẩu 10 ký tự mạnh -> Băm PBKDF2 210.000 iterations lưu CSDL -> Gửi Email tự động + Lưu thông báo in-app) | `PasswordUtil.java`, `EmailService.java`, `AdminUserServlet.java` |

### Cơ cấu Tổ chức Nhân sự trong Website Badminton Shop:
- **Nhân viên Quản trị Hệ thống (Admin / Store Manager)**: Vai trò `Admin` tại `NGUOI_DUNG`, điều hành toàn bộ sàn, duyệt hóa đơn, xuất file, phân ca và cấp lại mật khẩu nhân sự.
- **Nhân viên Kỹ thuật Đan cước (Technician)**: Trường `KyThuatVien` tại `DICH_VU_DAN_CUOC`, tiếp nhận, đo ký căng cước (kg/lbs) và thực hiện đan vợt cho khách.
- **Nhân viên Thu ngân / Trực ca (Cashier / Shift Staff)**: Quản lý qua `CA_LAM_VIEC` (`MaNhanVien`, `TenNhanVien`), phụ trách mở ca, chốt két tiền POS.
- **Khách hàng (Customer)**: Thành viên mua sắm vợt trên website (`VaiTro = 'Customer'`).

---

## BÀI 1 (3 ĐIỂM): TÌM KIẾM KẾT HỢP PHÂN TRANG SẢN PHẨM (VỢT CẦU LÔNG)
- **Tiêu chí tìm kiếm:** Tên sản phẩm, Loại sản phẩm (Danh mục), Trạng thái kinh doanh.
- **Phân trang:** 10 sản phẩm/trang bằng cú pháp `OFFSET ? ROWS FETCH NEXT 10 ROWS ONLY`.

![ProductDAO.java](codesnaps/snap_b1_product_dao.png)
*Hình 1.1: CodeSnap ProductDAO.java - Phương thức searchProductsAdmin & countSearchProductsAdmin*

![AdminProductServlet.java](codesnaps/snap_b1_product_servlet.png)
*Hình 1.2: CodeSnap AdminProductServlet.java - Tiếp nhận tham số lọc & Phân trang 10 sản phẩm*

![manage_product_v2.jsp](codesnaps/snap_b1_product_jsp.png)
*Hình 1.3: CodeSnap manage_product_v2.jsp - Form tìm kiếm 3 tiêu chí & Thanh phân trang 10 SP/trang*

---

## BÀI 2 (3 ĐIỂM): TÌM KIẾM KẾT HỢP PHÂN TRANG NHÂN VIÊN
- **Tiêu chí tìm kiếm:** Tên nhân viên, Email, Trạng thái tài khoản (Active/Locked).
- **Phân trang:** 10 nhân viên/trang theo chuẩn SQL Server.

![UserDAO.java](codesnaps/snap_b2_user_dao.png)
*Hình 2.1: CodeSnap UserDAO.java - Tìm kiếm đa tiêu chí & Phân trang 10 nhân viên/trang*

![AdminUserServlet.java](codesnaps/snap_b2_user_servlet.png)
*Hình 2.2: CodeSnap AdminUserServlet.java - Tiếp nhận tiêu chí tìm kiếm nhân viên & Phân trang*

![manage_user_v2.jsp](codesnaps/snap_b2_user_jsp.png)
*Hình 2.3: CodeSnap manage_user_v2.jsp - Form tìm kiếm 3 tiêu chí & Thanh phân trang 10 nhân viên/trang*

---

## BÀI 3 (3 ĐIỂM): CẤP LẠI MẬT KHẨU CHO NHÂN VIÊN QUA EMAIL
- **Quy trình 3 bước:**
  1. Random mật khẩu ngẫu nhiên an toàn độ dài 10 ký tự (`PasswordUtil.generateRandomPassword`).
  2. Mã hóa bảo mật bằng `PBKDF2WithHmacSHA256` kết hợp Salt 16 bytes và lưu vào CSDL.
  3. Gửi mật khẩu mới qua Email của nhân viên (`EmailService.sendPasswordResetEmail`).

![PasswordUtil.java](codesnaps/snap_b3_random_password.png)
*Hình 3.1: CodeSnap PasswordUtil.java - Thuật toán sinh mật khẩu ngẫu nhiên an toàn & Mã hóa PBKDF2*

![EmailService.java](codesnaps/snap_b3_email_service.png)
*Hình 3.2: CodeSnap EmailService.java - Dịch vụ gửi email thông báo mật khẩu cấp lại*

![AdminUserServlet.java](codesnaps/snap_b3_reset_servlet.png)
*Hình 3.3: CodeSnap AdminUserServlet.java - Action randomResetPassword liên kết chu trình cấp lại mật khẩu*

![manage_user_v2.jsp](codesnaps/snap_b3_reset_jsp.png)
*Hình 3.4: CodeSnap manage_user_v2.jsp - Nút cấp lại mật khẩu ngẫu nhiên & Gửi Email trực tiếp*

---

## KẾT QUẢ KIỂM THỬ TỰ ĐỘNG BẰNG JUNIT 5 & MAVEN SUREFIRE (8/8 TEST PASS 100%)

| Nhóm nghiệp vụ | Tên phương thức kiểm thử (Method) | Mục tiêu kiểm thử & Tiêu chí nghiệm thu | Kết quả |
| :--- | :--- | :--- | :--- |
| **Bài 1: Sản phẩm** | `testPaginationFormula10ItemsPerPage` | Xác thực công thức phân trang 10 SP/trang (Offset = (page-1)*10, totalPages = ceil(n/10)) | **PASS (100%)** |
| **Bài 1: Sản phẩm** | `testProductSearchCriteriaNormalization` | Chuẩn hóa 3 tiêu chí tìm kiếm: Tên vợt, Mã danh mục, Trạng thái kinh doanh | **PASS (100%)** |
| **Bài 2: Nhân viên** | `testUserPaginationOffsetAndPages` | Xác thực phân trang nhân viên 10 người/trang, tính offset trang 3 = 20 | **PASS (100%)** |
| **Bài 2: Nhân viên** | `testUserSearchCriteriaMapping` | Kiểm thử 3 tiêu chí lọc nhân viên: Họ tên, Email có @, Trạng thái hoạt động | **PASS (100%)** |
| **Bài 3: Mật khẩu** | `testRandomPasswordGeneration10Chars` | Kiểm tra mật khẩu ngẫu nhiên đúng 10 ký tự, có đủ [A-Z], [a-z], [0-9], ký tự đặc biệt | **PASS (100%)** |
| **Bài 3: Mật khẩu** | `testRandomPasswordEntropyAndUniqueness` | Sinh 100 mật khẩu liên tiếp, kiểm tra độ phân tán entropy và 100% không trùng nhau | **PASS (100%)** |
| **Bài 3: Mật khẩu** | `testPBKDF2HashAndVerifyLifecycle` | Mã hóa PBKDF2WithHmacSHA256 với Salt 16 bytes (32 hex chars), băm và verify CSDL | **PASS (100%)** |
| **Bài 3: Email** | `testSendPasswordResetEmailService` | Kiểm tra EmailService gửi email mật khẩu mới tới nhân viên và lưu vào bảng THONG_BAO | **PASS (100%)** |

**Lệnh chạy kiểm thử tự động:** `mvn test -Dtest=Lab5EnterpriseVerificationTest`
