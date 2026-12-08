a,b,c=map(int,input().split())
if a+b<=c or a+c<=b or b+c<=a:
    print("Day khong phai la 3 canh cua mot tam giac")
else:
    print("Day la 3 canh cua mot tam giac")
    p=(a+b+c)/2
    s=(p*(p-a)*(p-b)*(p-c))**0.5
    print(f"{(a+b+c):.2f} {s:.1f}")
