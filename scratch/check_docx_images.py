# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
from PIL import Image
import io

docx_path = r"docs\Báo Cáo\Báo Cáo JAVA1.docx"
with zipfile.ZipFile(docx_path, "r") as z:
    for info in z.infolist():
        if info.filename.startswith("word/media/image"):
            data = z.read(info.filename)
            im = Image.open(io.BytesIO(data))
            print(f"{info.filename:25s}: size={im.size}, len={len(data)}")
