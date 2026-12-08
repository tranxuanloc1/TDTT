a,b=map(int,input().split())
def uoc(n):
    n=abs(n)
    a=[]
    for i in range(1,int(n**0.5)+1):
        if n%i==0:
            a.append(i)
            if i*i!=n:
                a.append(n//i)
    return a
lst_a=uoc(a)
lst_b=uoc(b)
lst_a.sort()
lst_b.sort()
lst_a=lst_a[::-1]
lst_b=lst_b[::-1]
UCLN=None
check=False
for i in range(0,len(lst_a)):
    for j in range(0,len(lst_b)):
        if lst_a[i]==lst_b[j]:
            UCLN=lst_a[i]
            check=True
            break
    if check==True:break
print(f"{a//UCLN}/{b//UCLN}")
