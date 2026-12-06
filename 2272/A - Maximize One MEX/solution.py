import sys
 
data = sys.stdin.read().split()
pos = 0
t = int(data[pos])
pos += 1
 
out = []
for _ in range(t):
  n = int(data[pos])
  k = int(data[pos + 1])
  pos += 2
  a = list(map(int, data[pos : pos + n]))
  pos += n
 
  if k == 1:
    out.append("-1")
  else:
    cut = n - k + 1
    x = max(range(cut), key=lambda i: a[i])
    y = min(range(cut, n), key=lambda i: a[i])
    if a[x] > a[y]:
      out.append(f"{x + 1} {y + 1}")
    else:
      out.append("-1")
 
print("
".join(out))