def gia(gio):
    if gio == 1:
        return 5.000 * gio 
    elif gio > 2 and gio <= 5 :
        return gio * 3.000
    else:
        return gio * 2.000

while True:
    gio = float(input("Nhập số giờ muốn gửi:"))
    if gio >= 1 :
        break
print("Số tiền cần thanh toán là:", gia(gio), "VNĐ")