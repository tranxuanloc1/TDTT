a,b,c=map(int,input().split())
def C(a,b,c):
    return a+b+c
def S(a,b,c):
    p=(a+b+c)/2
    s=(p*(p-a)*(p-b)*(p-c))**0.5
    return s
print(f"{C(a,b,c):.1f} {S(a,b,c):.3f}")
