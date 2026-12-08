a=[]
while True:
    i=input()
    if i=="":
        break
    a.append(int(i))
m1=m2=m3=float('inf')
for i in range(len(a)):
    if a[i]<m1:
        m3=m2
        m2=m1
        m1=a[i]
    elif a[i]<m2 and a[i]!=m1:
        m3=m2
        m2=a[i]
    elif a[i]<m3 and a[i]!=m1 and a[i]!=m2:
        m3=a[i]
print(m3 if m3!=float('inf') else '-')
