s=int(input())
if s<3600:
    print(f"0:{s//60}:{s%60}")
elif s>3600:
    h=s//3600
    s=s-h*3600
    print(f"{h}:{s//60}:{s%60}")

else:
    print(f"1:0:0")
