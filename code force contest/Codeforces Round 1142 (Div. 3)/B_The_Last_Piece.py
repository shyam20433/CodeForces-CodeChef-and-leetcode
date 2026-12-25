t=int(input())
for _ in range(t):
    s=str(input())
    if s[-1]=="L":
        print(-1)
        continue
    a=1
    for i in range(len(s)-1,-1,-1):
        if s[i]=="S":
            a=2*a+1
        else:
            a+=1
    print(a)