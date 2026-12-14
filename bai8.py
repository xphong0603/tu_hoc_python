def chu_vi(a, b,c):
    return a + b + c

while True :
    a = float(input("Nhập a:"))
    b = float(input("Nhập b:"))
    c = float(input("Nhập c:"))
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        break
    print("Ba cạnh chưa hợp lệ, vui lòng nhập lại!")

print("Chu vi tam giác là:", chu_vi(a, b, c))


