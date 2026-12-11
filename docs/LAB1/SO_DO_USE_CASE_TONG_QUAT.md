# SƠ ĐỒ USE CASE TỔNG QUÁT: 5 ĐẠI NGHIỆP VỤ CỐT LÕI (MAPPING TỪ 46 USE CASES)
> **Dự án:** Nền tảng Thương mại Điện tử & Dịch vụ Kỹ thuật Cầu Lông (Badminton Shop)  
> **Chuẩn thiết kế:** UML 2.5 / Business Value Stream Mapping (Alistair Cockburn Sea-Level)  
> **Cấu trúc Actor:** 3 Actors chuẩn hóa (`Guest`, `Customer`, `Admin`)

---

## I. MA TRẬN ÁNH XẠ (TRACEABILITY MATRIX): GOM 46 USE CASES VỀ 5 ĐẠI NGHIỆP VỤ

Để đáp ứng yêu cầu của Giảng viên hướng dẫn: *"Vẽ sơ đồ Use Case tổng quát 3-5 nghiệp vụ quan trọng nhưng phải bao quát toàn bộ 46 chức năng của hệ thống"*, bảng ma trận dưới đây chứng minh tính toàn vẹn 100%, không bỏ sót bất kỳ chức năng nào:

| Mã Macro UC | Tên Đại Nghiệp Vụ Tổng Quát | Danh sách Use Cases thành phần được gom cụm (Từ 46 UCs) | Actors tham gia | Giá trị nghiệp vụ tạo ra (Business Value) |
| :---: | :--- | :--- | :---: | :--- |
| **Nền tảng** | *Dịch vụ Xác thực & Bảo mật (Security & Pre-conditions)* | **UC01 - UC07** (Đăng ký, Đăng nhập, Đăng xuất, Quên MK, Đổi MK, Hồ sơ 360, Chuyển theme V1/V2). | Tất cả Actors | Đóng vai trò **Tiền điều kiện (Pre-conditions)** và dịch vụ nền tảng (Foundation Services), bảo vệ phiên làm việc. |
| **MACRO-01** | **Mua sắm & Đặt hàng trực tuyến** *(Online Shopping & Order Fulfillment)* | - **Phân hệ 2 (UC08 - UC16):** Duyệt 100 sản phẩm, xem đặc tính thực chiến, xoay ảnh 360°, Live Search, lọc đa tiêu chí, so sánh thông số, Wishlist, Đánh giá, AI Copilot.<br>- **Phân hệ 3 (UC17 - UC24):** Quản lý giỏ hàng, áp Voucher, Đặt hàng Checkout, Thanh toán COD/VietQR/Công nợ, Lịch sử đơn hàng, Hủy/Mua lại.<br>- **Phân hệ 6 (UC37):** Admin duyệt và cập nhật chu trình đơn hàng. | **Customer** (Chính)<br>**Admin** (Duyệt)<br>**Guest** (Kế thừa xem hàng) | Tạo ra giao dịch bán lẻ hoàn chỉnh: Khách chọn hàng -> Chốt giỏ -> Thanh toán -> Trừ kho tự động -> Sinh mã BH -> Admin giao hàng. |
| **MACRO-02** | **Tra cứu & Thẩm định Bảo hành Laser** *(Laser Warranty Verification & Claim)* | - **Phân hệ 5 (UC28):** Tra cứu công khai thời hạn BH theo mã khắc laser nón vợt.<br>- **Phân hệ 5 (UC29):** Khách gửi khiếu nại & ảnh thẩm định trực tuyến.<br>- **Phân hệ 5 (UC32):** Admin thẩm định kỹ thuật nứt/gãy và trả kết quả bảo hành từ hãng. | **Guest** (Tra cứu)<br>**Customer** (Khiếu nại)<br>**Admin** (Thẩm định) | Đảm bảo cam kết chính hãng: Cấp mã tuần tự (`BH000001`, `APAC0001`...), minh bạch nguồn gốc và xử lý bảo hành số hóa 100%. |
| **MACRO-03** | **Dịch vụ Kỹ thuật Căng cước Vợt** *(Racket Stringing Service Management)* | - **Phân hệ 5 (UC30):** Khách hàng đặt lịch chọn loại cước (Yonex BG65, BG80...), số lbs (sức căng), kiểu đan 2/4 nút.<br>- **Phân hệ 5 (UC31):** Admin tiếp nhận vợt, phân công thợ và cập nhật trạng thái hoàn thành. | **Customer** (Đặt lịch)<br>**Admin** (Thực hiện) | Cung cấp dịch vụ giá trị gia tăng đặc thù ngành cầu lông, biến website từ shop bán lẻ thành trung tâm kỹ thuật chuyên nghiệp. |
| **MACRO-04** | **Phát hành & Quản lý Hóa đơn Điện tử DOCX** *(E-Invoice Issuance & FRS Export)* | - **Phân hệ 4 (UC25):** Tra cứu hóa đơn điện tử công khai.<br>- **Phân hệ 4 (UC26):** Xuất hóa đơn ra tệp Microsoft Word `.docx` chuẩn FRS kèm mã QR.<br>- **Phân hệ 4 (UC27):** Quản lý dư nợ và lịch sử thanh toán công nợ.<br>- **Phân hệ 6 (UC38):** Admin phát hành, ký duyệt hóa đơn điện tử. | **Customer** (Tra cứu, tải file)<br>**Admin** (Phát hành, ký số) | Minh bạch tài chính doanh nghiệp, chuẩn hóa hóa đơn thương mại hợp thức cho doanh nghiệp/cá nhân, tích hợp ví công nợ. |
| **MACRO-05** | **Giám sát Chỉ huy & Quản trị Vận hành PnL** *(Command Center & PnL Operations)* | - **Phân hệ 6 (UC33):** Dashboard điều hành (Command Center Cockpit).<br>- **Phân hệ 6 (UC34):** Báo cáo tài chính PnL (Doanh thu thuần, Giá vốn COGS, Lợi nhuận gộp).<br>- **Phân hệ 6 (UC35, UC36):** Quản lý 100 sản phẩm & danh mục.<br>- **Phân hệ 6 (UC39, UC40):** Quản lý Nhà cung cấp & Nhập kho tự động tính giá vốn.<br>- **Phân hệ 6 (UC41, UC42):** Quản lý khuyến mãi, khách hàng 360 & cấp hạn mức nợ.<br>- **Phân hệ 6 (UC43 - UC46):** Ca kíp nhân viên, banner/tin tức, tin nhắn và nhật ký kiểm toán. | **Admin** (Duy nhất) | Đảm bảo năng lực vận hành thông suốt cho doanh nghiệp: Kiểm soát tài chính thời gian thực, quản lý chuỗi cung ứng và an ninh hệ thống. |

---

## II. SƠ ĐỒ USE CASE TỔNG QUÁT (PLANTUML CHUẨN ĐỒ ÁN)

Đoạn mã PlantUML dưới đây đã được tối ưu hóa giao diện đồ họa (da diện sắc nét, chia màu rõ ràng theo từng phân nhóm nghiệp vụ, các ghi chú quy tắc tự động sinh mã):

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
skinparam roundcorner 10
skinparam shadowing true
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 13

skinparam actor {
    BackgroundColor #E0F2FE
    BorderColor #0369A1
    FontColor #0C4A6E
    FontSize 14
    FontStyle bold
}

skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #1E293B
    ArrowColor #2563EB
    ArrowThickness 1.5
}

' ==========================================
' 1. KHAI BÁO 3 ACTORS CHUẨN HÓA
' ==========================================
actor "Khách vãng lai\n(Guest)" as Guest
actor "Khách hàng thành viên\n(Customer)" as Customer
actor "Quản trị viên\n(Admin)" as Admin

' Quan hệ kế thừa giữa các Actor: Customer kế thừa toàn bộ quyền của Guest
Customer --|> Guest

' ==========================================
' 2. RANH GIỚI HỆ THỐNG & 5 USE CASE CỐT LÕI
' ==========================================
rectangle "Hệ Thống Quản Lý & Kinh Doanh Cầu Lông (Badminton Shop)" {

    ' UC-01: Mua sắm & Đặt hàng
    usecase "<b>MACRO-01</b>\nMua sắm & Đặt hàng trực tuyến\n<i>(Gom UC08-UC19, UC21-UC24, UC37)</i>" as UC1 #F8FAFC
    usecase "Tự động cấp mã BH Laser\n(BH000001, APAC0001...)\n<i>(UC20)</i>" as SubWarranty #EFF6FF

    ' UC-02: Bảo hành
    usecase "<b>MACRO-02</b>\nTra cứu & Thẩm định Bảo hành Laser\n<i>(Gom UC28, UC29, UC32)</i>" as UC2 #F8FAFC

    ' UC-03: Dịch vụ Kỹ thuật Căng cước
    usecase "<b>MACRO-03</b>\nDịch vụ Kỹ thuật Căng cước Vợt\n<i>(Gom UC30, UC31)</i>" as UC3 #F8FAFC

    ' UC-04: Hóa đơn điện tử & Công nợ
    usecase "<b>MACRO-04</b>\nPhát hành & Quản lý Hóa đơn Điện tử DOCX\n<i>(Gom UC25, UC26, UC27, UC38)</i>" as UC4 #F8FAFC

    ' UC-05: Quản trị & Báo cáo PnL
    usecase "<b>MACRO-05</b>\nGiám sát Chỉ huy & Quản trị Vận hành PnL\n<i>(Gom UC33-UC36, UC39-UC46)</i>" as UC5 #FEF3C7
}

' ==========================================
' 3. ĐƯỜNG LIÊN KẾT GIỮA ACTOR VÀ USE CASE
' ==========================================

' Guest (Khách vãng lai)
Guest -- UC2 : "Tra cứu công khai"

' Customer (Khách hàng thành viên)
Customer -- UC1 : "Đặt hàng & Thanh toán"
Customer -- UC2 : "Gửi yêu cầu thẩm định"
Customer -- UC3 : "Đặt lịch căng cước"
Customer -- UC4 : "Xem & Xuất file DOCX"

' Admin (Quản trị viên)
UC1 -- Admin : "Duyệt & Xử lý đơn"
UC2 -- Admin : "Thẩm định kết quả hãng"
UC3 -- Admin : "Tiếp nhận & Căng vợt"
UC4 -- Admin : "Phát hành & Ký số"
UC5 -- Admin : "Kiểm soát tài chính & Kho"

' ==========================================
' 4. QUAN HỆ NỘI BỘ (INCLUDE / EXTEND)
' ==========================================
UC1 ..> SubWarranty : <<include>>
UC4 ..> UC1 : <<extend>>

' ==========================================
' 5. GHI CHÚ CHUYÊN MÔN (BA NOTES)
' ==========================================
note top of SubWarranty
  <b>Logic Nghiệp vụ Tuần tự:</b>
  Khi đơn hàng thanh toán thành công,
  hệ thống kích hoạt Transaction atomic:
  - Cấp mã phiếu BH toàn cục: BH000001, BH000002...
  - Cấp serial laser theo hãng: APAC0001, YNEX0001...
end note

note right of UC5
  <b>Trung tâm chỉ huy Cockpit:</b>
  - Phân tích PnL (Doanh thu - COGS = Lợi nhuận)
  - Quản lý 100 sản phẩm, Nhập kho NCC
  - Kiểm toán bảo mật hệ thống
end note

note left of Customer
  <b>Kế thừa (Generalization):</b>
  Customer thừa hưởng toàn bộ quyền
  của Guest (Duyệt 100 vợt, xoay 360°,
  tìm kiếm thông minh) mà không cần đăng xuất.
end note
@enduml
```

---

## III. HƯỚNG DẪN BẢO VỆ ĐỒ ÁN VỚI THẦY CÔ (KỊCH BẢN THUYẾT MINH)

Khi đứng trước Hội đồng chấm đồ án hoặc Thầy giáo hướng dẫn, bạn hãy trình bày theo 3 luận điểm vàng sau:

### Luận điểm 1: Tại sao từ 46 chức năng lại gom thành 5 Use Case?
> *"Thưa Thầy/Cô, một lỗi rất phổ biến khi sinh viên vẽ sơ đồ Use Case là biến nó thành sơ đồ cây thư mục (Menu) với 40-50 thao tác CRUD rời rạc. Theo chuẩn phân tích hướng đối tượng UML 2.5 và phương pháp Sea-level của tác giả Alistair Cockburn, Use Case tổng quát phải đại diện cho một **chuỗi giá trị nghiệp vụ hoàn chỉnh (Business Value Stream)**. Em đã gom 46 Use Cases thành 5 Đại nghiệp vụ cốt lõi, trong đó các thao tác như xem ảnh 360 độ, giỏ hàng, áp voucher... chính là các bước con (Sub-steps) thuộc về Đại nghiệp vụ Mua sắm & Đặt hàng."*

### Luận điểm 2: Tại sao Phân hệ 1 (Đăng nhập, Đăng ký) không vẽ thành Use Case chính?
> *"Thưa Thầy/Cô, hành động Đăng nhập không bao giờ mang lại giá trị nghiệp vụ trực tiếp cho người dùng (không ai mở website chỉ để đăng nhập rồi thoát ra). Do đó, trong thiết kế BA chuyên nghiệp, Phân hệ 1 đóng vai trò là **Hạ tầng bảo mật & Tiền điều kiện (Security Infrastructure & Pre-conditions)** cho các Use Case khác, giúp sơ đồ Use Case tổng quát tập trung 100% vào nghiệp vụ kinh doanh cốt lõi của cửa hàng cầu lông."*

### Luận điểm 3: Giải thích mối quan hệ `<<include>>` và `<<extend>>`
> - **Mối quan hệ `<<include>>` từ Đặt hàng sang Cấp mã bảo hành laser:** Khi khách hoàn tất thanh toán đơn hàng có vợt cầu lông, hệ thống **bắt buộc** phải tự động tạo mã bảo hành tuần tự (`BH000001`, `APAC0001`...) gán vào đơn hàng. Do đó đây là quan hệ bao hàm bắt buộc (`<<include>>`).
> - **Mối quan hệ `<<extend>>` từ Xuất hóa đơn DOCX về Đặt hàng:** Sau khi đặt hàng thành công, việc xuất hóa đơn điện tử định dạng Word `.docx` chuẩn FRS là một tính năng mở rộng tùy chọn theo nhu cầu của khách hàng/kế toán doanh nghiệp, không bắt buộc đối với mọi đơn hàng thông thường, nên được thiết kế dưới dạng mở rộng (`<<extend>>`).

