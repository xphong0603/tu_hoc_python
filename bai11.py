def tien_dien() :
    while True:
        try:
            so_dien = float(input("Nhập số điện đã dùng:"))
            if so_dien > 0 and so_dien <= 50:
                return so_dien * 1800
            elif so_dien > 50 and so_dien <= 100:
                return 50 * 1800 + (so_dien - 50) * 2000
            elif so_dien > 100:
                return so_dien * 2500
            else:
                return (50 * 1800 + 50 * 2000 + (so_dien - 100) * 2000)

        except ValueError:
            print("Chỉ nhập được số!")

ket_qua = tien_dien()
print("Tiền điện:", f"{ket_qua:,.0f}", "VN")

