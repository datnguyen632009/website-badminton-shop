from docx import Document
import re

doc = Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

# Let's find each paragraph that has a drawing or is followed by a caption
for i, p in enumerate(doc.paragraphs):
    has_drawing = bool(p._p.xpath('.//w:drawing'))
    text = p.text.strip()
    if "Hình 31:" in text or "Hình 32:" in text or "Hình 4" in text:
        print(f"P[{i}]: text='{text[:60]}' has_drawing={has_drawing}")
        # check preceding paragraph
        if i > 0:
            prev_p = doc.paragraphs[i-1]
            prev_draw = prev_p._p.xpath('.//wp:extent')
            if prev_draw:
                cx = int(prev_draw[0].get('cx', 0)) / 914400
                cy = int(prev_draw[0].get('cy', 0)) / 914400
                print(f"   Preceding P[{i-1}] drawing: {cx:.2f} x {cy:.2f} in (ratio {cx/cy:.2f}:1)")
