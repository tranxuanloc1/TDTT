n=int(input())
a=list(map(int,input().split()))
s=0
check=False
for i in a:
    if i%5==0:
        print(i,end=" ")
        s+=i
print()
print(s)
