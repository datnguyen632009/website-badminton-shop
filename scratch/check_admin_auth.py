import urllib.request

req = urllib.request.Request("http://localhost:8080/badmintonshop.vn/admin/dashboard", headers={"User-Agent": "Mozilla/5.0"})
res = urllib.request.urlopen(req)
print("admin/dashboard final url:", res.geturl())
content = res.read().decode('utf-8', errors='ignore')
print("admin/dashboard content snippet:", content[:200].replace('\n', ' '))
