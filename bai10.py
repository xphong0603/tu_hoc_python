def tieu_vat(chi_tieu, so_tien_ban_dau):
    while True:
        try:
            so_tien_ban_dau = float(input("Nhập số tiền bạn đang có:"))
            if so_tien_ban_dau >= 1000:
                continue
            elif so_tien_ban_dau < 1000:
             print("Hãy nhập số tiền lớn hơn hoặc bằng 1000")
        except ValueError:
            print("Lỗi!Chỉ nhập được số!")
            break
            