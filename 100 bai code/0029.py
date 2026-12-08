def snt(n):
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    if n==2:
        return True
    if n<=1:
        return False
    return True
n=int(input())
if snt(n)==True:print("Yes")
else:print("No")
