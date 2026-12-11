# -*- coding: utf-8 -*-
import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
bms = doc.element.body.xpath('.//*[local-name()="bookmarkStart"]')
names = [bm.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}name') for bm in bms]
print(f"Total bookmarks in Báo Cáo JAVA1.docx: {len(names)}")
print("Sample bookmarks (first 30):")
for n in names[:30]:
    print(" ", n)

hl_count = len(doc.element.body.xpath('.//*[local-name()="hyperlink"]'))
print(f"Total hyperlinks in document: {hl_count}")
