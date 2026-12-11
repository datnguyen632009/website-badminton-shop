import glob, re

frs_tests = glob.glob('src/test/java/com/javaweb/test/*FRS*.java')
print(f'Total FRS test suites: {len(frs_tests)}')

for tf in sorted(frs_tests):
    with open(tf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    class_match = re.search(r'class\s+(\w+)', content)
    display_match = re.search(r'@DisplayName\("([^"]+)"\)', content)
    tests = re.findall(r'@Test.*?void\s+(\w+)\s*\(', content, re.DOTALL)
    class_name = class_match.group(1) if class_match else tf
    display_name = display_match.group(1) if display_match else class_name
    print(f'\n=== {display_name} ({class_name}) ===')
    for t in tests:
        print(f'  - {t}')
