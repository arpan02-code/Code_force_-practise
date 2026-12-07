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
        x = int(data[idx + 1])
        y = int(data[idx + 2])
        z = int(data[idx + 3])
        idx += 4
 
        no_ai = (n + x + y - 1) // (x + y)
 
        if z * x >= n:
            with_ai = (n + x - 1) // x
        else:
            rem = n - z * x
            speed = x + 10 * y
            with_ai = z + (rem + speed - 1) // speed
 
        out.append(str(min(no_ai, with_ai)))
 
    print("
".join(out))
 
if __name__ == "__main__":
    solve()