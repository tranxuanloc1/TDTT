n=int(input())
a=list(map(int,input().split()))
max=a[0]
index=0
for i in range(0,len(a)):
    if a[i]>max:
        max=a[i]
        index=i
print(max,index)
