import re

with open('src/main/webapp/views/client/home_v1.jsp', 'r', encoding='utf-8') as f:
    text = f.read()

sections = re.findall(r'<section[^>]*class=["\']([^"\']+)["\']', text)
print('Sections in home_v1.jsp:')
for s in sections:
    print('  -', s)
