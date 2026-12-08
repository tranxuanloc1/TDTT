def giaithua(n):
    if n<=1:return 1
    return giaithua(n-1)*n
m=int(input())
a=[]
b=[]
for i in range(m):
    n,k=map(int,input().split())
    a.append(n)
    b.append(k)
tong=0
for i in range(m):
    tohop=(giaithua(n))/(giaithua(k)*(giaithua(a[i]-b[i])))
    tong+=tohop

print(tong)
