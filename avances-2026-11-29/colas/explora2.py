# Busca casos con pérdida alta y con unidades del medio. Imprime trazas.
import sys, random
from collections import Counter
from base import *

rng = random.Random(int(sys.argv[2]))
mejores = []
st = Counter()
for it in range(int(sys.argv[1])):
    q, sub, r = azar(rng, qs=(5, 7, 11), nmax=40)
    if r is None:
        continue
    m, L = r
    big = max(len(y) for y in L)
    for L0 in L:
        if len(L0) != big:
            continue
        K, x, sec, b, bext = datos(m, L, L0)
        tr = []
        ch = dprima(m, K, sec, tr)
        if ch is None:
            continue
        fl = pisos(m, K, ch, orden=True)
        rs = [r_ for c, r_, U in fl]
        Us = [U for c, r_, U in fl]
        mid = sum(U - r_ for U, r_ in zip(Us, rs))
        sub_ = sum(max(0, rs[i + 1] - rs[i]) for i in range(len(rs) - 1))
        perd = mid + sub_
        st["casos"] += 1
        st["con medio"] += mid > 0
        mejores.append((x - 1 - perd, -mid, m, K, x, b, bext, ch, rs, Us, tr))
        break
mejores.sort(key=lambda t: (t[0], t[1]))
print(st)
for t in mejores[:int(sys.argv[3])]:
    hol, mid, m, K, x, b, bext, ch, rs, Us, tr = t
    print("holgura", hol, "medio", -mid, "m", m, "K", K, "x", x, "b", b, "bext", bext)
    print("  cadenas", ch)
    print("  r", rs)
    print("  U", Us)
    for info in tr:
        if "p" in info:
            print("   ronda p=%d fp=%d q=%d u=%s f=%s sal=%s" % (info["p"], info["fp"], info["q"], info["u"], info["f"], info["sal"]))
        else:
            print("   libres finales", info["final_libres"])
