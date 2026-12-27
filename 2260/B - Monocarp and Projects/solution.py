import sys
 
def solve():
    data = sys.stdin.read().split()
    T = int(data[0])
    idx = 1
    out = []
    
    for _ in range(T):
        x = int(data[idx])
        y = int(data[idx + 1])
        k = int(data[idx + 2])
        idx += 3
        
        d = y - x
        if d == 0:
            out.append("0")
            continue
        
        limit = min(x + k - 1, d)
        ans = 0
        count = 0
        
        if x <= limit:
            count = limit - x + 1
            for a in range(x, limit + 1):
                ans += d % a
                
        remaining = k - count
        ans += remaining * d
        out.append(str(ans))
        
    sys.stdout.write("
".join(out) + "
")
 
if __name__ == "__main__":
    solve()