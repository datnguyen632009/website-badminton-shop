import docx

doc = docx.Document("docs/LAB4/Lab4.docx")
print("Total paragraphs:", len(doc.paragraphs))
print("Total tables:", len(doc.tables))
for i, p in enumerate(doc.paragraphs):
    if "Hình 5." in p.text:
        print(f"P{i}: {p.text}")
        prev = doc.paragraphs[i-1] if i > 0 else None
        has_img = False
        if prev:
            has_img = len(prev._p.xpath(".//*[local-name()='graphic']")) > 0
        has_img_self = len(p._p.xpath(".//*[local-name()='graphic']")) > 0
        print(f"   Prev text: {prev.text[:50] if prev else None} | has_img_prev: {has_img} | has_img_self: {has_img_self}")
