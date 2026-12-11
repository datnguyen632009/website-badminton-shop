import docx

doc = docx.Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

print("--- Searching for home_v2.jsp ---")
for idx, tbl in enumerate(doc.tables):
    for r_idx, row in enumerate(tbl.rows):
        for c_idx, cell in enumerate(row.cells):
            if "home_v2.jsp" in cell.text:
                print(f"Found in Table {idx}, Row {r_idx}, Col {c_idx}:")
                for r_i, r in enumerate(tbl.rows):
                    print(f"  Row {r_i}: {[c.text.strip() for c in r.cells]}")
                break

for idx, p in enumerate(doc.paragraphs):
    if "home_v2.jsp" in p.text:
        print(f"Found in P[{idx}]: {p.text}")
