n,x=map(int,input().split())
a=list(map(int,input().split()))
check=False
for i in range(0,len(a)):
    if x==a[i]:
        print("Yes")
        print(i)
        check=True
        break
if check==False:print("No")
