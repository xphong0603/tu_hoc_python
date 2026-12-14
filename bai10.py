
def tieu_vat():
    while True:
        try:
            so_tien_ban_dau = float(input("Nhập số tiền bạn đang có: "))

            if so_tien_ban_dau >= 1000:
                break
            else:
                print("Hãy nhập số tiền lớn hơn hoặc bằng 1000!")

        except ValueError:
            print("Lỗi! Chỉ nhập được số!")

    while True:
        try:
            chi_tieu = float(input("Nhập số tiền đã dùng: "))

            if chi_tieu < 0:
                print("Số tiền không được âm!")

            elif chi_tieu > so_tien_ban_dau:
                print("Bạn đã vượt quá ngân sách!")

            else:
                return so_tien_ban_dau - chi_tieu

        except ValueError:
            print("Lỗi! Chỉ nhập được số!")


ket_qua = tieu_vat()

print("Số tiền còn lại:", f"{ket_qua:,.0f}", "VNĐ")