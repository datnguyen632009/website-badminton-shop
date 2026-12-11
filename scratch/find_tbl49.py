# -*- coding: utf-8 -*-
import docx

doc = docx.Document(r"docs\Báo Cáo\Báo Cáo JAVA1.docx")
print("Searching for table 49...")
for idx, tbl in enumerate(doc.tables):
    txt = " ".join([c.text for row in tbl.rows for c in row.cells])
    if "Quản trị Đơn hàng" in txt or "Đặc tả giao diện Quản trị Đơn hàng" in txt or "manage_order" in txt or "manage_payment" in txt:
        print(f"Table index {idx}:")
        for row in tbl.rows:
            vals = [c.text.strip().replace("\n", " ") for c in row.cells]
            print("  | ".join(vals))
        break
