t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    ans = max(a[0] - 1, a[-1] - 1)
    if n > 2:
        ans = max(ans, max(a[1:-1]) - 2)
        
    print(ans)
