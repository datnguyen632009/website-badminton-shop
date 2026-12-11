import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
found = False
count = 0
for p in doc.paragraphs:
    if 'MỤC LỤC BẢNG BIỂU' in p.text:
        found = True
        print(p.text)
        continue
    if found:
        if count >= 8:
            break
        # extract text and fldSimple
        text_all = "".join(p._p.itertext())
        print(f"  {repr(text_all)}")
        count += 1
