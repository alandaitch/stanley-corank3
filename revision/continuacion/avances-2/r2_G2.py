# Segunda pasada: proposición 9.2 con (G1), (G2) y el lema 9.2', incluidos k'=0 y J'=0. Código propio.
import random
from math import comb
from collections import Counter
from r2_nucleo import *
from r2_pilas import datos, bprima
from r2_sigma import espacios

def hip_92p(n, K, sec):
    k = n - K
    if not sec: return True, 0
    J = max(sec) - 2
    R = {i: sum(max(m - 1 - i, 0) for m in sec) for i in range(1, J + 1)}
    beta = {i: sum(1 for m in sec if m >= i + 2) for i in range(J + 1)}
    bp = K * k + comb(k, 2) - sum(comb(m, 2) - 1 for m in sec)
    h1 = J < k and K >= J + 2
    h2 = all(R[i] - k < beta[i] + (i + 1) * comb(beta[i], 2) for i in R if i >= 2 and R[i] > k)
    h3 = bp >= k // 2 + comb(J, 2) + J - 1
    return h1 and h2 and h3, J

rng = random.Random(21)
st = Counter(); ej = []
for G in espacios(rng, 2500, 7, 16):
    L0 = max(G.lines, key=G.mass); n, K, secall, _ = datos(G, L0)
    l3 = secall.count(3); l4 = secall.count(4)
    h = hvec(G)
    for m in range(0, (n - K) // 2 + 1):
        for _ in range(5):
            v = [rng.randint(0, (n - 2 * (j + 1)) // 2) for j in range(m)]
            u = [n - 2 * (j + 1) - 2 * v[j] for j in range(m)]
            if any(x < 0 for x in u) or any(u[j] + v[j] < 2 for j in range(m)): continue
            if sum(u) > l3 or sum(v) > l4: continue
            sec = sorted(x for x in secall if x >= 3)
            for _ in range(sum(u)): sec.remove(3)
            for _ in range(sum(v)): sec.remove(4)
            n2 = n - 2 * m; k2 = n2 - K
            if k2 == 0:
                if sec: continue
                caso = "k'=0"; ok_h = True; J = 0
            else:
                ok_h, J = hip_92p(n2, K, sec)
                caso = "J'=0" if J <= 0 else "J'>=1"
            if not ok_h:
                st["sin hipótesis"] += 1; continue
            comps = [] if k2 == 0 else dprima_pisos(n2, K, [x - 1 for x in sec])
            pisos = []
            for j in range(m):
                parts = [2] * v[j] + [1] * u[j]; rng.shuffle(parts); pisos.append((2, parts))
            if comps is None:
                st[caso + ": D' NO CONSTRUYE"] += 1; continue
            pisos += [(1, c) for c in comps]
            ok, why = verificar(pila(pisos), h)
            st[caso + (": ok" if ok else ": FALLA")] += 1
            if not ok: ej.append((sorted(G.pts), G.w, m, v, why))
for k in sorted(st): print(k, st[k])
for e in ej[:3]: print("EJ", e)
