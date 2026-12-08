n=int(input())
a=list(map(int,input().split()))
def tbc(a):
    s=sum(a)
    return s/len(a)
print(f"{tbc(a):.1f}")
