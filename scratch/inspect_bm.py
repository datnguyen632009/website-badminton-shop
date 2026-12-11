import docx
from docx.oxml.ns import qn

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
body = doc.element.body

for bs in body.xpath('.//*[local-name()="bookmarkStart"]'):
    name = bs.get(qn("w:name"))
    if name in ["bm_tbl_1_1", "bm_tbl_2_2", "bm_tbl_3_3"]:
        parent_p = bs.getparent()
        print(f"Bookmark {name}: parent tag={parent_p.tag}")
        p_obj = docx.text.paragraph.Paragraph(parent_p, doc)
        print(f"   Parent paragraph text: {repr(p_obj.text)}")
        print(f"   XML: {parent_p.xml[:300]}")
