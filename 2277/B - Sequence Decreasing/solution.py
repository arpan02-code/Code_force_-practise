t= int(input())
 
for _ in range(t):
    n =int(input())
    a = list(map(int,input().split()))
    
    min_a = min(a)
    
    if min_a < n:
        print(n)
    else:
        print(0)