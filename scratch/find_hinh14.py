import zipfile
import xml.etree.ElementTree as ET
import re
from PIL import Image
import io

with zipfile.ZipFile('docs/Báo Cáo/Báo Cáo JAVA1.docx') as z:
    xml_c = z.read('word/document.xml').decode('utf-8')
    rels_c = z.read('word/_rels/document.xml.rels').decode('utf-8')

    rels = {}
    root = ET.fromstring(rels_c)
    for rel in root:
        rels[rel.attrib['Id']] = rel.attrib.get('Target', '')

    for m in re.finditer(r'Hình 14:[^<]+', xml_c):
        start = max(0, m.start() - 2500)
        end = min(len(xml_c), m.end() + 500)
        snippet = xml_c[start:end]
        embeds = re.findall(r'r:embed="([^"]+)"', snippet)
        print(m.group(), 'embeds:', embeds)
        for rid in embeds:
            target = rels.get(rid, '')
            print('  ', rid, '->', target)
            if target.startswith('media/'):
                data = z.read('word/' + target)
                im = Image.open(io.BytesIO(data))
                print('    size:', im.size, 'format:', im.format, 'aspect_ratio:', im.size[0]/im.size[1])
