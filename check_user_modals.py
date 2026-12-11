c1 = open('src/main/webapp/views/admin/manage_user_v1.jsp', encoding='utf-8', errors='ignore').read()
c2 = open('src/main/webapp/views/admin/manage_user_v2.jsp', encoding='utf-8', errors='ignore').read()

import re
m1 = re.findall(r'<div[^>]*class=["\'][^"\']*modal[^"\']*["\'][^>]*id=["\']([^"\']+)["\']', c1, re.I)
m2 = re.findall(r'<div[^>]*class=["\'][^"\']*modal[^"\']*["\'][^>]*id=["\']([^"\']+)["\']', c2, re.I)
print('User V1 Modals:', m1)
print('User V2 Modals:', m2)
