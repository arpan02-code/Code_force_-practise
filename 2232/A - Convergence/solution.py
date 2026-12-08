import sys
 
def solve():
    input = sys.stdin.read
    data = input().split()
    
    # Total test cases 't' padho
    t = int(data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        # 'n' friends aur unki positions 'a' lo
        n = int(data[idx])
        idx += 1
        a = list(map(int, data[idx:idx + n]))
        idx += n
        
        # Shuru mein answer ko ek bade number se initialize karo
        ans = n
        
        # Har distinct position 'x' ko target location maan kar check karo
        for x in set(a):
            less_count = 0     # x se chhoti positions wale friends
            greater_count = 0  # x se badi positions wale friends
            
            for pos in a:
                if pos < x:
                    less_count += 1
                elif pos > x:
                    greater_count += 1
            
            # Target 'x' par sabko laane ke liye calls = max(less_count, greater_count)
            calls_needed = max(less_count, greater_count)
            
            # Minimum calls update karo
            if calls_needed < ans:
                ans = calls_needed
        
        out.append(str(ans))
    
    # Sabhi test cases ka output print karo
    print("
".join(out))
 
if __name__ == "__main__":
    solve()