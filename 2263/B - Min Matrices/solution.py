import sys
 
def solve_case(n, k):
    x = k - n + 1
    if not (1 <= x <= n):
        return None
 
    ans = [[0] * n for _ in range(n)]
    ans[0][0] = 1
    on = 2
 
    for i in range(1, x):
        ans[0][i] = on
        on += 1
        ans[i][0] = on
        on += 1
 
    for i in range(x, n):
        ans[i][i] = on
        on += 1
 
    for i in range(n):
        for j in range(n):
            if ans[i][j] == 0:
                ans[i][j] = on
                on += 1
 
    return ans
 
def main():
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        ans = solve_case(n, k)
        if ans is None:
            out.append("-1")
        else:
            for row in ans:
                out.append(" ".join(map(str, row)))
    sys.stdout.write("
".join(out) + "
")
 
if __name__ == "__main__":
    main()