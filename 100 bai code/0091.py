d,r=map(int,input().split())
def hcn(d,r):
    if r==1:
        print('*'*d)
    elif d==1 and r>2:
        for i in range(r):
            print('*')
    else:
        print('*'*d)
        for i in range(r-2):
            print('*'+' '*(d-2)+'*')
        print('*'*d)
hcn(d,r)
