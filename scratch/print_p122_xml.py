import docx
doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
for p in doc.paragraphs:
    if 'Bảng 1: Lập kế hoạch dự án' in p.text:
        print(p._p.xml)
        break
