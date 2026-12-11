import docx

doc = docx.Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

for i, p in enumerate(doc.paragraphs):
    if "3.1." in p.text or "Hình 31:" in p.text or "Bảng 35:" in p.text:
        print(f"P[{i}]: text='{p.text}' style='{p.style.name if p.style else ''}' runs={len(p.runs)}")
        for r in p.runs:
            if r._r.xpath(".//a:blip"):
                print("   [Contains inline picture/drawing!]")

# Find tables around Hinh 31
for idx, tbl in enumerate(doc.tables):
    txt = ""
    for row in tbl.rows:
        for cell in row.cells:
            txt += cell.text + " "
    if "Trang chủ" in txt or "Bảng 35" in txt or "Slider Banner" in txt:
        print(f"\nTable {idx}: rows={len(tbl.rows)} cols={len(tbl.columns)}")
        for r_idx, row in enumerate(tbl.rows):
            cell_texts = [c.text.strip().replace('\n', ' ') for c in row.cells]
            print(f"  Row {r_idx}: {cell_texts}")
