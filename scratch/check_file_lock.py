p = r"docs/Báo Cáo/Báo Cáo JAVA1.docx"
try:
    with open(p, "a+b") as f:
        print("WRITE ACCESS OK!")
except Exception as e:
    print("WRITE ACCESS DENIED:", e)
