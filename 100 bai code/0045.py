n=int(input())
a=list(map(int,input().split()))
s=0
for i in range(0,len(a)):
    if a[i]%2==0:
        s+=a[i]
if s:
    print(s)
else:
    print('-')
