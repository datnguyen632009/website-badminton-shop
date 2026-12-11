import py_compile
import glob
import os

errs = []
for f in glob.glob("scratch/*.py"):
    try:
        py_compile.compile(f, doraise=True)
    except Exception as e:
        errs.append((f, str(e)))

print(f"Compiled {len(glob.glob('scratch/*.py'))} files in scratch/. Errors: {len(errs)}")
for f, e in errs:
    print(f"  {f}: {e}")
