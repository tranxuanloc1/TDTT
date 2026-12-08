def cp(n):
    return n>0 and(int(n**0.5)==n**0.5)
a=list(map(int,input().split()))
dem=0
s=0
for i in range(len(a)):
    if cp(a[i])==True:
        dem+=1
        s+=a[i]
if dem:
    print(s/dem)
else:
    print('-')
