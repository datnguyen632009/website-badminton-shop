import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
for p in doc.paragraphs:
    if 'Bảng 1: Lập kế hoạch dự án' in p.text:
        hl = p._p.xpath('.//*[local-name()="hyperlink"]')[0]
        print("Hyperlink XML:", hl.xml)
        break
