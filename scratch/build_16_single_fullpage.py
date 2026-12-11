import os
from PIL import Image

TARGET_DIR = "docs/Báo Cáo/figures"
SCREENSHOTS_DIR = "ui_design_screenshots"

sources = {
    31: ("docs/Báo Cáo/figures/badmintonshop.vn_home.png", "hinh_31_ui_home.png"),
    32: ("ui_design_screenshots/hinh_32_ui_login.png", "hinh_32_ui_login.png"),
    33: ("ui_design_screenshots/hinh_33_ui_register.png", "hinh_33_ui_register.png"),
    34: ("ui_design_screenshots/hinh_34_ui_product_detail.png", "hinh_34_ui_product_detail.png"),
    35: ("ui_design_screenshots/hinh_35_ui_compare.png", "hinh_35_ui_compare.png"),
    36: ("ui_design_screenshots/hinh_36_ui_cart_checkout.png", "hinh_36_ui_cart_checkout.png"),
    37: ("ui_design_screenshots/hinh_37_ui_products.png", "hinh_37_ui_products.png"),
    38: ("ui_design_screenshots/hinh_38_ui_orders_invoice.png", "hinh_38_ui_orders_invoice.png"),
    39: ("ui_design_screenshots/hinh_39_ui_debt_payment.png", "hinh_39_ui_debt_payment.png"),
    40: ("ui_design_screenshots/hinh_40_ui_stringing_warranty.png", "hinh_40_ui_stringing_warranty.png"),
    41: ("ui_design_screenshots/hinh_41_ui_customer_hub.png", "hinh_41_ui_customer_hub.png"),
    42: ("ui_design_screenshots/hinh_42_ui_technician.png", "hinh_42_ui_technician.png"),
    43: ("ui_design_screenshots/hinh_43_ui_admin_cockpit.png", "hinh_43_ui_admin_cockpit.png"),
    44: ("ui_design_screenshots/hinh_44_ui_admin_catalog.png", "hinh_44_ui_admin_catalog.png"),
    45: ("ui_design_screenshots/hinh_45_ui_admin_orders.png", "hinh_45_ui_admin_orders.png"),
    46: ("ui_design_screenshots/hinh_46_ui_admin_users.png", "hinh_46_ui_admin_users.png"),
}

print("=== Generating 16 Single Full-Page Mockup Images (Header to Footer) ===")

for fig, (src, dest_fn) in sources.items():
    im = Image.open(src)
    w, h = im.size
    current_hw = h / w
    
    if current_hw <= 1.45:
        # Fits on one page naturally
        target_w = 1920
        target_h = int(round(target_w * current_hw))
        res_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    else:
        # Tall page: take Header + Main Content + Footer
        if fig == 31:
            # Home: Header + Hero smash + AI Copilot (0..1200) and Footer (7900..9005)
            top_h = int(w * 0.78)
            bot_h = int(w * 0.45)
        elif fig == 34:
            # Product detail: Header + Gallery + Price + Add to cart and Footer
            top_h = int(w * 0.82)
            bot_h = int(w * 0.42)
        else:
            top_h = int(w * 0.78)
            bot_h = int(w * 0.45)
            
        top_crop = im.crop((0, 0, w, top_h))
        bot_crop = im.crop((0, h - bot_h, w, h))
        
        combined = Image.new("RGB", (w, top_h + bot_h))
        combined.paste(top_crop, (0, 0))
        combined.paste(bot_crop, (0, top_h))
        
        target_w = 1920
        target_h = int(round(target_w * (top_h + bot_h) / w))
        res_im = combined.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    dest_path = os.path.join(TARGET_DIR, dest_fn)
    # Convert RGBA to RGB if needed
    if res_im.mode in ("RGBA", "P"):
        res_im = res_im.convert("RGB")
    res_im.save(dest_path, format="PNG")
    
    # Calculate dimensions in Word at width_in = 5.75 inches
    tw, th = res_im.size
    word_w = 5.75
    word_h = word_w * th / tw
    print(f"Hình {fig}: {dest_fn:<35} -> {tw}x{th} (H/W={th/tw:.2f}) | Word size = {word_w:.2f} x {word_h:.2f} inches")

print("\nAll 16 single full-page images generated successfully!")
