import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
for p in doc.paragraphs:
    if 'MỤC LỤC BẢNG BIỂU' in p.text:
        continue
    if 'Bảng 1: Lập kế hoạch dự án' in p.text:
        print("Child elements in p:")
        for ch in p._p.iterchildren():
            print(" ", ch.tag, "text=", repr("".join(ch.itertext())))
        break
