n=int(input())
k5=n//5000
n-=k5*5000
k2=n//2000
n-=k2*2000
k1=n//1000
print(k5,k2,k1)
