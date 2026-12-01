import sys
 
def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        x = 10000
        y = 0
        for _ in range(n):
            z = int(data[idx])
            idx += 1
            if z < x:
                x = z
            y += x
        out.append(str(y))
    print("
".join(out))
 
if __name__ == "__main__":
    solve()