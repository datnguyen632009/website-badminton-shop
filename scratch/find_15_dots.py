import os, glob
import docx

for root, dirs, files in os.walk('docs'):
    for f in files:
        if f.endswith('.docx') and not f.startswith('~$'):
            p = os.path.join(root, f)
            try:
                doc = docx.Document(p)
                for i, para in enumerate(doc.paragraphs):
                    t = para.text.strip()
                    if t.startswith('15.') or (t.startswith('15') and '\t' in t) or ('15' in t and '...' in t and len(t) < 80):
                        print(f"FOUND in {p} P{i}: {repr(t)}")
            except Exception as e:
                pass
print("Done searching.")
