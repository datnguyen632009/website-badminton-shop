# -*- coding: utf-8 -*-
import zlib
import base64
import string
import urllib.request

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

code_h6 = '''@startuml
left to right direction
skinparam packageStyle rectangle
skinparam shadowing false
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam nodesep 25
skinparam ranksep 80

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

actor "Quản trị viên\\n(Admin)" as Admin

rectangle "Quản trị Hệ thống (Admin Operations)" as System {
    usecase "Quản lý Danh mục & Thương hiệu" as UC_Cat
    usecase "Quản lý 100 Sản phẩm & Thông số thực chiến" as UC_SP
    usecase "Quản lý Kho hàng & Nhập kho Nhà cung cấp" as UC_Kho
    usecase "Quản lý & Cập nhật Trạng thái Đơn hàng" as UC_Don
    usecase "Quản lý Người dùng & Phân quyền hệ thống" as UC_User
    usecase "Thẩm định Kỹ thuật & Xử lý Bảo hành Laser" as UC_Laser
    usecase "Tiếp nhận & Cập nhật Tiến độ Căng cước Vợt" as UC_String
    usecase "Quản lý Khách hàng 360 & Cấp hạn mức Công nợ" as UC_Customer
    usecase "Quản lý Voucher & Chương trình Khuyến mãi" as UC_Voucher
    usecase "Báo cáo PnL & Giám sát Chỉ huy Cockpit" as UC_PnL
}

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

@enduml'''

render_diagram(code_h6, 'test_h6.png')
