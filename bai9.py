print("-----Bãi đỗ xe-----")

xe = []
xe.append("Ô tô")
xe.append("Xe máy")
xe.append("Xe đạp")

def chon_xe(loai_xe):
    if loai_xe == 1:
        return "Ô tô"
    elif loai_xe == 2:
        return "Xe máy"
    elif loai_xe == 3:
        return "Xe đạp"
    else:
        print("Không Hợp lệ!")
        return "Enror"

def tien(gio, loai_xe):
    if loai_xe == 1:
        return gio * 10000
    elif loai_xe == 2:
        return gio * 5000
    elif loai_xe == 3:
        return gio * 3000
    else:
        print("Không hợp lệ!")

while True:
    print("1. Ô tô    2.Xe máy    3.Xe đạp")

    try:
        chon = int(input("Nhập loại xe muốn gửi:"))
        if chon in (1, 2, 3):
            break
        else:
            print("Nhập 1 hoặc 2 hoặc 3.")
    except ValueError:
        print("Lỗi!Bạn phải nhập số,không được nhập chữ!")

while True:
    try:
        gio = float(input("Nhập số giờ muốn gửi:"))
        if gio > 0:
            break
        else:
            print("Nhập số lớn hơn 0.")

    except ValueError:
        print("Lỗi!Bạn phải nhập số!Vui lòng nhập lại một số lớn hơn 0!")

print("-----Hóa đơn----")
print("Bạn đã chọn:", chon_xe(chon))
print("Thời gian:", gio)
print("Số tiền cần thanh toán là:", tien(gio, chon), "VNĐ")

