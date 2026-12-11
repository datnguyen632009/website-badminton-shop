import docx
from docx.oxml.ns import qn

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
found = False
for i, p in enumerate(doc.paragraphs):
    if 'MỤC LỤC BẢNG BIỂU' in p.text:
        found = True
        print(f"Header found at index {i}: {p.text}")
        continue
    if found:
        if 'DANH SÁCH THUẬT NGỮ' in p.text:
            print(f"End found at index {i}: {p.text}")
            break
        print(f"P{i}: text={repr(p.text)}")
        # print xml tags inside p
        tags = [c.tag.split('}')[-1] for c in p._p.iter()]
        print(f"   tags={tags[:15]}")
