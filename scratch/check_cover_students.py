from docx import Document

doc = Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

p_text = " ".join(p.text for p in doc.paragraphs)
tbl_text = " ".join(c.text for tbl in doc.tables for r in tbl.rows for c in r.cells)
all_text = p_text + " " + tbl_text

for name in ["Nguyễn Tiến Đạt", "Nguyễn Tấn Hưng", "Nguyễn Văn Phong", "Tiến Đạt", "Tấn Hưng", "Văn Phong"]:
    in_p = name in p_text
    in_tbl = name in tbl_text
    print(f"Name '{name}': in_paragraphs={in_p}, in_tables={in_tbl}")

# Let's inspect the first 3 tables (cover page tables)
for idx, tbl in enumerate(doc.tables[:3]):
    print(f"\n--- Table {idx} ---")
    for r_i, r in enumerate(tbl.rows):
        cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
        print(f"Row {r_i}: {cells}")
