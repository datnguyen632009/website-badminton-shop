# -*- coding: utf-8 -*-
import urllib.request
import json
import re

# Fetch products from /home or /products
html = urllib.request.urlopen("http://localhost:8080/badmintonshop.vn/products").read().decode('utf-8', errors='ignore')
cards = re.findall(r'data-id=["\'](\d+)["\'][^>]*data-name=["\']([^"\']+)["\']', html)
if not cards:
    cards = re.findall(r'href=["\'][^"\']*product[/-]detail\?id=(\d+)["\'][^>]*>([^<]+)<', html)

print(f"Found {len(cards)} products on /products:")
for c in cards[:25]:
    print(f"ID={c[0]:3s} | Name={c[1].strip()}")
