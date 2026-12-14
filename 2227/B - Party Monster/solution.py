import sys
 
 
def solve() -> None:
  input = sys.stdin.readline
  t_line = input().strip()
  if not t_line:
    return
  t = int(t_line)
 
  out = []
  for _ in range(t):
    n = int(input().strip())
    s = input().strip()
 
    balance = 0
    for ch in s:
      if ch == "(":
        balance += 1
      else:
        balance -= 1
 
    out.append("YES" if balance == 0 else "NO")
 
  sys.stdout.write("
".join(out) + "
")
 
 
if __name__ == "__main__":
  solve()