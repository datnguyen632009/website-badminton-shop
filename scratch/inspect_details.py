from docx import Document

def inspect():
    # 1. Lab4 student names
    doc_lab4 = Document("docs/LAB4/Lab4.docx")
    print("=== LAB4 PARAGRAPHS & TABLES TEXT ===")
    for p in doc_lab4.paragraphs[:25]:
        if p.text.strip():
            print("P:", p.text.strip())
    for t in doc_lab4.tables:
        for r in t.rows:
            row_txt = " | ".join(c.text.strip() for c in r.cells if c.text.strip())
            if any(name in row_txt for name in ["Đạt", "Hưng", "Phong", "Sinh viên", "Giảng viên"]):
                print("TBL ROW:", row_txt)
                
    # 2. Báo Cáo JAVA1 student names & UI screens
    doc_bc = Document("docs/Báo Cáo/Báo Cáo JAVA1.docx")
    print("\n=== BÁO CÁO JAVA1 COVER TEXT ===")
    for p in doc_bc.paragraphs[:25]:
        if p.text.strip():
            print("BC P:", p.text.strip())
    for t in doc_bc.tables[:3]:
        for r in t.rows:
            row_txt = " | ".join(c.text.strip() for c in r.cells if c.text.strip())
            if any(name in row_txt for name in ["Đạt", "Hưng", "Phong", "Sinh viên", "Giảng viên"]):
                print("BC TBL ROW:", row_txt)

    print("\n=== BÁO CÁO JAVA1 CHAPTER II.3 HEADINGS ===")
    for p in doc_bc.paragraphs:
        txt = p.text.strip()
        if txt.startswith("3.") and ("Trang" in txt or "Cổng" in txt or "Biểu" in txt or "Chi tiết" in txt or "So sánh" in txt or "Giỏ hàng" in txt or "Cửa hàng" in txt or "Đơn hàng" in txt or "Dịch vụ" in txt or "Trung tâm" in txt or "Bàn" in txt or "Admin" in txt or "Quản trị" in txt):
            print("UI HEADING:", txt)

inspect()
