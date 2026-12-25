t = int(input())
for _ in range(t):
    n, s = map(int, input().split())
    base = n * (n + 1) // 2
    
    if s < base:
        print(-1)
        continue
        
    rem = s - base
    q = rem // n
    r = rem % n
    
    res = [i + q for i in range(1, n + 1)]
    
    for i in range(n - r, n):
        res[i] += 1
        
    print(*res)
