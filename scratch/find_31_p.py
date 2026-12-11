import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
in_31 = False
count = 0
for i, p in enumerate(doc.paragraphs):
    if 'Trang chủ & Khám phá AI Matchmaker' in p.text:
        in_31 = True
    elif 'Cổng Đăng nhập người dùng' in p.text and in_31:
        in_31 = False
    if in_31:
        imgs = [r for r in p.runs if 'drawing' in r._r.xml]
        print(f"P[{i}]: imgs={len(imgs)}, text='{p.text[:60]}'")
        count += 1
        if count > 20:
            break
