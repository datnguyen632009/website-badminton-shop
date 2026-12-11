import docx

doc = docx.Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

p_idx = []
for i, p in enumerate(doc.paragraphs):
    if "3.1." in p.text or "3.2." in p.text or "3.3." in p.text:
        print(f"P[{i}]: text='{p.text[:60]}' style='{p.style.name if p.style else ''}' page_break={p.paragraph_format.page_break_before}")
