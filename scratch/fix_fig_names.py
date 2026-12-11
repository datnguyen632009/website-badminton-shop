with open('docs/Báo Cáo/ch2_ui_specs_data_6col.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('docs/Báo Cáo/figures/hinh_43_ui_admin_dashboard.png', 'docs/Báo Cáo/figures/hinh_43_ui_admin_cockpit.png')
text = text.replace('docs/Báo Cáo/figures/hinh_44_ui_admin_products.png', 'docs/Báo Cáo/figures/hinh_44_ui_admin_catalog.png')
text = text.replace('docs/Báo Cáo/figures/hinh_46_ui_admin_users_logs.png', 'docs/Báo Cáo/figures/hinh_46_ui_admin_users.png')

with open('docs/Báo Cáo/ch2_ui_specs_data_6col.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("[OK] Updated image paths in ch2_ui_specs_data_6col.py")
