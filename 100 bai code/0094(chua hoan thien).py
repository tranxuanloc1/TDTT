import math
def biendoi(a):
    temp=0
    if a>1:
        temp=int(a//1)
        a=a-temp
    b=str(a)
    if a>0:
        c=int(10**(len(b)-2))
        a=int(a*c)
    else:
        c=int(10**(len(b)-3))
        a=int(a*c)
    ucln=math.gcd(a,c)
    x=a/ucln
    y=c/ucln
    if temp:
        print(f"{temp},{x:.0f}/{y:.0f}")
    else:
        print(f"{x:.0f}/{y:.0f}")
a,b=map(int,input().split())
c,d=map(int,input().split())
tong=a/b+c/d
hieu=a/b-c/d
tich=a*c/b/d
thuong=a*d/b/c
biendoi(tong)
biendoi(hieu)
biendoi(tich)
biendoi(thuong)
