import os

print("--- Checking figures directory ---")
for f in sorted(os.listdir("docs/Báo Cáo/figures")):
    if f.startswith("hinh_") or f.endswith(".png"):
        p = os.path.join("docs/Báo Cáo/figures", f)
        print(f"{f}: {os.path.getsize(p):,} bytes")
