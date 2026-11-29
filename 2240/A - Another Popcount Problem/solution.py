import sys
 
def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        if n <= k:
            out.append(str(n))
            continue
        ans = k
        rem = n - k
        w = 2
        while w <= rem:
            take = k if rem // w >= k else rem // w
            ans += take
            rem -= take * w
            w <<= 1
        out.append(str(ans))
    sys.stdout.write("
".join(out) + "
")
 
if __name__ == "__main__":
    solve()