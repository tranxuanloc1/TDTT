s1=input().strip()
s2=input().strip()
vi_tri=-1
if s1.find(s2)==-1:
    print(-1)
else:
    for i in range(len(s1)-len(s2)+1):
        if s2==s1[i:len(s2)+i]and vi_tri<i:
            vi_tri=i
    print(vi_tri)
# Hoặc dùng s1.rfind(s2)
