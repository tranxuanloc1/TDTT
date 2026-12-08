a=input()
s=0
for i in a:
    s+=int(i)
s%=10
print(s)
if s==9:print("may man")
else:print("chua may man")
