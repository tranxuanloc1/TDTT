k,x=map(int,input().split())
a=[]
b=[]
for i in range(k):
    z,y=map(int,input().split())
    a.append(z)
    b.append(y)
s=0
for i in range(len(a)):
    s=s+(a[i]*x**b[i])
print(s)
