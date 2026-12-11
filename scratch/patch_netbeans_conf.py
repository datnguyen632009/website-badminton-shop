import os
import sys

conf_path = r"C:\Program Files (x86)\netbeans-32-bin\netbeans\etc\netbeans.conf"
try:
    with open(conf_path, "r", encoding="utf-8") as f:
        content = f.read()
    if "-J-Dfile.encoding=UTF-8" not in content:
        content = content.replace('netbeans_default_options="', 'netbeans_default_options="-J-Dfile.encoding=UTF-8 ')
        with open(conf_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("SUCCESS: Updated netbeans.conf with -J-Dfile.encoding=UTF-8")
    else:
        print("ALREADY PRESENT: -J-Dfile.encoding=UTF-8")
except Exception as e:
    print("EXCEPTION:", e)
