import os, sys

sys.setrecursionlimit(10000)

RCB = tuple((i // 9, 9 + i % 9, 18 + (i // 27) * 3 + (i % 9) // 3) for i in range(81))
UNITS = (
  tuple(tuple(r * 9 + c for c in range(9)) for r in range(9))
  + tuple(tuple(r * 9 + c for r in range(9)) for c in range(9))
  + tuple(tuple((b // 3 * 3 + dr) * 9 + b % 3 * 3 + dc for dr in range(3) for dc in range(3)) for b in range(9))
)
UMASK = tuple((1 << r) | (1 << c) | (1 << b) for r, c, b in RCB)
PEERS = tuple(tuple(j for j in range(81) if j != i and (RCB[j][0] == r or RCB[j][1] == c or RCB[j][2] == b)) for i, (r, c, b) in enumerate(RCB))
CAND = [(i.bit_count(), (i & -i).bit_length() if i else 0) for i in range(512)]

def solve(b, u, cm, q, dirty, rem, RCB=RCB, PEERS=PEERS, CAND=CAND, UNITS=UNITS, UMASK=UMASK):
  while True:
    while q:
      i = q.pop(); m = cm[i]
      if not m: continue
      r, c, bx = RCB[i]; b[i] = 48 + CAND[m][1]; cm[i] = 0; rem -= 1
      if not rem: return b
      u[r] |= m; u[c] |= m; u[bx] |= m; dirty |= UMASK[i]; nm = ~m
      for p in PEERS[i]:
        cp = cm[p]
        if cp:
          np = cp & nm
          if np != cp:
            if not np: return None
            cm[p] = np; dirty |= UMASK[p]
            if not (np & (np - 1)): q.append(p)
    if not dirty: break
    while dirty:
      ub = dirty & -dirty; dirty ^= ub; uid = ub.bit_length() - 1
      used = u[uid]
      if used == 0x1FF: continue
      unit = UNITS[uid]; once = twice = 0
      for i in unit: m = cm[i]; twice |= once & m; once |= m
      if (used | once) != 0x1FF: return None
      singles = once & ~twice
      if singles:
        for i in unit:
          ci = cm[i]
          if ci:
            hit = ci & singles
            if hit:
              if hit & (hit - 1): return None
              cm[i] = hit; q.append(i)
        break
    else:
      break
  bi = -1; bc = 10; bm = 0
  for i in range(81):
    m = cm[i]
    if m:
      cnt = CAND[m][0]
      if cnt < bc:
        bc = cnt; bi = i; bm = m
        if cnt == 2: break
  m = bm
  while m:
    bit = m & -m; m ^= bit
    if m: nb, nu, ncm, nq = b.copy(), u.copy(), cm.copy(), [bi]
    else: nb, nu, ncm, nq = b, u, cm, q; nq.append(bi)
    ncm[bi] = bit
    res = solve(nb, nu, ncm, nq, 0, rem)
    if res is not None: return res
  return None

def main(RCB=RCB):
  name = os.listdir("/input")[0]
  fd = os.open("/input/" + name, os.O_RDONLY); chunks = []
  while chunk := os.read(fd, 65536): chunks.append(chunk)
  os.close(fd)
  data = chunks[0] if len(chunks) == 1 else b"".join(chunks)
  lines = data.splitlines(); n = int(lines[0]); out = bytearray()
  for line in lines[1:1 + n]:
    b = [0 if ch == 48 else ch for ch in line]
    u = [0] * 27; rem = 0
    for i, d in enumerate(b):
      if d: m = 1 << (d - 49); r, c, bx = RCB[i]; u[r] |= m; u[c] |= m; u[bx] |= m
      else: rem += 1
    if rem:
      cm = [0] * 81; q = []
      for i in range(81):
        if not b[i]:
          r, c, bx = RCB[i]; m = ~(u[r] | u[c] | u[bx]) & 0x1FF; cm[i] = m
          if m and not (m & (m - 1)): q.append(i)
      res = solve(b, u, cm, q, 0x7FFFFFF, rem)
    else: res = b
    out.extend(res); out.append(10)
  out_fd = os.open("/output/" + name.rsplit(".", 1)[0] + ".out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
  mv = memoryview(out)
  while mv: mv = mv[os.write(out_fd, mv):]
  os.close(out_fd)
  os._exit(0)

if __name__ == "__main__":
  main()
