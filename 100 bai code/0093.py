def nn(a,b):
    return a if a<b else b
a,b,c=map(int,input().split())
print(nn(nn(a,b),c))
