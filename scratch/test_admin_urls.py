# -*- coding: utf-8 -*-
import urllib.request
import urllib.parse

urls = [
    ("3.12 Technician", "http://localhost:8080/badmintonshop.vn/technician"),
    ("3.13 Admin Dashboard", "http://localhost:8080/badmintonshop.vn/admin/dashboard"),
    ("3.14 Admin Product", "http://localhost:8080/badmintonshop.vn/admin/product"),
    ("3.15 Admin Order", "http://localhost:8080/badmintonshop.vn/admin/order"),
    ("3.16 Admin User", "http://localhost:8080/badmintonshop.vn/admin/user"),
]

for label, url in urls:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req) as resp:
            content = resp.read().decode('utf-8', errors='ignore')
            print(f"{label:25s}: status={resp.status}, length={len(content)}, has_table={'<table' in content}, has_card={'card' in content}")
    except Exception as e:
        print(f"{label:25s}: ERROR {e}")
