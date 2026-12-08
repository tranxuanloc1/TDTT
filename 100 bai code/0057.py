a=[]
while True:
    i=input()
    if i=="":
        break
    a.append(int(i))
b=set(a)
print(len(b))
