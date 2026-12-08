n=int(input())
s=0
if n<=1:s=12000
elif 1<n<=30:
    s=12000+(n-1)*10000
elif n>30:
    s=12000+29*10000+(n-30)*9000
print(s)
