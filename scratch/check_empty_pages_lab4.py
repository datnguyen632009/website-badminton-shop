from docx import Document
from docx.oxml.ns import qn

doc = Document("docs/LAB4/Lab4.docx")
print("Total paragraphs in Lab4.docx:", len(doc.paragraphs))
print("Total tables in Lab4.docx:", len(doc.tables))

# Check for consecutive page breaks or empty paragraphs with page breaks
empty_p_count = 0
consecutive_breaks = 0
prev_was_break = False

for idx, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    has_break = False
    for r in p.runs:
        for ch in r._r:
            if ch.tag == qn("w:br") and ch.get(qn("w:type")) == "page":
                has_break = True
    pPr = p._p.find(qn("w:pPr"))
    if pPr is not None and pPr.find(qn("w:pageBreakBefore")) is not None:
        has_break = True
        
    if not text:
        empty_p_count += 1
        if has_break and prev_was_break:
            consecutive_breaks += 1
            print(f"Warning: Consecutive page break at empty paragraph {idx}")
    
    prev_was_break = has_break

print("Empty paragraphs count:", empty_p_count)
print("Consecutive page breaks count:", consecutive_breaks)
