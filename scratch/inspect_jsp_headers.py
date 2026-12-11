# -*- coding: utf-8 -*-
from pathlib import Path
import re

txt = Path('src/main/webapp/views/layout/header_v2.jsp').read_text(encoding='utf-8', errors='ignore')
links = re.findall(r'<a\b[^>]*href=["\']([^"\']*)["\'][^>]*>(.*?)</a>', txt, re.S)
for h, t in links[:20]:
    clean = ' '.join(re.sub(r'<[^>]+>', '', t).split())
    if clean:
        print(f"{clean:35} -> {h}")
