t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int,input().split()))
    white=[]
    for i in nums:
        if i%3!=2:
            white.append(i)
    print(min(white) if white else -1)