a=list(map(int,input().split()))
check=False
max=0
for i in range(0,len(a)):
    if a[i]>=0:
        continue
    check=True
    if a[i]>max or max==0:
        max=a[i]
if check:
    print(max)
else:
    print('-')
