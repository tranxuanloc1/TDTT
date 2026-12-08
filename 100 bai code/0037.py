import math
a,b=map(int,input().split())
ucln=math.gcd(a,b)
print(f"{a/ucln:.0f}/{b/ucln:.0f}")
