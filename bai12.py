def luong():
    while True:
        try:
            gio = float(input("Nhập số giờ bạn đã làm:"))
            if gio <= 0 :
                print("Số giờ phải lớn hơn 0!")
            elif gio > 0 and gio <= 8:
                return gio * 30000
            else:
                return gio * 30000 + (gio - 8) * 45000

        except ValueError:
            print("Chỉ được nhập số!")
ket_qua = luong()
print("Lương của bạn sẽ nhận là", f"{ket_qua:,.0f}", "VNĐ")
        
