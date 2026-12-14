def tim_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
a = int(input("Nhập a:"))
b = int(input("Nhập b:"))
c = int(input("Nhập c:"))

print("Số lớn nhất là:", tim_max(a, b, c))