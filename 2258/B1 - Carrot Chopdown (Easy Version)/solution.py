import sys
 
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
 
    freq = [0] * (m + 1)
    for x in a:
        freq[x] += 1
 
    ge = [0] * (m + 2)
    for x in range(m, 0, -1):
        ge[x] = ge[x + 1] + freq[x]
 
    ans = 0
    for x in range(1, m + 1):
        cur = ge[x]
        if 2 * x <= m:
            cur += freq[2 * x]
        if cur > ans:
            ans = cur
 
    print(ans)