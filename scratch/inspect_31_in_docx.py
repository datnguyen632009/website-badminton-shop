import docx
import zipfile
import re

with zipfile.ZipFile('docs/Báo Cáo/Báo Cáo JAVA1.docx') as z:
    xml = z.read('word/document.xml').decode('utf-8')

# Find 3.1. Trang chủ
idx = xml.find("3.1. Trang chủ")
if idx != -1:
    snippet = xml[idx:idx+4000]
    drawings = re.findall(r'r:embed="([^"]+)"', snippet)
    print("Drawings under 3.1:", drawings)
    
    rels_xml = z.read('word/_rels/document.xml.rels').decode('utf-8')
    for d in drawings:
        m = re.search(rf'Id="{d}"[^>]*Target="([^"]+)"', rels_xml)
        if m:
            print(f"  {d} -> {m.group(1)}")
