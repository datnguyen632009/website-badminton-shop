import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
found = False
for p in doc.paragraphs:
    if 'MỤC LỤC BẢNG BIỂU' in p.text:
        found = True
        continue
    if found:
        print(p._p.xml)
        break
