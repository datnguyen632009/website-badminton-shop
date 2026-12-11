from playwright.sync_api import sync_playwright
from PIL import Image
import os

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.goto("http://localhost:8080/badmintonshop.vn/home", wait_until="networkidle")
    os.makedirs("scratch", exist_ok=True)
    page.screenshot(path="scratch/test_live_edge_home.png", full_page=True)
    browser.close()

im = Image.open("scratch/test_live_edge_home.png")
print("SUCCESS! Captured live home via msedge:", im.size)
