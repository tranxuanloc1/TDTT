n=int(input())
a=list(map(int,input().split()))
dem=0
s=0
for i in range(n):
    if a[i]%2==0:
        dem+=1
        s+=a[i]
print(f"{s/dem:.2f}")
