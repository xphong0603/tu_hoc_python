def san_pham():
    while True:
        try:
            name = input("Nhập sản phẩm bạn muốn mua: ")
            price = float(input("Nhập giá sản phẩm: "))
            quantity = int(input("Nhập số lượng muốn mua: "))

            if price < 10000:
                print("Giá phải từ 10.000 VNĐ trở lên!")

            elif quantity <= 0:
                print("Số lượng phải lớn hơn 0!")

            else:
                tong_tien = price * quantity

                if tong_tien >= 500000:
                    tien_giam = tong_tien * 0.1
                else:
                    tien_giam = 0

                thanh_toan = tong_tien - tien_giam

                print("\n------ HÓA ĐƠN ------")
                print("Sản phẩm:", name)
                print("Số lượng:", quantity)
                print("Tổng tiền:", f"{tong_tien:,.0f}", "VNĐ")
                print("Tiền giảm:", f"{tien_giam:,.0f}", "VNĐ")

                return thanh_toan

        except ValueError:
            print("Vui lòng nhập đúng dữ liệu!")


ket_qua = san_pham()
print("Số tiền cần thanh toán:", f"{ket_qua:,.0f}", "VNĐ")