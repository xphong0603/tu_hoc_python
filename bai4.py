def tinh_giam_gia(gia, phan_tram, so_luong, mgg):
    tong_tien = gia * so_luong
    if mgg == 25 :
        tien_giam = tong_tien * 25 /100
        return tong_tien - tien_giam
    else:
        print("Mã giảm giá không đúng")

mgg = int(input("Nhập mã giảm giá:")) 
so_luong = int(input("Nhập số lượng muốn mua:"))
print("Số tiền cần thanh toán là:", tinh_giam_gia(gia, phan_tram, so_luong, mgg))