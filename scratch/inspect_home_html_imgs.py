# -*- coding: utf-8 -*-
import urllib.request
import re

html = urllib.request.urlopen('http://localhost:8080/badmintonshop.vn/home').read().decode('utf-8', errors='ignore')
matches = re.findall(r'<img[^>]+src=["\']([^"\']+)["\'][^>]*>', html)
print(f"Total img tags: {len(matches)}")
for m in matches[:15]:
    print("IMG SRC:", m)
