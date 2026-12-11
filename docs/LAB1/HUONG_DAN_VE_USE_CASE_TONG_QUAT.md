# HƯỚNG DẪN CHI TIẾT: CÁCH VẼ SƠ ĐỒ USE CASE TỔNG QUÁT (3-5 NGHIỆP VỤ CỐT LÕI)
> **Dành cho:** Sinh viên bảo vệ đồ án Công nghệ Thông tin / Kỹ sư Phần mềm  
> **Dự án:** Hệ thống Thương mại & Dịch vụ Cầu Lông (Badminton Shop)  
> **Chuẩn thiết kế:** UML 2.5 / Alistair Cockburn Use Case Guidelines

---

## I. TẠI SAO THẦY GIÁO YÊU CẦU CHỈ VẼ 3-5 USE CASE TỔNG QUÁT?

### 1. Phân biệt Lỗi sai kinh điển (CRUD / Menu Web) vs Use Case chuẩn
* **Sai lầm phổ biến (95% sinh viên mắc phải):** Vẽ 40-50 hình oval thể hiện từng nút bấm trên giao diện (`Đăng nhập`, `Đăng xuất`, `Tìm kiếm`, `Xem sản phẩm`, `Thêm vào giỏ`, `Sửa giỏ hàng`, `Xóa sản phẩm`...). Khi nộp bài, Thầy cô sẽ nhận xét: *"Đây là sơ đồ Menu Website hoặc chức năng CRUD cơ bản, không phải sơ đồ Use Case nghiệp vụ!"*.
* **Định nghĩa chuẩn UML & Kỹ nghệ Phần mềm:** Use Case là một **chuỗi hành động mang lại một mục tiêu nghiệp vụ có giá trị hoàn chỉnh (Business Value Stream)** cho Actor.
* **Nguyên tắc "Mức độ mặt biển" (Sea-level Goal của Alistair Cockburn):**
  - Mức thấp (Fish-level / Sub-function): Bấm nút đăng nhập, gõ từ khóa tìm kiếm, nhấp nút thêm giỏ (đây là các bước con, KHÔNG phải Use Case tổng quát).
  - Mức mặt biển (Sea-level / Business Goal): **Mua sắm & Đặt hàng**, **Tra cứu & Yêu cầu bảo hành**, **Đặt lịch căng vợt**. Đây mới chính là các Use Case tổng quát mà Thầy giáo yêu cầu!

---

## II. CÁCH PHÂN CHIA ACTOR CHUẨN KHOA HỌC (3 ACTORS DUY NHẤT)

Hệ thống được chuẩn hóa đúng **3 Actors**, phân chia dựa trên 2 tiêu chí khách quan:

```
Khách vãng lai (Guest) <------- [Kế thừa IS-A] ------- Khách hàng thành viên (Customer)
  |                                                           |
  |--- Tra cứu bảo hành laser                                 |--- Mua sắm & Đặt hàng (kèm cấp BH)
                                                              |--- Đặt lịch dịch vụ căng cước vợt
                                                              |--- Quản lý & Xuất hóa đơn DOCX

Quản trị viên (Admin) ---------------------------------------- Xử lý toàn diện 5 nghiệp vụ & Báo cáo PnL
```

### 1. Bảng tiêu chí phân chia Actor
| Tên Actor | Trạng thái định danh | Thẩm quyền & Phạm vi nghiệp vụ | Vị trí trong sơ đồ |
| :--- | :--- | :--- | :--- |
| **Khách vãng lai (Guest)** | Chưa đăng nhập (`vaiTro = null`) | Duyệt xem sản phẩm, tương tác ảnh vợt 360 độ, so sánh thông số thực chiến, tra cứu công khai thông tin bảo hành, đăng ký tài khoản. | Đặt bên TRÁI (phía trên) |
| **Khách hàng thành viên (Customer)** | Đã đăng nhập (`vaiTro = 'Customer'`) | Thực hiện giao dịch mua bán, chọn hình thức thanh toán (COD, VietQR, Công nợ), nhận mã bảo hành điện tử độc bản, đặt lịch căng vợt, xuất hóa đơn DOCX cá nhân. | Đặt bên TRÁI (phía dưới) |
| **Quản trị viên (Admin)** | Đã đăng nhập cấp cao (`vaiTro = 'Admin'`) | Vận hành toàn bộ hệ thống: kiểm soát Trung tâm chỉ huy (Cockpit), phân tích tài chính PnL, xử lý đơn hàng, thẩm định bảo hành nón vợt, tiếp nhận căng cước, nhập kho. | Đặt bên PHẢI hệ thống |

### 2. Mối quan hệ Kế thừa (Generalization) giữa Customer và Guest
* `Customer` là một trường hợp đặc biệt của `Guest` (`Customer` **IS-A** `Guest`).
* **Ý nghĩa:** Khách hàng thành viên có toàn bộ quyền của Khách vãng lai (vẫn xem được sản phẩm, vẫn tra cứu được bảo hành) mà không cần phải đăng xuất.
* **Cách vẽ chuẩn:** Vẽ mũi tên nét liền có đầu tam giác rỗng từ `Customer` trỏ về `Guest`. Nhờ đó, bạn không cần phải nối dây chằng chịt từ `Customer` sang các chức năng của `Guest` nữa, sơ đồ sẽ sạch đẹp 100%!

---

## III. 5 USE CASE CỐT LÕI (NGHIỆP VỤ XƯƠNG SỐNG CỦA HỆ THỐNG)

| Mã UC | Tên Use Case chuẩn (Động từ + Danh từ) | Actor chính | Actor phụ | Giá trị nghiệp vụ tạo ra | Quan hệ đặc biệt |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **UC-01** | **Mua sắm & Đặt hàng trực tuyến** *(Online Shopping & Order Placement)* | Customer | Admin | Tạo đơn hàng, trừ tồn kho nguyên tử, thanh toán đa kênh (COD, VietQR, Công nợ), cấp bảo hành. | `<<include>>` Cấp mã BH Laser tuần tự |
| **UC-02** | **Tra cứu & Thẩm định Bảo hành Laser** *(Laser Warranty Verification & Claim)* | Guest / Customer | Admin | Tra cứu công khai nón vợt; Khách gửi yêu cầu bảo hành online; Admin thẩm định kết quả từ hãng. | Không có |
| **UC-03** | **Dịch vụ Kỹ thuật Căng cước Vợt** *(Racket Stringing Service Management)* | Customer | Admin | Khách đặt lịch chọn cước (BG65, BG80...), mức cân (lbs); Admin tiếp nhận và cập nhật tiến độ. | Không có |
| **UC-04** | **Phát hành & Xuất Hóa đơn Điện tử DOCX** *(E-Invoice Issuance & DOCX Export)* | Customer | Admin | Sinh hóa đơn định dạng Word `.docx` chuẩn FRS, có QR code thanh toán và mã định danh duy nhất. | `<<extend>>` từ UC-01 Đặt hàng |
| **UC-05** | **Giám sát Chỉ huy & Báo cáo PnL** *(Command Center & Financial PnL)* | Admin | *(Không)* | Admin phân tích doanh thu thuần, giá vốn hàng bán COGS, lợi nhuận gộp và quản lý kho hàng. | Không có |

---

## IV. CÁCH VẼ SƠ ĐỒ TỪNG BƯỚC (STEP-BY-STEP DRAWING GUIDE)

Khi vẽ trên giấy, bảng hoặc phần mềm vẽ (Draw.io, StarUML, Visual Paradigm), bạn làm đúng theo **5 bước** sau:

### Bước 1: Vẽ Ranh giới hệ thống (System Boundary)
* Vẽ một **hình chữ nhật lớn** ở giữa trang giấy.
* Đặt tên hệ thống ở góc trên cùng bên trong hình chữ nhật: **"Hệ Thống Quản Lý & Kinh Doanh Badminton Shop"**.
* *Quy tắc bất di bất dịch:*
  - **Use Case (hình Elip)**: BẮT BUỘC nằm BÊN TRONG hình chữ nhật.
  - **Actor (hình Người que)**: BẮT BUỘC nằm BÊN NGOÀI hình chữ nhật.

### Bước 2: Vẽ các Actor (Hình người que)
* **Bên trái (Người dùng đầu cuối):**
  - Vẽ người que `Khách vãng lai (Guest)` ở phía trên bên trái.
  - Vẽ người que `Khách hàng (Customer)` ở phía dưới bên trái.
  - Kẻ mũi tên nét liền có đầu hình tam giác rỗng từ `Customer` chỉ lên `Guest` (ký hiệu kế thừa).
* **Bên phải (Người vận hành):**
  - Vẽ người que `Quản trị viên (Admin)` ở bên phải hình chữ nhật.

### Bước 3: Vẽ 5 hình Elip (Use Case) bên trong ranh giới
* Sắp xếp 5 hình Elip theo chiều dọc từ trên xuống dưới:
  1. `(UC-01: Mua sắm & Đặt hàng trực tuyến)`
  2. `(UC-02: Tra cứu & Thẩm định bảo hành laser)`
  3. `(UC-03: Dịch vụ kỹ thuật căng cước vợt)`
  4. `(UC-04: Phát hành & Xuất hóa đơn DOCX)`
  5. `(UC-05: Giám sát tài chính & Báo cáo PnL)`
* *Lưu ý tên Use Case:* Luôn bắt đầu bằng **Động từ** (Mua sắm, Tra cứu, Đặt lịch, Phát hành, Giám sát), không dùng danh từ cộc lốc!

### Bước 4: Nối đường liên kết (Association Lines)
* Dùng **đường nét liền thẳng (Solid Line)**, KHÔNG có mũi tên:
  - Nối `Guest` với `(UC-02: Tra cứu & Thẩm định bảo hành laser)`.
  - Nối `Customer` với `(UC-01)`, `(UC-03)`, `(UC-04)`. *(Nhờ kế thừa, Customer tự động có quyền dùng UC-02 của Guest)*.
  - Nối `Admin` với `(UC-01: Duyệt đơn)`, `(UC-02: Thẩm định)`, `(UC-03: Tiếp nhận căng vợt)`, `(UC-04: Ký duyệt HĐ)`, `(UC-05: Giám sát PnL)`.

### Bước 5: Kẻ quan hệ phụ thuộc nội bộ (`<<include>>` và `<<extend>>`)
* **Quan hệ `<<include>>` (Bắt buộc):**
  - Vẽ thêm hình Elip con: `(Cấp mã bảo hành Laser độc bản)`.
  - Kẻ mũi tên nét đứt từ `(UC-01: Mua sắm & Đặt hàng)` trỏ sang `(Cấp mã bảo hành Laser độc bản)`.
  - Ghi nhãn `<<include>>` trên đường nét đứt.
  - *Ý nghĩa:* Khi khách chốt đơn hàng vợt, hệ thống **bắt buộc** phải tự động sinh mã `BH000001` và `APAC0001`.
* **Quan hệ `<<extend>>` (Mở rộng / Tùy chọn):**
  - Kẻ mũi tên nét đứt từ `(UC-04: Xuất hóa đơn DOCX)` trỏ về `(UC-01: Mua sắm & Đặt hàng)`.
  - Ghi nhãn `<<extend>>` trên đường nét đứt.
  - *Ý nghĩa:* Sau khi đặt hàng, khách có thể tùy chọn yêu cầu xuất hóa đơn đỏ DOCX (không bắt buộc đối với mọi đơn hàng).

---

## V. MÃ NGUỒN PLANTUML CHUẨN ĐỂ XUẤT ẢNH NỘP BÀI

Bạn có thể copy toàn bộ đoạn mã dưới đây dán vào trang web [planttext.com](https://www.planttext.com/) hoặc [plantuml.com](https://www.plantuml.com/plantuml/uml/) để tải về ngay ảnh sơ đồ chuẩn chỉ:

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
skinparam roundcorner 12
skinparam shadowing true
skinparam handwritten false
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 13

skinparam actor {
    BackgroundColor #E0F2FE
    BorderColor #0284C7
}

skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #0F172A
    ArrowColor #2563EB
}

actor "Khách vãng lai\n(Guest)" as Guest
actor "Khách hàng thành viên\n(Customer)" as Customer
actor "Quản trị viên\n(Admin)" as Admin

' Quan hệ kế thừa Actor
Customer --|> Guest

rectangle "Hệ Thống Quản Lý & Kinh Doanh Badminton Shop" {
    usecase "UC-01: Mua sắm & Đặt hàng trực tuyến" as UC1 #F8FAFC
    usecase "UC-02: Tra cứu & Thẩm định Bảo hành Laser" as UC2 #F8FAFC
    usecase "UC-03: Dịch vụ Kỹ thuật Căng cước Vợt" as UC3 #F8FAFC
    usecase "UC-04: Quản lý & Xuất Hóa đơn Điện tử DOCX" as UC4 #F8FAFC
    usecase "UC-05: Giám sát Chỉ huy & Báo cáo Tài chính PnL" as UC5 #FEF3C7

    usecase "Cấp mã bảo hành Laser\n(BH000001, APAC0001...)" as SubWarranty #EFF6FF
}

' Đường liên kết của Khách vãng lai
Guest -- UC2

' Đường liên kết của Khách hàng
Customer -- UC1
Customer -- UC3
Customer -- UC4

' Đường liên kết của Quản trị viên
UC1 -- Admin
UC2 -- Admin
UC3 -- Admin
UC4 -- Admin
UC5 -- Admin

' Quan hệ phụ thuộc
UC1 ..> SubWarranty : <<include>>
UC4 ..> UC1 : <<extend>>

note right of UC5
  Chỉ dành riêng cho Admin:
  Phân tích Doanh thu,
  Giá vốn COGS và Tỷ suất Lợi nhuận
end note

note bottom of SubWarranty
  Quy tắc tự động sinh mã
  tuần tự tuyệt đối khi thanh toán
end note
@enduml
```

---

## VI. HƯỚNG DẪN VẼ TRÊN DRAW.IO (DIAGRAMS.NET) TRONG 3 PHÚT

1. Truy cập [app.diagrams.net](https://app.diagrams.net/).
2. Chọn thư viện **UML** ở cột công cụ bên trái:
   - Kéo đối tượng **Actor** vào canvas, đặt tên `Guest`, `Customer`, `Admin`.
   - Kéo khối **Container / Rectangle** ra giữa làm Ranh giới hệ thống, kéo dãn và gõ tên hệ thống.
   - Kéo 5 hình **Use Case (Elip)** xếp thẳng hàng bên trong khung chữ nhật.
3. Nối dây:
   - Dùng công cụ **Line** kéo từ Actor tới mép của hình Elip Use Case.
   - Với quan hệ kế thừa: chọn mũi tên loại `Is-A (Triangle hollow)`.
   - Với quan hệ `<<include>>` / `<<extend>>`: chọn đường `Dashed Line` (nét đứt) có mũi tên mở, nhấp đúp vào đường vẽ để gõ chữ `<<include>>` hoặc `<<extend>>`.
4. Xuất file: Chọn **File -> Export as -> PNG (hoặc PDF)** để chèn vào báo cáo Word đồ án.

---

## VII. BỘ KỊCH BẢN TRẢ LỜI PHẢN BIỆN KHI THẦY GIÁO VẤN ĐÁP

### Câu hỏi 1 của Thầy: *"Tại sao hệ thống của em nhiều chức năng như vậy mà sơ đồ tổng quát chỉ có 5 Use Case?"*
* **Cách trả lời đạt điểm 10:**  
  *"Thưa Thầy, theo đúng chuẩn phân tích UML 2.5 và tài liệu Kỹ nghệ Phần mềm của Alistair Cockburn, sơ đồ Use Case tổng quát phải ở **mức độ mục tiêu nghiệp vụ (Sea-level Business Goals)** — tức là chu trình đem lại giá trị hoàn chỉnh cho người dùng và doanh nghiệp. Nếu vẽ các thao tác như Thêm giỏ hàng, Đổi mật khẩu, Tìm kiếm... thì đó chỉ là các hàm CRUD vụn vặt (Fish-level) thuộc về các bước thực hiện bên trong (Sub-steps) của Use Case Mua sắm. Em cô đọng vào 5 Use Case xương sống đặc thù của ngành kinh doanh cầu lông gồm: Mua hàng kèm cấp BH Laser tự động, Tra cứu thẩm định bảo hành, Dịch vụ kỹ thuật căng cước, Hóa đơn điện tử FRS và Báo cáo tài chính PnL."*

### Câu hỏi 2 của Thầy: *"Chức năng Đăng nhập / Đăng ký của em nằm ở đâu sao không thấy trên sơ đồ?"*
* **Cách trả lời đạt điểm 10:**  
  *"Thưa Thầy, theo chuẩn kỹ nghệ phần mềm hiện đại, Đăng nhập không bao giờ được coi là một Use Case nghiệp vụ độc lập, vì người dùng vào website không bao giờ có mục đích 'chỉ để đăng nhập rồi đi ra'. Đăng nhập đóng vai trò là **Tiền điều kiện (Pre-condition)** bắt buộc trước khi Customer thực hiện Use Case Đặt hàng hoặc Đặt lịch căng vợt. Riêng thao tác Đăng ký tài khoản mới là một bước chuyển đổi trạng thái từ Guest thành Customer."*

### Câu hỏi 3 của Thầy: *"Tại sao lại có mũi tên từ Customer chỉ vào Guest?"*
* **Cách trả lời đạt điểm 10:**  
  *"Thưa Thầy, đây là quan hệ Kế thừa (Generalization) giữa các Actor trong UML. Khách hàng thành viên kế thừa toàn bộ vai trò của Khách vãng lai: Khách hàng vẫn có quyền xem sản phẩm, tra cứu bảo hành mà không cần đăng xuất. Việc thể hiện kế thừa giúp sơ đồ tinh gọn, tránh việc phải kéo thêm các đường dây trùng lặp từ Customer đến các chức năng của Guest."*

### Câu hỏi 4 của Thầy: *"Tại sao Cấp mã bảo hành Laser lại có quan hệ `<<include>>` với Mua sắm & Đặt hàng?"*
* **Cách trả lời đạt điểm 10:**  
  *"Thưa Thầy, `<<include>>` thể hiện một hành vi bắt buộc phải diễn ra như một phần tất yếu của Use Case chính. Trong hệ thống Badminton Shop, ngay khi đơn hàng hoàn tất thanh toán, hệ thống sẽ tự động kích hoạt logic sinh mã bảo hành điện tử tuần tự tuyệt đối (ví dụ `BH000001` và mã serial nón vợt `APAC0001`) và gán vào chi tiết đơn hàng mà không cần người dùng hay admin phải thao tác thêm bằng tay."*

