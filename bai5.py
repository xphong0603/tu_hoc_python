def kiem_tra(n):
    if n % 2 == 0:
        return "số chẵn"
    else:
        return "số lẻ"
n = float(input("Nhập n:"))
print("n là:", kiem_tra(n))