import math, sys
data = sys.stdin.read().split()
idx = 1
 
for _ in range(int(data[0])):
    n = int(data[idx])
    a = sorted(map(int, data[idx + 1 : idx + 1 + n]), key=lambda x: {6: 0, 2: 1, 1: 2, 3: 3}[math.gcd(x, 6)])
    idx += 1 + n
    print(*a)