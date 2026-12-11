import os
from PIL import Image

uploaded = [
    'media_1794746087212_b6ef1e83.jpg',
    'media_1794746184785_8cc54161.jpg',
    'media_1794746335681_1b5e1f3d.png',
    'media_1794746646316_ee8bcc78.jpg',
    'media_1794746655893_3c710162.jpg'
]

dir_path = r'C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded'
for fname in uploaded:
    fpath = os.path.join(dir_path, fname)
    if os.path.exists(fpath):
        im = Image.open(fpath)
        print(f'{fname}: size={im.size}, aspect={im.size[0]/im.size[1]:.2f}')
    else:
        print(f'{fname}: NOT FOUND')
