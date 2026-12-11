import docx
from docx.oxml.ns import qn

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
for i, p in enumerate(doc.paragraphs):
    if 'MỤC LỤC BẢNG BIỂU' in p.text:
        for j in range(i, i+15):
            para = doc.paragraphs[j]
            # Print runs and their text
            run_texts = [r.text for r in para.runs]
            # Also check hyperlinks
            hl_texts = []
            for hl in para._p.xpath('.//*[local-name()="hyperlink"]'):
                hl_texts.append("".join(hl.itertext()))
            fld_texts = []
            for fld in para._p.xpath('.//*[local-name()="fldSimple"]'):
                fld_texts.append("".join(fld.itertext()))
            print(f"P{j}: runs={run_texts} | hl={hl_texts} | fld={fld_texts}")
        break
