n=int(input())
a=[]
while True:
    i=input()
    if i=="":
        break
    a.append(int(i))
b={}
dem_max=0
vi_tri=None
for i in a:
    if i not in b:
        b[i]=1
    else:
        b[i]+=1
for i in b:
    if b[i]>dem_max:
        vi_tri=i
        dem_max=b[i]
print(vi_tri,dem_max)
