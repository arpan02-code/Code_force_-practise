import sys
 
def solve():
    data = sys.stdin.read().split()
    
    if not data:
        return
    
    t = int(data[0])
    i = 1
    out = []
    
    for _ in range(t):
        max_deep = 0          
        n = int(data[i])      
        i += 1                
        
        a = list(map(int, data[i:i+n]))
        i += n
        
        for x in set(a):
            count = 0
            for j in range(n): 
                if a[j] % x == 0:
                    count += 1
            if max_deep < count:
                max_deep = count
        
        out.append(str(n - max_deep))
        
    print("
".join(out))
 
if __name__ == "__main__":
    solve()