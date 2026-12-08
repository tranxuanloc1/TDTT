a=list(map(int,input().split()))
def nt(n):
    if n<2:return False
    if n==2:return True
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
s=0
for i in range(0,len(a)):
    if nt(a[i]):
        s+=a[i]
if s!=0:
    print(f"{s:.2f}")
else:
    print("-")
