import docx
import os

p = "Lab4.docx"
if not os.path.exists(p):
    p = os.path.join("docs", "Lab4.docx")
print("Lab4 path:", p, "exists:", os.path.exists(p))

if os.path.exists(p):
    doc = docx.Document(p)
    print("Lab4 paragraphs:", len(doc.paragraphs), "tables:", len(doc.tables))
    for i, para in enumerate(doc.paragraphs):
        if "BÀI 5" in para.text.upper() or "WIREFRAME" in para.text.upper():
            print(f"P[{i}]: {para.text}")
