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
        c = int(data[idx + 1])
        idx += 2
        a = [int(x) for x in data[idx:idx + n]]
        idx += n
        b = [int(x) for x in data[idx:idx + n]]
        idx += n
 
        diff = sum(a) - sum(b)
        if all(x >= y for x, y in zip(a, b)):
            out.append(str(diff))
            continue
 
        sa = sorted(a)
        sb = sorted(b)
        if all(x >= y for x, y in zip(sa, sb)):
            out.append(str(c + diff))
        else:
            out.append("-1")
 
    print("
".join(out))
 
if __name__ == "__main__":
    solve()