n = int(input())
if n <= 50:
    print(n*600)
elif n <= 100:
    print(30000+(n-50)*800)
elif n <= 200:
    print(70000+(n-100)*1100)
else:
    print(180000+(n-200)*1500)
