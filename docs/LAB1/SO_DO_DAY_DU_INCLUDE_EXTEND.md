# ĐẶC TẢ TOÀN DIỆN CÁC QUAN HỆ <<INCLUDE>> VÀ <<EXTEND>> CHO SƠ ĐỒ 20 USE CASES
> **Dự án:** WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP (USE CASE TỔNG QUÁT)  
> **Áp dụng cho:** Bản vẽ Draw.io 20 Use Cases của bạn  
> **Chuẩn UML 2.5:** Đầy đủ hướng mũi tên, điều kiện kích hoạt (Extension Points) và ý nghĩa nghiệp vụ

---

## I. NGUYÊN TẮC HƯỚNG MŨI TÊN CHUẨN UML 2.5 (BẮT BUỘC NHỚ ĐỂ BẢO VỆ)

```
1. QUAN HỆ <<include>> (Bao hàm bắt buộc):
   [Use Case Chính]  ────────────( Nét đứt <<include>> )────────────►  [Use Case Phụ]
   (Mũi tên chỉ TỪ CHÍNH SANG PHỤ: làm cái chính thì BẮT BUỘC PHẢI LÀM cái phụ)

2. QUAN HỆ <<extend>> (Mở rộng tùy chọn):
   [Use Case Mở Rộng]  ──────────( Nét đứt <<extend>> )─────────────►  [Use Case Gốc]
   (Mũi tên chỉ TỪ MỞ RỘNG VỀ LẠI GỐC: cái mở rộng chỉ thỉnh thoảng mới xảy ra khi có nhu cầu)
```

---

## II. MA TRẬN ĐẦY ĐỦ TẤT CẢ CÁC QUAN HỆ TRONG SƠ ĐỒ

### A. NHÓM QUAN HỆ `<<include>>` (BẮT BUỘC - 5 CẶP)

| STT | Use Case Nguồn (Bắt đầu) | Use Case Đích (Mũi tên trỏ tới) | Nhãn hiển thị | Ý nghĩa nghiệp vụ thuyết minh với Thầy |
| :---: | :--- | :--- | :---: | :--- |
| **INC-1** | `Quản lý Giỏ hàng & Đặt hàng online` | `Đăng nhập / Đăng xuất` | `<<include>>` | Khách xem hàng tự do, nhưng khi **chốt đơn thanh toán** thì hệ thống **bắt buộc** phải xác thực tài khoản. |
| **INC-2** | `Đặt lịch Dịch vụ Căng cước vợt` | `Đăng nhập / Đăng xuất` | `<<include>>` | Khách đặt lịch gửi vợt đan cước bắt buộc phải đăng nhập để lưu mã bảo hành và số điện thoại liên hệ. |
| **INC-3** | `Quản lý hồ sơ & Ví công nợ` | `Đăng nhập / Đăng xuất` | `<<include>>` | Xem thông tin cá nhân và số dư công nợ bắt buộc phải đăng nhập. |
| **INC-4** | `Quản lý Kho hàng & Nhập kho NCC` *(Cột phải)* | `Quản lý 100 Sản phẩm & Thông số` *(Cột phải)* | `<<include>>` | Khi Admin lập phiếu nhập kho vợt từ hãng (Yonex, Victor), hệ thống **bắt buộc** phải tự động tăng tồn kho và tính giá vốn COGS. |
| **INC-5** | `Báo cáo Tài chính PnL` *(Cột phải)* | `Quản lý & Cập nhật Đơn hàng` *(Cột phải)* | `<<include>>` | Để lập báo cáo lãi lỗ PnL, hệ thống **bắt buộc** phải tổng hợp doanh thu từ các đơn hàng đã thanh toán thành công. |

---

### B. NHÓM QUAN HỆ `<<extend>>` (TÙY CHỌN MỞ RỘNG - 4 CẶP)

*(Chú ý: Mũi tên nét đứt vẽ từ Use Case Mở Rộng trỏ NGƯỢC VỀ Use Case Gốc)*

| STT | Use Case Mở Rộng (Nguồn) | Use Case Gốc (Mũi tên trỏ VỀ) | Nhãn hiển thị | Điều kiện kích hoạt mở rộng (Extension Point) |
| :---: | :--- | :--- | :---: | :--- |
| **EXT-1** | `Theo dõi đơn hàng & Xuất hóa đơn DOCX` | `Quản lý Giỏ hàng & Đặt hàng online` | `<<extend>>` | Khi đơn hàng đặt thành công, nếu khách hàng hoặc kế toán **có nhu cầu lấy hóa đơn đỏ** thì mở rộng sang tính năng xuất file Word `.docx` chuẩn FRS. |
| **EXT-2** | `Đánh giá SP & Khiếu nại bảo hành` | `Theo dõi đơn hàng & Xuất hóa đơn DOCX` | `<<extend>>` | Sau khi đơn hàng đã giao thành công (Đã nhận hàng), khách hàng có thể **tùy chọn đánh giá** sao và viết nhận xét. |
| **EXT-3** | `Đánh giá SP & Khiếu nại bảo hành` | `Tra cứu bảo hành Laser & Xem chính sách` | `<<extend>>` | Khách hàng tra cứu mã laser nón vợt thấy còn bảo hành, **nếu vợt bị nứt gãy** thì tùy chọn kích hoạt gửi ảnh khiếu nại online. |
| **EXT-4** | `Quản lý danh sách yêu thích & AI Copilot` | `Tìm kiếm, lọc & Xem sản phẩm (360°)` | `<<extend>>` | Khi đang xem sản phẩm, người dùng có thể **tùy chọn nhờ AI Copilot tư vấn** độ cứng đũa vợt hoặc lưu vào danh sách Wishlist. |

---

## III. MÃ PLANTUML ĐẦY ĐỦ 100% CẢ CÁC ĐƯỜNG NÉT ĐỨT

Copy đoạn mã dưới đây dán vào [planttext.com](https://www.planttext.com/) để tải về ảnh hoàn chỉnh có đầy đủ đường nét đứt:

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
skinparam shadowing true
skinparam roundcorner 12
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12

skinparam actor {
    BackgroundColor #F8FAFC
    BorderColor #0284C7
    FontColor #0F172A
    FontStyle bold
}

skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #334155
    ArrowColor #2563EB
    ArrowThickness 1.2
}

' 1. Khai báo 3 Actors chuẩn
actor "Khách vãng lai\n(Guest)" as Guest
actor "Khách hàng\n(Customer)" as Customer
actor "Quản trị viên\n(Admin)" as Admin

Customer --|> Guest

' 2. Khung ranh giới hệ thống
rectangle "HỆ THỐNG WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP (USE CASE TỔNG QUÁT)" as System {

    ' Phân khu bên trái (Customer Portal)
    rectangle "Nhóm Chức năng Chung & Khách hàng (Customer Portal)" as BoxCustomer #F8FAFC {
        usecase "UC01: Đăng ký tài khoản" as UC01
        usecase "UC02: Tìm kiếm, lọc & Xem sản phẩm (360°)" as UC02
        usecase "UC03: Tra cứu bảo hành Laser & Chính sách" as UC03
        usecase "UC04: Đăng nhập / Đăng xuất" as UC04
        usecase "UC05: Quản lý hồ sơ & Ví công nợ" as UC05
        usecase "UC06: Quản lý yêu thích & AI Copilot" as UC06
        usecase "UC07: Quản lý giỏ hàng & Đặt hàng online" as UC07
        usecase "UC08: Đặt lịch Dịch vụ Căng cước vợt" as UC08
        usecase "UC09: Theo dõi đơn hàng & Xuất hóa đơn DOCX" as UC09
        usecase "UC10: Đánh giá SP & Khiếu nại bảo hành" as UC10
    }

    ' Phân khu bên phải (Admin Dashboard)
    rectangle "Nhóm Chức năng Vận hành & Quản trị (Admin Dashboard)" as BoxAdmin #F8FAFC {
        usecase "UC11: Quản lý Danh mục & Thương hiệu" as UC11
        usecase "UC12: Quản lý 100 Sản phẩm & Thông số" as UC12
        usecase "UC13: Quản lý Kho hàng & Nhập kho NCC" as UC13
        usecase "UC14: Quản lý & Cập nhật Đơn hàng" as UC14
        usecase "UC15: Thẩm định Kỹ thuật & BH Laser" as UC15
        usecase "UC16: Tiếp nhận & Cập nhật Căng cước" as UC16
        usecase "UC17: Quản lý Khách hàng 360 & Công nợ" as UC17
        usecase "UC18: Quản lý Voucher & Khuyến mãi" as UC18
        usecase "UC19: Báo cáo Tài chính PnL (COGS/Lãi gộp)" as UC19
        usecase "UC20: Giám sát Cockpit & Nhật ký Kiểm toán" as UC20
    }
}

' 3. Đường nối Actor
Guest -- UC01
Guest -- UC02
Guest -- UC03
Guest -- UC04

Customer -- UC04
Customer -- UC05
Customer -- UC06
Customer -- UC07
Customer -- UC08
Customer -- UC09
Customer -- UC10

UC04 -- Admin
UC11 -- Admin
UC12 -- Admin
UC13 -- Admin
UC14 -- Admin
UC15 -- Admin
UC16 -- Admin
UC17 -- Admin
UC18 -- Admin
UC19 -- Admin
UC20 -- Admin

' ========================================================
' 4. TOÀN BỘ CÁC QUAN HỆ <<INCLUDE>> (Nét đứt trỏ sang)
' ========================================================
UC07 ..> UC04 : <<include>>
UC08 ..> UC04 : <<include>>
UC05 ..> UC04 : <<include>>
UC13 ..> UC12 : <<include>>
UC19 ..> UC14 : <<include>>

' ========================================================
' 5. TOÀN BỘ CÁC QUAN HỆ <<EXTEND>> (Nét đứt trỏ ngược về)
' ========================================================
UC09 ..> UC07 : <<extend>>
UC10 ..> UC09 : <<extend>>
UC10 ..> UC03 : <<extend>>
UC06 ..> UC02 : <<extend>>

note bottom of Guest
<b>Ghi chú chuẩn bảo vệ đồ án:</b>
- Khách hàng (Customer) kế thừa toàn bộ Use Case của Khách vãng lai (Guest).
- Quản trị viên (Admin) kiểm soát toàn bộ Nhóm chức năng Vận hành & Quản trị.
- Đường nét đứt <<include>>: Hành động bắt buộc thực hiện kèm theo.
- Đường nét đứt <<extend>>: Tính năng mở rộng tùy chọn khi có nhu cầu.
end note
@enduml
```

