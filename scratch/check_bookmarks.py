import zipfile, re

with zipfile.ZipFile('docs/Báo Cáo/Báo Cáo JAVA1.docx', 'r') as z:
    xml = z.read('word/document.xml').decode('utf-8')
    bms = re.findall(r'w:bookmarkStart[^>]+w:name="([^"]+)"', xml)
    print(f'Total bookmarks found: {len(bms)}')
    toc_bms = [b for b in bms if b.startswith('_Toc')]
    print(f'TOC bookmarks found: {len(toc_bms)}')
    print('Sample TOC bookmarks:', toc_bms[:20])

    hl_anchors = re.findall(r'w:hyperlink[^>]+w:anchor="([^"]+)"', xml)
    print(f'Total hyperlinks with w:anchor: {len(hl_anchors)}')
    missing_bms = [a for a in hl_anchors if a not in bms]
    print(f'Hyperlink anchors missing corresponding bookmark: {len(missing_bms)}')
    if missing_bms:
        print('Sample missing anchors:', missing_bms[:10])

    hl_rids = re.findall(r'w:hyperlink[^>]+r:id="([^"]+)"', xml)
    print(f'Total hyperlinks with r:id: {len(hl_rids)}')
