def gia(san_pham, so_luong):
    return san_pham * so_luong
so_luong = int(input("Nhập sô lượng sản phẩm muốn mua:"))
print("Giá tiền cần thanh toán là:", gia(20000, so_luong))