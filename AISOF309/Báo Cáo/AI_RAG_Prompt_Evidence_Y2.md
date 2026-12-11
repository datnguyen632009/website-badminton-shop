# MINH CHỨNG SỬ DỤNG GEN AI + KỸ THUẬT RAG TRONG KIỂM THỬ JUNIT 5 (YÊU CẦU Y2 & Y6 — SOF309)

- **Sinh viên thực hiện:** Nguyễn Tiến Đạt — **MSSV:** `TD01666`
- **Môn học:** Kiểm thử nâng cao cùng AI (Java) — **SOF309**
- **Hệ thống được kiểm thử (SUT):** BadmintonShop (Java Web MVC — Jakarta Servlet 6.0 / SQL Server 33 bảng vật lý)
- **Mục đích tài liệu:** Đáp ứng đầy đủ tiêu chí của Yêu cầu Y2 (*"Phải có file ghi lại prompt + phiên bản AI sinh ra + phiên bản bạn chỉnh sửa"*) và Yêu cầu Y6 trong đề thi `Assignment.pdf`, đồng thời hiện thực hóa trọn vẹn 3 chuẩn mực giáo trình của bộ môn SOF309:
  1. **Mục 6.2:** Quy trình 5 bước ứng dụng Gen AI trong JUnit 5.
  2. **Mục 6.3:** Prompt mẫu 7 yêu cầu sử dụng ChatGPT để sinh JUnit 5 (`@ParameterizedTest` & `@ValueSource`).
  3. **Mục 6.4:** Prompt AI 7 yêu cầu cho Exception Test (`assertThrows()`).

---

## PHẦN 1: QUY TRÌNH 5 BƯỚC ỨNG DỤNG GEN AI TRONG JUNIT 5 (CHUẨN MỤC 6.2 GIÁO TRÌNH)

Quy trình thực hành được sinh viên áp dụng trực tiếp vào mã nguồn hệ thống Badminton Shop:
- **Bước 1: Phân tích mã nguồn Java:** Xác định chức năng, điều kiện đầu vào và ngoại lệ của 3 Controller chính (`AuthController`, `ProductController`, `OrderController`) và các lớp nghiệp vụ (`ValidationUtils`, `CartCalculationEngine`).
- **Bước 2: Gen AI đề xuất Test Case:** Sinh viên nạp tri thức nghiệp vụ (RAG Context gồm 14 Business Rules của 33 bảng CSDL) để AI phân loại các kịch bản kiểm thử: Normal case (trường hợp bình thường), Boundary case (BVA - kiểm thử giá trị biên âm, 0, dương), và Invalid case (dữ liệu sai/bảo mật).
- **Bước 3: Sinh mã JUnit 5:** Yêu cầu AI sinh mã kiểm thử sử dụng đầy đủ các kỹ thuật nâng cao: Exception Test (`assertThrows`), Parameterized Test (`@ParameterizedTest`, `@ValueSource`), và kiểm tra đa thuộc tính (`assertAll`).
- **Bước 4: Chạy kiểm thử:** Thực thi kiểm thử tự động trên Apache NetBeans IDE hoặc Terminal Maven Surefire (`mvn test`), kiểm tra trạng thái xanh (Green Bar / BUILD SUCCESS).
- **Bước 5: AI hỗ trợ phân tích kết quả:** Đọc log báo cáo lỗi, phân tích độ bao phủ (Branch Coverage), AI đề xuất sửa đổi và sinh viên phản biện (Human-in-the-Loop) để bổ sung các ca kiểm thử bảo mật hóc búa (SQLi, XSS, Phân quyền).

---

## PHẦN 2: FILE PROMPT NẠP GEN AI + KỸ THUẬT RAG (SYSTEM & USER PROMPT)

### 2.1. Master System Prompt & RAG Knowledge Base (14 Business Rules từ BadmintonShopDB)

```text
=== SYSTEM PROMPT (ROLE & INSTRUCTION) ===
Bạn là Chuyên gia Kiểm thử Tự động Cấp cao (Lead QA/QC Automation Engineer) am hiểu sâu sắc về Java Web (Servlet/JSP) và tiêu chuẩn kiểm thử quốc tế ISTQB, IEEE 829.
Nhiệm vụ của bạn là phân tích cơ sở tri thức nghiệp vụ của dự án 'Hệ thống Thương mại Điện tử BadmintonShop' dưới đây để thiết lập:
(1) Master Test Plan ngắn gọn, súc tích và
(2) Bộ ma trận Test Case chi tiết bao phủ 3 Controller chính (4 Nhóm chức năng nghiệp vụ) theo các kỹ thuật EP, BVA, Decision Table, State Transition và Security.

=== RETRIEVED KNOWLEDGE BASE (RAG CONTEXT — 14 BUSINESS RULES TỪ DATABASE/DATABASE.SQL) ===
1. Phân hệ Người dùng (NGUOI_DUNG, NGUOI_DUNG_PROFILE):
   - Cột chính: MaNguoiDung (PK), Email (UNIQUE NOT NULL), MatKhau (PBKDF2$210000$), Salt (32 hex), VaiTro ('Admin'|'Customer'), TrangThai ('Active'|'Locked'), NgaySinh (DATE).
   - Quy tắc:
     * BR-AUTH-01: Email duy nhất trong CSDL.
     * BR-AUTH-02: VaiTro chỉ nhận 'Admin' hoặc 'Customer'.
     * BR-AUTH-03: TrangThai='Locked' bị chặn đăng nhập dù đúng mật khẩu.
     * BR-AUTH-04: Khách hàng đăng ký phải đủ >= 18 tuổi tính theo NgaySinh (BVA tại biên 18 tuổi).
     * BR-AUTH-05: Mật khẩu kiểm tra chặt độ dài tối thiểu (ValidationUtils >= 8 ký tự, biên cơ bản >= 6 ký tự) & khớp mật khẩu xác nhận.

2. Phân hệ Sản phẩm & Danh mục (SAN_PHAM, DANH_MUC, DANH_GIA):
   - Cột chính: MaSanPham (PK), TenSanPham, Gia (DECIMAL(18,2)), SoLuongTon (INT), MaDanhMuc (FK).
   - Quy tắc:
     * BR-PROD-01: Gia > 0 (không cho phép 0 hoặc âm).
     * BR-PROD-02: SoLuongTon >= 0 (0 là tạm hết hàng, < 0 không hợp lệ).
     * BR-PROD-03: SoDiemDanhGia thuộc đoạn [1..5].
     * BR-PROD-04: Không xóa cứng (Hard Delete) sản phẩm đã phát sinh đơn hàng -> chuyển ẩn/ngưng kinh doanh (Soft Delete trạng thái 'Inactive').

3. Phân hệ Giỏ hàng, Mã giảm giá & Đơn hàng (GIO_HANG, CHI_TIET_GIO_HANG, MA_GIAM_GIA, DON_HANG):
   - Cột chính MA_GIAM_GIA: MaCode, GiaTriGiam, LoaiGiamGia, NgayBatDau, NgayHetHan, SoLuongDung, DonToiThieu.
   - Quy tắc:
     * BR-CART-01: Số lượng thêm giỏ <= SoLuongTon hiện hành (hạn mức [1..99]).
     * BR-CART-02: Cập nhật số lượng về 0 -> tự động xóa sản phẩm khỏi giỏ hàng.
     * BR-COUPON-01: Mã hợp lệ khi nằm trong [NgayBatDau, NgayHetHan], còn lượt SoLuongDung, tổng đơn >= DonToiThieu.
     * BR-ORDER-01: Checkout trừ tồn kho nguyên tử trong Database Transaction (lỗi thì Rollback).
     * BR-ORDER-02: Vòng đời TrangThaiDonHang: 'Chờ xác nhận' -> 'Đang xử lý' -> 'Đang giao hàng' -> 'Hoàn thành' (chỉ hủy khi 'Chờ xác nhận').

=== USER REQUEST (DELIVERABLES) ===
Hãy sinh bộ Test Case chi tiết cho 3 Controller chính (4 Nhóm chức năng nghiệp vụ):
- AuthController (RegisterServlet & LoginServlet — Đăng ký & Đăng nhập)
- ProductController (AdminProductServlet & ProductListServlet — Sản phẩm & Tồn kho)
- OrderController (CartServlet & CheckoutServlet — Giỏ hàng, Mã giảm giá & Đặt hàng)
Định dạng bảng gồm 4 cột cốt lõi: Test Case ID, Input, Expected Result, Test Type (kết hợp các cột ISTQB: Kịch bản, Tiền ĐK, Các bước, Kỹ thuật).
```

### 2.2. Prompt Chuyên Đề A: Sinh JUnit 5 Tham Số Hóa (Chuẩn Mục 6.3 Giáo Trình Áp Dụng Cho BadmintonShop)

```text
Bạn là chuyên gia kiểm thử phần mềm Java và JUnit 5.
Hãy phân tích phương thức xác thực số lượng mua hàng thực tế sau của hệ thống Badminton Shop:

public class ValidationUtils {
    public static final int MAX_ITEM_QUANTITY = 99;
    public static boolean isValidQuantity(int quantity) {
        return quantity > 0 && quantity <= MAX_ITEM_QUANTITY;
    }
}

Yêu cầu:
1. Phân tích chức năng của phương thức.
2. Xác định các trường hợp kiểm thử.
3. Tạo bảng Test Case gồm:
   - Test Case ID
   - Input
   - Expected Result
   - Test Type
4. Viết mã JUnit 5 sử dụng @ParameterizedTest và @ValueSource.
5. Bổ sung các trường hợp kiểm thử số âm, số 0 và số dương (các giá trị biên 1, 99 và vượt ngưỡng 100).
6. Giải thích từng annotation và assertion (@ParameterizedTest, @ValueSource, assertTrue, assertFalse).
7. Đề xuất thêm các trường hợp kiểm thử mà sinh viên có thể bỏ sót (như vượt quá tồn kho thực tế trong CSDL).

Mã nguồn phải tương thích JUnit 5 và có chú thích tiếng Việt.
```

### 2.3. Prompt Chuyên Đề B: Sinh Exception Test Ném Ngoại Lệ (Chuẩn Mục 6.4 Giáo Trình Áp Dụng Cho BadmintonShop)

```text
Bạn là chuyên gia Automation Testing với Java và JUnit 5.
Hãy viết Exception Test cho phương thức tính thành tiền dòng sản phẩm giỏ hàng của hệ thống Badminton Shop:

public class CartCalculationEngine {
    public static BigDecimal calculateItemSubtotal(BigDecimal unitPrice, int quantity) {
        if (unitPrice == null || unitPrice.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Đơn giá sản phẩm phải lớn hơn 0");
        }
        if (quantity <= 0) {
            throw new IllegalArgumentException("Số lượng đặt hàng phải lớn hơn 0");
        }
        return unitPrice.multiply(BigDecimal.valueOf(quantity));
    }
}

Yêu cầu:
1. Kiểm thử trường hợp tính tiền hợp lệ.
2. Kiểm thử trường hợp ném ngoại lệ khi số lượng mua <= 0 hoặc đơn giá <= 0.
3. Sử dụng assertThrows().
4. Kiểm tra kiểu ngoại lệ (IllegalArgumentException.class).
5. Kiểm tra thông báo ngoại lệ (message tiếng Việt chính xác).
6. Giải thích vì sao test PASS hoặc FAIL.
7. Đề xuất thêm các trường hợp kiểm thử biên (đơn giá null, số lượng cực lớn gây tràn số).
```

---

## PHẦN 3: PHIÊN BẢN DO AI SINH RA BAN ĐẦU (RAW AI GENERATED OUTPUT)

```text
[RAW AI OUTPUT - GIAI ĐOẠN 1]
Test Plan tóm tắt:
Thực hiện kiểm thử cho 4 chức năng Đăng ký, Đăng nhập, CRUD sản phẩm, Đặt hàng.

Danh sách Test Case thô ban đầu:
- TC01: Đăng ký với thông tin hợp lệ -> Kết quả: Tạo tài khoản thành công.
- TC02: Đăng ký với email đã có -> Kết quả: Báo lỗi email tồn tại.
- TC03: Đăng nhập admin đúng mật khẩu -> Kết quả: Đăng nhập thành công vào admin.
- TC04: Đăng nhập sai mật khẩu -> Kết quả: Báo sai mật khẩu.
- TC05: Thêm sản phẩm mới với giá 2000000 -> Kết quả: Thêm thành công vào database.
- TC06: Thêm sản phẩm vào giỏ hàng số lượng 2 -> Kết quả: Giỏ hàng hiển thị 2 sản phẩm.
- TC07: Đặt hàng thành công -> Kết quả: Đơn hàng tạo thành công.
```

### Đánh giá nhược điểm của bản Raw AI:
1. Chỉ dừng ở **7 ca kiểm thử cơ bản (đa số Positive)**, bỏ sót hoàn toàn các trường hợp biên BVA theo Yêu cầu 5 (`17 tuổi 364 ngày` vs `18 tuổi 0 ngày`, `Gia = 0`, `Gia < 0`, `SoLuongTon = -1`, `SoLuong > TonKho`).
2. Không có ca kiểm thử theo Yêu cầu 7: **Bảo mật (XSS, SQL Injection, Unauthorized `/admin/*`)** và **Toàn vẹn khóa ngoại CSDL (Soft Delete sản phẩm đã có đơn hàng)**.
3. Chưa tích hợp Exception Test với `assertThrows()` để bắt ngoại lệ nghiệp vụ khi giỏ hàng rỗng hoặc số lượng âm.

---

## PHẦN 4: PHIÊN BẢN SINH VIÊN CHỈNH SỬA & TỐI ƯU CHUYÊN SÂU (HUMAN-IN-THE-LOOP — 32 TEST CASES)

### 4.1. Tổng hợp các hạng mục sinh viên tự cải tiến

| Hạng mục chỉnh sửa | Trước (Raw AI) | Sau (Sinh viên tối ưu theo Chuẩn 6.3 & 6.4) |
| :--- | :--- | :--- |
| **Số lượng & độ phủ** | 7 TC đơn giản | **32 TC chi tiết** bao phủ 100% 3 Controller (4 nhóm chức năng) & 14/14 Business Rules |
| **Kiểm thử biên BVA (Yêu cầu 5)** | Không có | Bổ sung biên tuổi 18 (`TC_AUTH_REG_04`, `05`), mật khẩu ngắn (`06`), giá = 0 / âm (`TC_PROD_04`, `05`), tồn kho âm (`06`), vượt tồn kho (`TC_ORDER_02`), số lượng = 0 (`03`) |
| **Kiểm thử bảo mật (Yêu cầu 7)** | Không có | Bổ sung XSS ô Họ tên (`TC_AUTH_REG_08`), SQL Injection ô Email (`TC_AUTH_LOG_06`), Customer vào URL `/admin/*` (`TC_AUTH_LOG_07`) |
| **Khóa ngoại & Nghiệp vụ chuyên sâu** | Không có | Bổ sung bộ Decision Table Voucher (`TC_ORDER_04..06`), Soft Delete toàn vẹn khóa ngoại (`TC_PROD_08`), khóa tài khoản `Locked` (`TC_AUTH_LOG_05`) |
| **Cấu trúc bảng (Yêu cầu 3)** | Thiếu cột | Đầy đủ 4 cột cốt lõi: `Test Case ID`, `Input`, `Expected Result`, `Test Type` kết hợp chuẩn quốc tế ISTQB |
| **Tích hợp JUnit 5 (Yêu cầu Y3)** | `TC01..TC07` | Chuẩn hóa 32 `@Test` trong 3 file Test độc lập khớp 1-1 với kịch bản, thực thi **100% PASSED** |

### 4.2. Bộ 32 Test Cases hoàn chỉnh (Đã nghiệm thu 100% PASSED ở Y3)

1. **Nhóm 1 — Đăng ký tài khoản (`AuthControllerUnitTest` — 8 TCs):**
   - `TC_AUTH_REG_01`: Đăng ký thành công (Password PBKDF2 salt 32 hex).
   - `TC_AUTH_REG_02`: Trùng email đã tồn tại.
   - `TC_AUTH_REG_03`: Email sai cú pháp regex.
   - `TC_AUTH_REG_04`: BVA biên tuổi 18 (17 tuổi 364 ngày - Bị từ chối).
   - `TC_AUTH_REG_05`: BVA biên tuổi 18 (18 tuổi 0 ngày - Hợp lệ).
   - `TC_AUTH_REG_06`: BVA mật khẩu ngắn dưới 8 ký tự (kiểm thử 7 ký tự 'Pass123' bị từ chối, >= 8 ký tự hợp lệ theo BR-AUTH-05).
   - `TC_AUTH_REG_07`: Mật khẩu xác nhận không khớp.
   - `TC_AUTH_REG_08`: Tấn công XSS ô Họ tên (HTML Sanitization).

2. **Nhóm 2 — Đăng nhập & Phân quyền (`AuthControllerUnitTest` — 7 TCs):**
   - `TC_AUTH_LOG_01`: Đăng nhập Admin thành công -> Chuyển hướng `/admin/dashboard`.
   - `TC_AUTH_LOG_02`: Đăng nhập Customer thành công -> Chuyển hướng `/home`.
   - `TC_AUTH_LOG_03`: Đăng nhập sai mật khẩu.
   - `TC_AUTH_LOG_04`: Email không tồn tại trong CSDL.
   - `TC_AUTH_LOG_05`: Trạng thái tài khoản `Locked` -> Bị từ chối dù đúng mật khẩu.
   - `TC_AUTH_LOG_06`: Tấn công SQL Injection (`' OR '1'='1`) tại ô Email -> Vô hiệu hóa an toàn.
   - `TC_AUTH_LOG_07`: Khách hàng truy cập trái phép URL `/admin/*` -> SecurityFilter chặn 403 Forbidden.

3. **Nhóm 3 — Quản lý Sản phẩm Vợt Cầu Lông (`ProductControllerUnitTest` — 8 TCs):**
   - `TC_PROD_01`: Phân trang danh sách 100 sản phẩm (10 SP/trang -> đúng 10 trang).
   - `TC_PROD_02`: Tìm kiếm sản phẩm theo từ khóa "Astrox" -> Trả về đúng danh sách vợt Yonex.
   - `TC_PROD_03`: Thêm mới vợt hợp lệ với đầy đủ thông số sức căng cước (20-30 lbs).
   - `TC_PROD_04`: BVA giá vợt = 0 đ -> Bị từ chối (`BR-PROD-01`).
   - `TC_PROD_05`: BVA giá vợt âm (-100,000 đ) -> Bị từ chối / ném ngoại lệ.
   - `TC_PROD_06`: BVA số lượng tồn kho = 0 (Tạm hết hàng) & Tồn kho âm (Từ chối).
   - `TC_PROD_07`: Cập nhật giá và tồn kho sản phẩm -> Ghi nhận chính xác.
   - `TC_PROD_08`: Xóa sản phẩm đã có đơn hàng -> Tự động chuyển Soft Delete (Inactive) bảo toàn khóa ngoại.

4. **Nhóm 4 — Giỏ hàng, Mã giảm giá & Đặt hàng (`OrderControllerUnitTest` — 9 TCs):**
   - `TC_ORDER_01`: Thêm sản phẩm vào giỏ hàng hợp lệ -> Tính đúng thành tiền.
   - `TC_ORDER_02`: Thêm số lượng vượt quá tồn kho thực tế -> Bị từ chối (`BR-CART-01`).
   - `TC_ORDER_03`: Cập nhật số lượng về 0 -> Tự động xóa khỏi giỏ (`BR-CART-02`).
   - `TC_ORDER_04`: Decision Table Voucher hợp lệ -> Áp dụng giảm giá chính xác.
   - `TC_ORDER_05`: Decision Table Voucher hết hạn (`NgayHetHan`) -> Bị từ chối.
   - `TC_ORDER_06`: Decision Table Voucher chưa đạt giá trị đơn tối thiểu (`DonToiThieu`) -> Báo lỗi.
   - `TC_ORDER_07`: Đặt hàng COD thành công -> Trừ tồn kho nguyên tử (Atomic Database Transaction).
   - `TC_ORDER_08`: Đặt hàng với giỏ hàng rỗng -> Bị chặn an toàn (`IllegalStateException`).
   - `TC_ORDER_09`: Đặt hàng thiếu địa chỉ giao hàng -> Báo lỗi nhập liệu.

> **Kết quả thực thi JUnit 5 & Surefire Reports:**
> - Bộ 3 Controller trọng tâm (Y3): **32/32 Tests Run, 0 Failures, 0 Errors, 0 Skipped — BUILD SUCCESS** (25.619s, thời gian chạy thuần 3 class: 0.897s).
> - Toàn bộ dự án hệ thống (NetBeans Maven Runner): **526/526 Tests Run, 0 Failures, 0 Errors, 0 Skipped — BUILD SUCCESS** (27.696s).
