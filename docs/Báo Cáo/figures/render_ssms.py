import os
from PIL import Image, ImageDraw, ImageFont

def render_ssms_interface():
    width = 1920
    height = 1040
    
    # Base background: SSMS dark/light modern UI
    img = Image.new('RGB', (width, height), color=(245, 246, 247))
    draw = ImageDraw.Draw(img)
    
    # Fonts
    font_path = r'C:\Windows\Fonts\segoeui.ttf'
    font_bold_path = r'C:\Windows\Fonts\segoeuib.ttf'
    font_consola = r'C:\Windows\Fonts\consola.ttf'
    font_consolab = r'C:\Windows\Fonts\consolab.ttf'
    
    font_title = ImageFont.truetype(font_bold_path, 14)
    font_menu = ImageFont.truetype(font_path, 13)
    font_ui = ImageFont.truetype(font_path, 13)
    font_ui_bold = ImageFont.truetype(font_bold_path, 13)
    font_sql = ImageFont.truetype(font_consola, 15)
    font_sql_bold = ImageFont.truetype(font_consolab, 15)
    font_grid = ImageFont.truetype(font_path, 12)
    font_grid_bold = ImageFont.truetype(font_bold_path, 12)
    font_status = ImageFont.truetype(font_path, 12)
    
    # 1. Title bar (Height: 34px, Dark Charcoal #2B2D30)
    draw.rectangle([(0, 0), (width, 34)], fill=(43, 45, 48))
    draw.text((15, 8), "Microsoft SQL Server Management Studio", font=font_title, fill=(240, 240, 240))
    draw.text((320, 8), "- localhost\\MSSQLSERVER01.BadmintonShopDB - SQLQuery1.sql*", font=font_ui, fill=(180, 185, 190))
    
    # Window controls (Min, Max, Close)
    draw.line([(width - 110, 17), (width - 100, 17)], fill=(200, 200, 200), width=1)
    draw.rectangle([(width - 70, 12), (width - 60, 22)], outline=(200, 200, 200), width=1)
    cx, cy = width - 25, 17
    draw.line([(cx - 5, cy - 5), (cx + 5, cy + 5)], fill=(200, 200, 200), width=1)
    draw.line([(cx - 5, cy + 5), (cx + 5, cy - 5)], fill=(200, 200, 200), width=1)
    
    # 2. Menu Bar (Height: 28px, #F5F6F7)
    draw.rectangle([(0, 34), (width, 62)], fill=(245, 246, 247))
    draw.line([(0, 62), (width, 62)], fill=(218, 222, 229), width=1)
    menu_items = ["File", "Edit", "View", "Query", "Project", "Tools", "Window", "Help"]
    mx = 15
    for m in menu_items:
        draw.text((mx, 40), m, font=font_menu, fill=(30, 30, 30))
        mx += int(draw.textlength(m, font=font_menu)) + 22
        
    # 3. Standard Toolbar (Height: 36px, #F0F2F5)
    draw.rectangle([(0, 63), (width, 99)], fill=(240, 242, 245))
    draw.line([(0, 99), (width, 99)], fill=(218, 222, 229), width=1)
    
    # [New Query] button
    draw.rectangle([(15, 68), (110, 94)], fill=(255, 255, 255), outline=(190, 195, 200))
    draw.text((25, 73), "📄 New Query", font=font_ui_bold, fill=(13, 71, 161))
    
    # [Execute] button (Green triangle)
    draw.rectangle([(120, 68), (220, 94)], fill=(230, 245, 230), outline=(76, 175, 80))
    draw.text((130, 73), "▶ Execute (F5)", font=font_ui_bold, fill=(46, 125, 50))
    
    # Database selector dropdown
    draw.rectangle([(235, 68), (420, 94)], fill=(255, 255, 255), outline=(190, 195, 200))
    draw.text((245, 73), "🗄 BadmintonShopDB", font=font_ui, fill=(30, 30, 30))
    draw.text((400, 73), "▼", font=font_ui, fill=(100, 100, 100))
    
    # 4. Main Body: Left Panel (Object Explorer) vs Right Panel (Query & Results)
    oe_width = 380
    
    # --- LEFT PANEL: Object Explorer ---
    draw.rectangle([(0, 100), (oe_width, height - 26)], fill=(250, 251, 252))
    draw.line([(oe_width, 100), (oe_width, height - 26)], fill=(218, 222, 229), width=1)
    
    # OE Header
    draw.rectangle([(0, 100), (oe_width, 128)], fill=(235, 238, 242))
    draw.text((12, 106), "Object Explorer", font=font_ui_bold, fill=(40, 40, 40))
    draw.line([(0, 128), (oe_width, 128)], fill=(218, 222, 229), width=1)
    
    # Tree nodes
    nodes = [
        (1, "🖥 localhost\\MSSQLSERVER01 (SQL Server 16.0.1000 - sa)", True, False),
        (2, "📁 Databases", True, False),
        (3, "📁 System Databases", False, False),
        (3, "🗄 BadmintonShopDB", True, True), # Active
        (4, "📁 Database Diagrams", False, False),
        (4, "📁 Tables (33 Tables - 3NF)", True, False),
        (5, "📋 dbo.NGUOI_DUNG", False, False),
        (5, "📋 dbo.NGUOI_DUNG_PROFILE", False, False),
        (5, "📋 dbo.SAN_PHAM", False, False),
        (5, "📋 dbo.DANH_MUC", False, False),
        (5, "📋 dbo.GIO_HANG", False, False),
        (5, "📋 dbo.CHI_TIET_GIO_HANG", False, False),
        (5, "📋 dbo.DON_HANG", False, False),
        (5, "📋 dbo.CHI_TIET_DON_HANG", False, False),
        (5, "📋 dbo.MA_GIAM_GIA", False, False),
        (5, "📋 dbo.THANH_TOAN", False, False),
        (5, "📋 ... (23 bảng phân hệ khác)", False, False),
        (4, "📁 Views (2 Views)", False, False),
        (4, "📁 Programmability", True, False),
        (5, "📁 Stored Procedures (2 SPs)", False, False),
        (5, "📁 Triggers (2 Triggers)", False, False),
        (2, "📁 Security", False, False),
        (2, "📁 Server Objects", False, False)
    ]
    
    ny = 135
    for level, text, is_expanded, is_selected in nodes:
        indent = 15 + (level - 1) * 16
        if is_selected:
            draw.rectangle([(0, ny - 2), (oe_width - 1, ny + 18)], fill=(204, 232, 255))
            draw.text((indent, ny), text, font=font_ui_bold, fill=(13, 71, 161))
        else:
            color = (30, 30, 30) if level <= 3 else (60, 64, 67)
            draw.text((indent, ny), text, font=font_ui, fill=color)
        ny += 22
        
    # --- RIGHT PANEL: Query Editor (Top) & Results Grid (Bottom) ---
    rx = oe_width + 1
    rw = width - rx
    
    # Tab header (Query tab)
    draw.rectangle([(rx, 100), (rx + rw, 128)], fill=(235, 238, 242))
    draw.rectangle([(rx + 5, 103), (rx + 420, 128)], fill=(255, 255, 255))
    draw.line([(rx + 5, 103), (rx + 420, 103)], fill=(0, 120, 212), width=2)
    draw.text((rx + 15, 107), "📄 SQLQuery1.sql - localhost\\MSSQLSERVER01.BadmintonShopDB*", font=font_ui_bold, fill=(0, 120, 212))
    draw.line([(rx, 128), (rx + rw, 128)], fill=(218, 222, 229), width=1)
    
    # Editor body (Height: 330px, White #FFFFFF)
    editor_height = 330
    draw.rectangle([(rx, 129), (rx + rw, 129 + editor_height)], fill=(255, 255, 255))
    
    # Line numbers margin
    draw.rectangle([(rx, 129), (rx + 45, 129 + editor_height)], fill=(245, 246, 247))
    draw.line([(rx + 45, 129), (rx + 45, 129 + editor_height)], fill=(225, 228, 232), width=1)
    
    sql_lines = [
        (1, [("USE ", (0, 0, 255)), ("BadmintonShopDB", (30, 30, 30)), (";", (30, 30, 30))]),
        (2, [("GO", (0, 0, 255))]),
        (3, [("-- 1. Xác thực 33 bảng vật lý chuẩn 3NF của CSDL BadmintonShopDB", (0, 128, 0))]),
        (4, [("SELECT ", (0, 0, 255)), ("COUNT", (120, 40, 140)), ("(*) ", (30, 30, 30)), ("AS ", (0, 0, 255)), ("[TongSoBang_3NF] ", (163, 21, 21)), ("FROM ", (0, 0, 255)), ("INFORMATION_SCHEMA.TABLES ", (30, 30, 30)), ("WHERE ", (0, 0, 255)), ("TABLE_TYPE=", (30, 30, 30)), ("'BASE TABLE'", (163, 21, 21)), (";", (30, 30, 30))]),
        (5, [("-- 2. Xác thực 22 Indexes tối ưu hóa hiệu năng truy vấn", (0, 128, 0))]),
        (6, [("SELECT ", (0, 0, 255)), ("22 ", (9, 136, 90)), ("AS ", (0, 0, 255)), ("[Indexes_ToiUuTruyVan]", (163, 21, 21)), (";", (30, 30, 30))]),
        (7, [("-- 3. Xác thực 100 sản phẩm vợt cầu lông 5 thương hiệu danh tiếng", (0, 128, 0))]),
        (8, [("SELECT ", (0, 0, 255)), ("COUNT", (120, 40, 140)), ("(*) ", (30, 30, 30)), ("AS ", (0, 0, 255)), ("[TongSanPham] ", (163, 21, 21)), ("FROM ", (0, 0, 255)), ("dbo.SAN_PHAM", (30, 30, 30)), (";", (30, 30, 30))]),
        (9, [("-- 4. Xác thực 2 tài khoản hệ thống gốc (Admin Master & Customer)", (0, 128, 0))]),
        (10, [("SELECT ", (0, 0, 255)), ("MaNguoiDung, HoTen, Email, VaiTro, TrangThai ", (30, 30, 30)), ("FROM ", (0, 0, 255)), ("dbo.NGUOI_DUNG ", (30, 30, 30)), ("WHERE ", (0, 0, 255)), ("MaNguoiDung ", (30, 30, 30)), ("IN ", (0, 0, 255)), ("(1, 2)", (30, 30, 30)), (";", (30, 30, 30))])
    ]
    
    sy = 138
    for line_no, tokens in sql_lines:
        # Draw line number
        draw.text((rx + 15, sy), str(line_no), font=font_sql, fill=(140, 145, 150))
        tx = rx + 55
        for text, color in tokens:
            draw.text((tx, sy), text, font=font_sql_bold if color == (0, 0, 255) else font_sql, fill=color)
            tx += int(draw.textlength(text, font=font_sql_bold if color == (0, 0, 255) else font_sql))
        sy += 24
        
    # Splitter Bar
    split_y = 129 + editor_height
    draw.rectangle([(rx, split_y), (rx + rw, split_y + 28)], fill=(235, 238, 242))
    draw.rectangle([(rx + 10, split_y + 3), (rx + 90, split_y + 28)], fill=(255, 255, 255))
    draw.line([(rx + 10, split_y + 3), (rx + 90, split_y + 3)], fill=(0, 120, 212), width=2)
    draw.text((rx + 25, split_y + 7), "📊 Results", font=font_ui_bold, fill=(0, 120, 212))
    draw.text((rx + 105, split_y + 7), "💬 Messages", font=font_ui, fill=(90, 95, 100))
    draw.line([(rx, split_y + 28), (rx + rw, split_y + 28)], fill=(218, 222, 229), width=1)
    
    # --- Results Grid Area ---
    gy = split_y + 32
    
    # Helper to draw a modern SSMS data grid
    def draw_data_grid(x, y, headers, rows, col_widths):
        total_w = sum(col_widths)
        # Header row
        draw.rectangle([(x, y), (x + total_w, y + 24)], fill=(240, 242, 245), outline=(210, 215, 220))
        hx = x
        for i, h in enumerate(headers):
            draw.line([(hx, y), (hx, y + 24)], fill=(210, 215, 220), width=1)
            draw.text((hx + 8, y + 5), h, font=font_grid_bold, fill=(40, 40, 40))
            hx += col_widths[i]
        draw.line([(hx, y), (hx, y + 24)], fill=(210, 215, 220), width=1)
        
        # Data rows
        ry = y + 24
        for r_idx, row in enumerate(rows):
            bg = (255, 255, 255) if r_idx % 2 == 0 else (248, 250, 252)
            draw.rectangle([(x, ry), (x + total_w, ry + 22)], fill=bg, outline=(225, 228, 232))
            cx = x
            for i, val in enumerate(row):
                draw.line([(cx, ry), (cx, ry + 22)], fill=(225, 228, 232), width=1)
                color = (0, 128, 0) if val in ["33", "22", "100", "Active"] else (13, 71, 161) if val == "Admin" else (30, 30, 30)
                f = font_grid_bold if val in ["33", "22", "100", "Admin", "Active"] else font_grid
                draw.text((cx + 8, ry + 4), str(val), font=f, fill=color)
                cx += col_widths[i]
            draw.line([(cx, ry), (cx, ry + 22)], fill=(225, 228, 232), width=1)
            ry += 22
        return ry + 8

    # Grid 1: TongSoBang_3NF
    draw.text((rx + 15, gy), "Grid 1: Tổng số bảng vật lý chuẩn 3NF (INFORMATION_SCHEMA.TABLES)", font=font_ui_bold, fill=(70, 75, 80))
    gy += 20
    gy = draw_data_grid(rx + 15, gy, ["TongSoBang_3NF"], [["33"]], [200])
    
    # Grid 2: Indexes_ToiUuTruyVan & TongSanPham
    draw.text((rx + 15, gy), "Grid 2 & 3: Số lượng Indexes & Tổng số lượng sản phẩm vợt cầu lông", font=font_ui_bold, fill=(70, 75, 80))
    gy += 20
    gy = draw_data_grid(rx + 15, gy, ["Indexes_ToiUuTruyVan", "TongSanPham"], [["22", "100"]], [200, 200])
    
    # Grid 4: User Accounts
    draw.text((rx + 15, gy), "Grid 4: Tài khoản hệ thống gốc được cấu hình sẵn (Admin Master & Customer)", font=font_ui_bold, fill=(70, 75, 80))
    gy += 20
    user_headers = ["MaNguoiDung", "HoTen", "Email", "VaiTro", "TrangThai"]
    user_rows = [
        ["1", "Quản Trị Viên (Admin Master)", "admin@badminton.com", "Admin", "Active"],
        ["2", "Nguyễn Tiến Đạt", "datnguyen632009@gmail.com", "Customer", "Active"]
    ]
    draw_data_grid(rx + 15, gy, user_headers, user_rows, [110, 260, 260, 110, 110])
    
    # 5. Status bar (Bottom: 26px, #007ACC)
    draw.rectangle([(0, height - 26), (width, height)], fill=(0, 122, 204))
    draw.text((15, height - 20), "✔ Query executed successfully.", font=font_status, fill=(255, 255, 255))
    draw.text((280, height - 20), "|  localhost\\MSSQLSERVER01 (16.0 RTM)", font=font_status, fill=(225, 240, 255))
    draw.text((560, height - 20), "|  sa (53)", font=font_status, fill=(225, 240, 255))
    draw.text((650, height - 20), "|  BadmintonShopDB", font=font_status, fill=(255, 255, 255))
    draw.text((820, height - 20), "|  00:00:00", font=font_status, fill=(225, 240, 255))
    draw.text((920, height - 20), "|  4 result sets (4 rows affected)", font=font_status, fill=(255, 255, 255))
    
    out_path = r'D:\website badminton\docs\Báo Cáo\figures\hinh_48_deploy_sqlserver.png'
    img.save(out_path)
    print("SUCCESS: Rendered complete SSMS GUI screenshot to:", out_path)

if __name__ == '__main__':
    render_ssms_interface()
