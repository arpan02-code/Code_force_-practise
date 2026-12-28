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
        m = int(data[idx + 2])
        idx += 3
 
        if k == 1:
            out.append("YES")
            out.append(" ".join([str(m)] * n))
            continue
 
        if m == 1:
            out.append("NO")
            continue
 
        if m < k:
            out.append("NO")
            continue
 
        block = [1] * (k - 1) + [m - (k - 1)]
        if n <= k:
            ans = block[:n]
        else:
            ans = [m + 1] * n
            ans[:k] = block
 
        out.append("YES")
        out.append(" ".join(map(str, ans)))
 
    sys.stdout.write("
".join(out) + "
")
 
if __name__ == "__main__":
    solve()