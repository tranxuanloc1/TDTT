    n=int(input())
    a=[]
    s=''
    for i in range(1,n+1):
        if i%3==0:
            a.append(i)
    if len(a)==0:
        print('-')
    else:
        for i in a:
            s+=str(i)+' '
    print(s.strip())
