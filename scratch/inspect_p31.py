import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
for i, p in enumerate(doc.paragraphs):
    if '3.1. Trang chủ' in p.text or 'Hình 31' in p.text:
        print(f"P[{i}]: text='{p.text}'")
        for r in p.runs:
            if 'drawing' in r._r.xml:
                print('  contains drawing!')
