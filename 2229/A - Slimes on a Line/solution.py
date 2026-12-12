t = int(input())
 
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    distance = max(a) - min(a)
    print((distance + 1) // 2)