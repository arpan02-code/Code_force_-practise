t = int(input().strip())
 
for _ in range(t):
    x, z= map(int, input().split())
    print("YES" if x % 2 == 0 or z% 2 == 0 else "NO")