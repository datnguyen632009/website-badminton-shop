import urllib.request

urls = [
    ("home", "http://localhost:8080/badmintonshop.vn/home"),
    ("login", "http://localhost:8080/badmintonshop.vn/login"),
    ("register", "http://localhost:8080/badmintonshop.vn/register"),
    ("products", "http://localhost:8080/badmintonshop.vn/products"),
    ("product-detail", "http://localhost:8080/badmintonshop.vn/product-detail?id=1"),
    ("compare", "http://localhost:8080/badmintonshop.vn/compare"),
    ("cart", "http://localhost:8080/badmintonshop.vn/cart"),
    ("checkout", "http://localhost:8080/badmintonshop.vn/checkout"),
    ("order-history", "http://localhost:8080/badmintonshop.vn/order-history"),
    ("debt", "http://localhost:8080/badmintonshop.vn/customer/debt"),
    ("profile", "http://localhost:8080/badmintonshop.vn/profile"),
    ("stringing", "http://localhost:8080/badmintonshop.vn/stringing"),
    ("technician", "http://localhost:8080/badmintonshop.vn/technician/workbench"),
    ("admin-dashboard", "http://localhost:8080/badmintonshop.vn/admin/dashboard"),
    ("admin-products", "http://localhost:8080/badmintonshop.vn/admin/products"),
    ("admin-orders", "http://localhost:8080/badmintonshop.vn/admin/orders"),
    ("admin-users", "http://localhost:8080/badmintonshop.vn/admin/users"),
]

for name, u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        res = urllib.request.urlopen(req, timeout=3)
        print(f"{name:16s} -> {res.status}")
    except Exception as e:
        print(f"{name:16s} -> ERROR: {e}")
