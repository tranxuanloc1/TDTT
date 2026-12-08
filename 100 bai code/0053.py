def nt(n):
    if n<2:return False
    if n==2:return True
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
check=False
a=list(map(int,input().split()))
for i in range(0,len(a)):
    if nt(a[i]):
        max=a[i]
        check=True
        break
if not check:
    print('-')
    exit()
for i in range(0,len(a)):
    if nt(a[i])and a[i]>max:
        max=a[i]
print(max)
