def tinh_tien(gia, so_luong):
    return gia * so_luong

gia = 200000
so_luong = int(input("Nhập số lượng hàng muốn mua: "))

print("Số tiền cần thanh toán là:", tinh_tien(gia, so_luong), "VNĐ")