# -*- coding: utf-8 -*-
import docx

doc = docx.Document(r"docs\Báo Cáo\Báo Cáo JAVA1.docx")
print("=== TABLE 64 ===")
for r in doc.tables[64].rows:
    print([c.text.strip().replace("\n", " ") for c in r.cells])

print("=== TABLE 65 ===")
for r in doc.tables[65].rows:
    print([c.text.strip().replace("\n", " ") for c in r.cells])
