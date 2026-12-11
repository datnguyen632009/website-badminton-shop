from docx import Document
import os
import zipfile
from xml.etree import ElementTree as ET

doc_path = 'docs/Báo Cáo/Báo Cáo JAVA1.docx'
doc = Document(doc_path)
text = " ".join(p.text for p in doc.paragraphs)
tbl_text = " ".join(c.text for tbl in doc.tables for r in tbl.rows for c in r.cells)
all_text = text + " " + tbl_text

print(f"File size: {os.path.getsize(doc_path):,} bytes")
print(f"Total paragraphs: {len(doc.paragraphs)}, Total tables: {len(doc.tables)}")

# Check student names
for name in ["Nguyễn Tiến Đạt", "Nguyễn Tấn Hưng", "Nguyễn Văn Phong"]:
    print(f"Student: {name} -> {'PASS' if name in all_text else 'FAIL'}")

# Check Chapters
for ch in ["CHƯƠNG I:", "CHƯƠNG II:", "CHƯƠNG III:", "CHƯƠNG IV:", "CHƯƠNG V:", "CHƯƠNG VI:"]:
    print(f"Chapter: {ch} -> {'PASS' if ch in text else 'FAIL'}")

# Check UI titles
for i in range(1, 17):
    pass_title = any(f"3.{i}." in p.text or f"Hình {30+i}:" in p.text for p in doc.paragraphs)
    print(f"UI Screen 3.{i}: {'PASS' if pass_title else 'FAIL'}")

# Check embedded drawing sizes for Figures 31 to 46 in word/document.xml
with zipfile.ZipFile(doc_path, 'r') as z:
    xml_content = z.read('word/document.xml')
    root = ET.fromstring(xml_content)
    ns = {'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'}
    extents = root.findall('.//wp:extent', ns)
    print(f"\nTotal drawings found: {len(extents)}")
    # The 16 UI screen drawings:
    for idx, ext in enumerate(extents[-16:], 31):
        cx = int(ext.get('cx', 0)) / 914400
        cy = int(ext.get('cy', 0)) / 914400
        print(f"Hình {idx}: {cx:.2f} x {cy:.2f} inches (ratio {cx/cy:.2f}:1)")
