t = int(input())
 
for _ in range(t):
    l, r = map(int, input().split())
 
    n = r - l + 1
    s = (l + r) * n // 2
 
    if l <= s <= r:
        print(0)
    elif l <= 0 <= r:
        k = min(-l, r)
        print(n - 2 * k - 2)
    else:
        print(n - 1)