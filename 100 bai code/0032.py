a,b=map(int,input().split())
s=0
tong=0
for i in range(a,b+1):
    if i%3==0 or i%5==0:
        s+=1
    if i%2==0:
        tong+=i
print(s,tong)
