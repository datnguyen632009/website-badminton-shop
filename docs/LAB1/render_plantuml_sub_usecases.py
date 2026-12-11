# -*- coding: utf-8 -*-
import zlib
import base64
import string
import urllib.request
import os

def plantuml_encode(text):
    zlibbed = zlib.compress(text.encode('utf-8'))[2:-4]
    plantuml_alphabet = string.digits + string.ascii_uppercase + string.ascii_lowercase + '-_'
    b64_alphabet = string.ascii_uppercase + string.ascii_lowercase + string.digits + '+/'
    b64 = base64.b64encode(zlibbed).decode('ascii')
    res = ''
    for ch in b64:
        if ch == '=': continue
        idx = b64_alphabet.index(ch)
        res += plantuml_alphabet[idx]
    return res

def render_diagram(code, out_path):
    enc = plantuml_encode(code)
    url = f'http://www.plantuml.com/plantuml/png/{enc}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp:
        data = resp.read()
        with open(out_path, 'wb') as f:
            f.write(data)
        print(f'Rendered SUCCESS: {out_path} ({len(data)} bytes)')

SKINPARAM_BLACK = '''
skinparam packageStyle rectangle
skinparam shadowing false
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam dpi 300

skinparam actor {
    BackgroundColor #FFFFFF
    BorderColor #000000
    FontColor #000000
    FontStyle bold
}

skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #000000
    FontColor #000000
    ArrowColor #000000
    ArrowThickness 1.5
}

skinparam rectangle {
    BackgroundColor #FFFFFF
    BorderColor #000000
    FontColor #000000
    BorderThickness 1.5
}

skinparam arrow {
    Color #000000
    FontColor #000000
}
'''

DIAGRAMS = {
    # 1. HÌNH 6: QUẢN TRỊ HỆ THỐNG (ADMIN OPERATIONS)
    # Bố cục 2 cột quản trị đối xứng, có include từ Nhập kho sang Sản phẩm
    'docs/hinh_6_usecase_quan_tri.png': f'''@startuml
left to right direction
{SKINPARAM_BLACK}

actor "Quản trị viên\\n(Admin)" as Admin

rectangle "Quản trị Hệ thống (Admin Operations)" as System {{
    package "Vận hành Kinh doanh & Kho" as Pkg1 {{
        usecase "Quản lý Danh mục & Thương hiệu" as UC_Cat
        usecase "Quản lý 100 Sản phẩm & Thông số thực chiến" as UC_SP
        usecase "Quản lý Kho hàng & Nhập kho Nhà cung cấp" as UC_Kho
        usecase "Quản lý & Cập nhật Trạng thái Đơn hàng" as UC_Don
        usecase "Quản lý Người dùng & Phân quyền hệ thống" as UC_User
    }}

    package "Dịch vụ Kỹ thuật & Báo cáo PnL" as Pkg2 {{
        usecase "Thẩm định Kỹ thuật & Xử lý Bảo hành Laser" as UC_Laser
        usecase "Tiếp nhận & Cập nhật Tiến độ Căng cước Vợt" as UC_String
        usecase "Quản lý Khách hàng 360 & Cấp hạn mức Công nợ" as UC_Customer
        usecase "Quản lý Voucher & Chương trình Khuyến mãi" as UC_Voucher
        usecase "Báo cáo PnL & Giám sát Chỉ huy Cockpit" as UC_PnL
    }}
}}

Admin -- UC_Cat
Admin -- UC_SP
Admin -- UC_Kho
Admin -- UC_Don
Admin -- UC_User
Admin -- UC_Laser
Admin -- UC_String
Admin -- UC_Customer
Admin -- UC_Voucher
Admin -- UC_PnL

UC_Kho ..> UC_SP : <<include>>

@enduml''',

    # 2. HÌNH 7: MUA HÀNG & GIỎ HÀNG TRỰC TUYẾN
    'docs/hinh_7_usecase_mua_hang.png': f'''@startuml
left to right direction
{SKINPARAM_BLACK}

actor "Khách hàng\\n(Customer)" as Customer

rectangle "Mua hàng & Giỏ hàng Trực tuyến" as System {{
    usecase "Mua hàng online" as UC_Buy
    usecase "Đăng nhập tài khoản" as UC_Login
    usecase "Chọn vợt & thông số thực chiến" as UC_Select
    usecase "Quản lý Giỏ hàng & Số lượng" as UC_Cart
    usecase "Nhập thông tin giao hàng" as UC_Shipping
    usecase "Thanh toán (COD / VietQR / Công nợ)" as UC_Pay
    usecase "Tự động cấp mã Bảo hành Laser FRS" as UC_Laser
    usecase "Áp dụng Voucher giảm giá" as UC_Voucher
    usecase "Đánh giá & Chấm sao sản phẩm" as UC_Review
}}

Customer -- UC_Buy
Customer -- UC_Review

UC_Buy ..> UC_Login : <<include>>
UC_Buy ..> UC_Select : <<include>>
UC_Buy ..> UC_Cart : <<include>>
UC_Buy ..> UC_Shipping : <<include>>
UC_Buy ..> UC_Pay : <<include>>
UC_Buy ..> UC_Laser : <<include>>

UC_Voucher ..> UC_Buy : <<extend>>
UC_Review ..> UC_Buy : <<extend>>

@enduml''',

    # 3. HÌNH 8: DỊCH VỤ CĂNG CƯỚC VỢT THEO LBS
    'docs/hinh_8_usecase_cang_cuoc.png': f'''@startuml
left to right direction
{SKINPARAM_BLACK}

actor "Khách hàng\\n(Customer)" as Customer
actor "Quản trị viên\\n(Admin)" as Admin

rectangle "Dịch vụ Kỹ thuật Căng cước Vợt theo lbs" as System {{
    usecase "Đặt lịch Dịch vụ Căng cước Vợt" as UC_Book
    usecase "Chọn loại dây cước (BG65 / BG80)" as UC_String
    usecase "Chọn lực căng lbs (20 - 30 lbs)" as UC_Lbs
    usecase "Chọn kiểu đan 4 nút Yonex" as UC_4Knot
    usecase "Chọn khung giờ hẹn bàn giao" as UC_Time
    
    usecase "Tiếp nhận & Cập nhật tiến độ đan vợt" as UC_Process
    usecase "Kiểm tra lực căng máy điện tử & Bàn giao" as UC_Check
}}

Customer -- UC_Book
Admin -- UC_Process

UC_Book ..> UC_Time : <<include>>
UC_Book ..> UC_4Knot : <<include>>
UC_Book ..> UC_Lbs : <<include>>
UC_Book ..> UC_String : <<include>>

UC_Process ..> UC_Check : <<include>>

@enduml''',

    # 4. HÌNH 9: BẢO HÀNH LASER & HÓA ĐƠN FRS
    'docs/hinh_9_usecase_bao_hanh_laser.png': f'''@startuml
left to right direction
{SKINPARAM_BLACK}

actor "Khách hàng\\n(Customer)" as Customer
actor "Quản trị viên\\n(Admin)" as Admin

rectangle "Bảo hành Laser & Hóa đơn Điện tử FRS" as System {{
    usecase "Tra cứu Serial Laser nón vợt (Công khai)" as UC_Lookup
    usecase "Xem chính sách bảo hành chính hãng" as UC_Policy
    usecase "Kiểm tra Serial Laser & Đại lý ủy quyền" as UC_Serial
    usecase "Gửi khiếu nại bảo hành online" as UC_Claim
    usecase "Xuất hóa đơn DOCX chuẩn FRS" as UC_Docx
    usecase "Thẩm định Kỹ thuật & Xử lý Bảo hành" as UC_Approve
    usecase "Cập nhật tiến độ thẩm định Laser FRS" as UC_UpdateStatus
}}

Customer -- UC_Lookup
Customer -- UC_Claim

UC_Lookup ..> UC_Policy : <<include>>
UC_Lookup ..> UC_Serial : <<include>>

UC_Claim ..> UC_Lookup : <<extend>>
UC_Docx ..> UC_Lookup : <<extend>>

Admin -- UC_Approve
UC_Approve ..> UC_UpdateStatus : <<include>>

@enduml''',

    # 5. HÌNH 10: XÁC THỰC & BẢO MẬT (ĐẦY ĐỦ 100% CƠ CHẾ BCRYPT & 5 LẦN SAI)
    'docs/hinh_10_usecase_dang_nhap.png': f'''@startuml
left to right direction
{SKINPARAM_BLACK}

actor "Người dùng\\n(User / Khách)" as User

rectangle "Xác thực & Bảo mật (Authentication)" as System {{
    usecase "Đăng nhập hệ thống" as UC_Login
    usecase "Đăng xuất tài khoản" as UC_Logout
    usecase "Đăng ký tài khoản mới" as UC_Register
    usecase "Quên mật khẩu & Nhận OTP" as UC_Forgot
    usecase "Kiểm thực BCrypt & Khóa tài khoản sau 5 lần sai" as UC_Security
}}

User -- UC_Login
User -- UC_Logout

UC_Login ..> UC_Security : <<include>>
UC_Logout ..> UC_Login : <<include>>

UC_Forgot ..> UC_Login : <<extend>>
UC_Register ..> UC_Login : <<extend>>

@enduml''',

    # 6. HÌNH 11: ĐĂNG KÝ THÀNH VIÊN (ĐẦY ĐỦ VÍ CÔNG NỢ)
    'docs/hinh_11_usecase_dang_ky.png': f'''@startuml
left to right direction
{SKINPARAM_BLACK}

actor "Khách vãng lai\\n(Guest)" as Guest

rectangle "Đăng ký Thành viên (Registration)" as System {{
    usecase "Đăng ký tài khoản" as UC_Reg
    usecase "Nhập thông tin cá nhân (Họ tên, SĐT, Email)" as UC_Info
    usecase "Kiểm thực mật khẩu BCrypt & Regex Email" as UC_Validate
    usecase "Kích hoạt & Phân quyền Customer" as UC_Activate
    usecase "Khởi tạo Ví công nợ mặc định (0đ)" as UC_Wallet
}}

Guest -- UC_Reg

UC_Reg ..> UC_Info : <<include>>
UC_Reg ..> UC_Validate : <<include>>
UC_Reg ..> UC_Activate : <<include>>
UC_Reg ..> UC_Wallet : <<include>>

@enduml'''
}

if __name__ == '__main__':
    for path, code in DIAGRAMS.items():
        render_diagram(code, path)
    print("HOÀN TẤT KẾT XUẤT 100% TRỌN BỘ 6 SƠ ĐỒ USE CASE PHÂN RÃ THEO ĐÚNG CHUẨN PLANTUML NÉT ĐEN MONOCHROME!")
