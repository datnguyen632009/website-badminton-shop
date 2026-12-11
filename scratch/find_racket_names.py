import urllib.request
import re

req = urllib.request.Request("http://localhost:8080/badmintonshop.vn/home", headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req).read().decode("utf-8")

# Check if products exist in html
products = re.findall(r'class="[^"]*product-title[^"]*"[^>]*>([^<]+)<', html)
print(f"Total product titles found in live /home HTML: {len(products)}")
for p in products[:10]:
    print("  Product:", p.strip())
