import docx

doc = docx.Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

for i, p in enumerate(doc.paragraphs):
    if "THIẾT KẾ GIAO DIỆN" in p.text or "3.1." in p.text or "3.2." in p.text:
        print(f"P[{i}]: text='{p.text[:70]}' style='{p.style.name if p.style else ''}'")
        print(f"       page_break_before={p.paragraph_format.page_break_before}")
        print(f"       keep_with_next={p.paragraph_format.keep_with_next}")
        print(f"       space_before={p.paragraph_format.space_before}, space_after={p.paragraph_format.space_after}")
        # check runs
        for r in p.runs:
            if r._r.xpath('.//w:br[@w:type="page"]'):
                print("       [Contains explicit page break in run!]")
