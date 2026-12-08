k=int(input())
def sang(n):
    nt=[1]*(n+1)
    nt[0]=0
    nt[1]=0
    for i in range(2,n+1):
        if nt[i]==1:
            for j in range(i*2,n+1,i):
                nt[j]=0
    a=[]
    for i in range(0,n+1):
        if nt[i]==1:
            a.append(i)
    return a
n=16
a=sang(n)
while len(a)<k:
    n*=2
    a=sang(n)
for i in range(0,k):
    print(a[i],end=" ")
