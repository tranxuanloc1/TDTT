a, b = map(int, input().split())

if a == 2:
    # Chỉ xử lý riêng tháng 2
    if (b % 400 == 0) or (b % 4 == 0 and b % 100 != 0):
        print(29)
    else:
        print(28)
elif a in [4, 6, 9, 11]:
    print(30)
elif a in [1, 3, 5, 7, 8, 10, 12]:
    print(31)
else:
    print("Tháng không hợp lệ")
