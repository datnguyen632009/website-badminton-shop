import subprocess, os, tempfile, pathlib

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
out_png = os.path.abspath("scratch/test_out.png")
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
    html_p = os.path.join(tmpdir, "test.html")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write("<html><body><h1>Hello World</h1></body></html>")
    uri = pathlib.Path(html_p).as_uri()
    user_data = os.path.join(tmpdir, "p")
    cmd = [
        EDGE_EXE,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        f"--user-data-dir={user_data}",
        f"--screenshot={out_png}",
        uri
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Returncode:", res.returncode)
    print("Stdout:", res.stdout)
    print("Stderr:", res.stderr)
    print("Out exists:", os.path.exists(out_png))
