# CẨM NANG HỆ THỐNG USE CASE ĐỒ ÁN TỐT NGHIỆP BADMINTON SHOP (CHUẨN 7 HÌNH: HÌNH 5 ĐẾN HÌNH 11)
*(Chuẩn hóa 100% đồ họa Monochrome nét đen In ấn 300 DPI theo đúng bản vẽ thiết kế của sinh viên)*

---

## I. TỔNG QUAN HỆ THỐNG SƠ ĐỒ USE CASE
Hệ thống sơ đồ Use Case của dự án **Website Bán Vợt Cầu Lông Badminton Shop** bao quát toàn bộ 52 Servlets, DAOs và các nghiệp vụ đặc thù (Căng cước theo lbs, Tra cứu Bảo hành Laser nón vợt FRS, Ví công nợ B2B, AI Badminton Copilot). Hệ thống gồm đúng 7 sơ đồ chuẩn hóa:
1. **Tầng vĩ mô (Hình 5 - Level 0):** Sơ đồ Use Case Tổng Quát bao quát chuẩn xác 23 chức năng (UC1 đến UC22 + UC23: Quên mật khẩu) thuộc 2 phân khu đối xứng (`Customer Portal` bên trái, `Admin Dashboard` bên phải, tâm xác thực `UC2: Đăng nhập xác thực hệ thống` ở giữa với đường nối từ Admin thẳng tắp hoàn toàn theo phương ngang). Toàn bộ đường nét, viền elip, quan hệ «include» và «extend» được vẽ theo chuẩn Monochrome nét đen dứt khoát 100% theo bản vẽ thiết kế thực tế của sinh viên.
2. **Tầng phân rã (Hình 6 đến Hình 11 - Level 1/2):** Trọn bộ 6 Sơ đồ phân rã chi tiết vẽ theo chuẩn Monochrome nét đen siêu nét 300 DPI, đường nét dứt khoát, không cong vòng, thể hiện đầy đủ các quan hệ `«include»` và `«extend»`.

---

## II. DANH MỤC TRỌN BỘ 7 SƠ ĐỒ USE CASE CHÍNH THỨC CỦA HỆ THỐNG (CLICK ĐỂ XEM TRỰC TIẾP)

| STT Hình | Tên Hình trong Báo cáo | Tác nhân (Actor) | Phân tầng | Tệp ảnh PNG chính thức (Bấm để xem) |
| :---: | :--- | :--- | :---: | :---: |
| **Hình 5** | **Use case Tổng quát Toàn Hệ thống** | `Guest`, `Customer`, `Admin` | **Level 0 (Vĩ mô)** | [so_do_usecase_render.png](file:///d:/website%20badminton/docs/so_do_usecase_render.png) |
| **Hình 6** | **Use case Quản trị Hệ thống** | `Quản trị viên (Admin)` | **Level 1 (Phân rã)** | [hinh_6_usecase_quan_tri.png](file:///d:/website%20badminton/docs/hinh_6_usecase_quan_tri.png) |
| **Hình 7** | **Use case Mua hàng & Giỏ hàng Online** | `Khách hàng (Customer)` | **Level 1 (Phân rã)** | [hinh_7_usecase_mua_hang.png](file:///d:/website%20badminton/docs/hinh_7_usecase_mua_hang.png) |
| **Hình 8** | **Use case Dịch vụ Căng cước Vợt theo lbs** | `Khách hàng (Customer)`, `Admin` | **Level 1 (Phân rã)** | [hinh_8_usecase_cang_cuoc.png](file:///d:/website%20badminton/docs/hinh_8_usecase_cang_cuoc.png) |
| **Hình 9** | **Use case Bảo hành Laser & Hóa đơn FRS** | `Guest`, `Customer`, `Admin` | **Level 1 (Phân rã)** | [hinh_9_usecase_bao_hanh_laser.png](file:///d:/website%20badminton/docs/hinh_9_usecase_bao_hanh_laser.png) |
| **Hình 10** | **Use case Xác thực & Bảo mật (Đăng nhập)** | `Người dùng (User / Khách)` | **Level 2 (Chi tiết)** | [hinh_10_usecase_dang_nhap.png](file:///d:/website%20badminton/docs/hinh_10_usecase_dang_nhap.png) |
| **Hình 11** | **Use case Đăng ký Thành viên** | `Khách vãng lai (Guest)` | **Level 2 (Chi tiết)** | [hinh_11_usecase_dang_ky.png](file:///d:/website%20badminton/docs/hinh_11_usecase_dang_ky.png) |

---

## III. CHI TIẾT BỐ CỤC 6 SƠ ĐỒ PHÂN RÃ THEO CHUẨN MONOCHROME IN ẤN 300 DPI

### 1. Hình 6: Quản trị Hệ thống (Admin Operations)
* **Tác nhân:** `Quản trị viên (Admin)` ở cột trái.
* **Cột chức năng:** Toàn bộ 10 chức năng quản trị cốt lõi xếp thẳng hàng dọc từ `Danh mục & Thương hiệu` đến `Báo cáo PnL & Giám sát Cockpit`.
* **Quan hệ nội bộ:** `Quản lý Kho hàng & Nhập kho NCC` mang quan hệ `«include»` trỏ lên `Quản lý 100 Sản phẩm & Thông số thực chiến`.
* **Đường nối:** Nối nan quạt đối xứng thẳng từ ngực Admin sang từng Use Case, 100% đường thẳng sắc nét, không có đường cong vẹo.

### 2. Hình 7: Mua hàng & Giỏ hàng Trực tuyến
* **Tác nhân:** `Khách hàng (Customer)` ở góc trái, nối ngang thẳng tắp sang `Mua hàng online`.
* **Cột trái:** `Đánh giá & Chấm sao sản phẩm`, `Áp dụng Voucher giảm giá` (`«extend»` trỏ sang Mua hàng online).
* **Tâm giữa:** `Mua hàng online`.
* **Cột phải:** 6 Use Case `«include»` (`Tự động cấp mã Bảo hành Laser FRS`, `Thanh toán`, `Nhập thông tin giao hàng`, `Quản lý Giỏ hàng & Số lượng`, `Chọn vợt & thông số`, `Đăng nhập tài khoản`).

### 3. Hình 8: Dịch vụ Kỹ thuật Căng cước Vợt theo lbs
* **Tác nhân:** `Khách hàng (Customer)` (trên) nối ngang sang `Đặt lịch Dịch vụ Căng cước Vợt` và `Quản trị viên (Admin)` (dưới) nối ngang sang `Tiếp nhận & Cập nhật tiến độ đan vợt`.
* **Cột phải:** 
  * 4 thông số kỹ thuật `«include»` từ Đặt lịch: `Chọn khung giờ hẹn bàn giao`, `Chọn kiểu đan 4 nút Yonex`, `Chọn lực căng lbs (20 - 30 lbs)`, `Chọn loại dây cước (BG65 / BG80)`.
  * 1 nghiệp vụ kỹ thuật `«include»` từ Tiếp nhận: `Kiểm tra lực căng máy điện tử & Bàn giao`.

### 4. Hình 9: Bảo hành Laser & Hóa đơn Điện tử FRS (Khớp 100% ảnh mẫu thực tế)
* **Tác nhân:** `Khách hàng (Customer)` (giữa), kế thừa từ `Khách vãng lai (Guest)` (trên) qua quan hệ Generalization (mũi tên tam giác rỗng), và `Quản trị viên (Admin)` (dưới).
* **Khách vãng lai (Guest):** Nối sang `Xem chính sách bảo hành chính hãng` và `Tra cứu Serial Laser nón vợt (Công khai)`.
* **Khách hàng (Customer):** Nối sang `Gửi khiếu nại bảo hành online` (`«extend»` sang Tra cứu Serial) và `Xuất hóa đơn DOCX chuẩn FRS` (`«extend»` sang Tra cứu Serial).
* **Tra cứu Serial:** `«include»` sang `Kiểm tra Serial Laser & Đại lý ủy quyền`.
* **Quản trị viên (Admin):** Nối ngang thẳng sang `Thẩm định Kỹ thuật & Xử lý Bảo hành`, mang quan hệ `«include»` sang `Cập nhật tiến độ thẩm định Laser FRS`.

### 5. Hình 10: Xác thực & Bảo mật (Authentication)
* **Tác nhân:** `Người dùng (User / Khách)` ở vị trí tâm đối xứng bên trái, nối ngang thẳng sang `Đăng nhập hệ thống`.
* **Nhánh rẽ phân rã:** 
  * `Quên mật khẩu & Nhận OTP` (`«extend»`).
  * `Đăng ký tài khoản mới` (`«extend»`).
  * `Đăng xuất tài khoản` (`«include»`).
  * `Kiểm thực BCrypt & Khóa tài khoản khi sai` (`«include»` - cơ chế an ninh 5 lần đăng nhập thất bại theo đúng `LoginSecurityManager.java`).

### 6. Hình 11: Đăng ký Thành viên (Registration)
* **Tác nhân:** `Khách vãng lai (Guest)` ở cột trái, nối ngang thẳng sang `Đăng ký tài khoản`.
* **Cột phải (4 điều kiện `«include»` chuẩn 100% luồng hệ thống):**
  * `Nhập thông tin cá nhân (Họ tên, SĐT, Email)`.
  * `Kiểm thực mật khẩu BCrypt & Regex Email`.
  * `Kích hoạt & Phân quyền Customer`.
  * `Khởi tạo Ví công nợ mặc định (0đ)`.
