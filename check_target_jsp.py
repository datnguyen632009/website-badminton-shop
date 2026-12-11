c = open('target/Java_web_mvc-1.0-SNAPSHOT/views/admin/manage_payment_v2.jsp', encoding='utf-8', errors='ignore').read()
idx = c.find('paymentTable')
print(c[idx:idx+1500])
