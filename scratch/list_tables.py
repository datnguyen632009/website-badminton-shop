# -*- coding: utf-8 -*-
import docx

doc = docx.Document(r"docs\Báo Cáo\Báo Cáo JAVA1.docx")
print(f"Total tables: {len(doc.tables)}")
for i, t in enumerate(doc.tables):
    first_cell = t.rows[0].cells[0].text.strip().replace("\n", " ") if len(t.rows) > 0 and len(t.rows[0].cells) > 0 else ""
    # Check paragraph right before table
    print(f"Tbl {i}: rows={len(t.rows)}, cols={len(t.columns)}, cell(0,0)='{first_cell[:60]}'")
