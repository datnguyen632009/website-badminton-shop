from docx import Document
import re

doc = Document("docs/Báo Cáo/Báo Cáo JAVA1.docx")
for i, p in enumerate(doc.paragraphs):
    if "Hình 14:" in p.text or "Hình 13:" in p.text or "Hình 12:" in p.text:
        print(f"P{i}: {p.text}")
