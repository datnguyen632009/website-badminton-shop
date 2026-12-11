# -*- coding: utf-8 -*-
import urllib.request
import re

req = urllib.request.Request("http://localhost:8080/badmintonshop.vn/admin/dashboard", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req) as resp:
    html = resp.read().decode('utf-8', errors='ignore')
    print("Final URL:", resp.geturl())
    title = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
    print("Page Title:", title.group(1) if title else "NO TITLE")
    h1 = re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", html, re.IGNORECASE)
    print("Headings:", h1[:5])
    print("First 300 chars:", html[:300])
