def cong(a,b):
    return a+b
def chia(a,b):
    if b==0:
        return False
    else:
        return a/b
a,b,c=map(int,input().split())
print(cong(cong(a,b),c),end=" ")
if b==0:print(None)
else:
    print(f"{cong(chia(a,b),c):.2f}",end=" ")
if b+c==0:print(None)
else:
    print(f"{chia(a,cong(b,c)):.3f} ")
