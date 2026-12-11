import os
from PIL import Image

def build_fullpage_mockup(src_path, target_hw=1.25):
    im = Image.open(src_path)
    w, h = im.size
    current_hw = h / w
    
    if current_hw <= 1.45:
        # Already a perfect full page mockup!
        target_w = 1920
        target_h = int(round(target_w * current_hw))
        return im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    else:
        # Tall page: take Header/Hero/Main and seamlessly join with Footer
        # Top part: Header + primary content (height ~ w * 0.85)
        top_h = int(w * 0.85)
        # Bottom part: Footer + policy badges (height ~ w * 0.45)
        bot_h = int(w * 0.45)
        
        top_crop = im.crop((0, 0, w, top_h))
        bot_crop = im.crop((0, h - bot_h, w, h))
        
        # Combine vertically
        combined = Image.new("RGB", (w, top_h + bot_h))
        combined.paste(top_crop, (0, 0))
        combined.paste(bot_crop, (0, top_h))
        
        target_w = 1920
        target_h = int(round(target_w * (top_h + bot_h) / w))
        return combined.resize((target_w, target_h), Image.Resampling.LANCZOS)

print("Test builder defined.")
