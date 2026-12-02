import sys
 
t = int(input())
 
for _ in range(t):
    n, k = map(int,input().split())
    s = [int(ch) for ch in input().strip()]
    
    for i in range(n-k):
        if s[i]==1:
            s[i]=0
            s[i+k] ^= 1
    
    if sum(s)==0:
        print("YES")
    else:
        print("NO")
        
    