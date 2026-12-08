a,b=map(int,input().split())
c=(a+b*2)/3
print(f"{c:.1f}")
if c>=8:print("Gioi")
elif 6.5<=c<8:print("Kha")
elif 5.0<=c<6.5:print("Trung binh")
elif 3.5<=c<5:print("Yeu")
elif c<3.5:print("Kem")
