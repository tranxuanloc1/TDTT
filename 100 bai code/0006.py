a,b,c=map(int,input().split())
p=(a+b+c)/2
s=((p-a)*(p-b)*(p-c)*p)**0.5
C=a+b+c
print(f"{C:.1f} {s:.3f}")

