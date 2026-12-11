c1 = open('src/main/webapp/views/admin/manage_invoice_v1.jsp', encoding='utf-8', errors='ignore').read()
c2 = open('src/main/webapp/views/admin/manage_invoice_v2.jsp', encoding='utf-8', errors='ignore').read()

import re
vars1 = set(re.findall(r'\$\{([^}]+)\}', c1))
vars2 = set(re.findall(r'\$\{([^}]+)\}', c2))
clean1 = set(v.strip() for v in vars1)
clean2 = set(v.strip() for v in vars2)

diff = clean1 - clean2
print("Variables in invoice_v1 but not in invoice_v2:")
for v in sorted(diff):
    if not any(x in v for x in ['version', 'v1', 'Classic', 'csrfToken', 'param.version', 'sessionScope.version']) and not v.startswith('pageContext'):
        print('  -', v)
