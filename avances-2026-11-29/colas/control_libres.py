# Control del Teorema A: r_j >= phi_j (filas libres finales de largo >= j), pérdida <= W,
# y de la cota W <= floor(x/2) + C(J,2). Modos: catalogo M | azar N semilla | numerico N semilla.
import sys, random
from math import comb
from collections import Counter
from base import *

st = Counter()
peor = {"W": None, "perd": None}
ej = {}

def control(n, K, sec, b, etiqueta):
    k = n - K
    tr = []
    ch = dprima(n, K, sec, tr)
    if ch is None:
        st["D' falla"] += 1
        return
    libres = tr[-1]["final_libres"] if tr else sorted([k]*K + list(range(1, k)))
    area_libre = sum(libres)
    W = b - area_libre
    big = [m for m in sec if m >= 3]
    J = max(big) - 2 if big else 0
    phi = [sum(1 for f in libres if f >= j) for j in range(1, k + 1)]
    st["casos"] += 1
    cota = k//2 + comb(J, 2)
    if W > cota:
        st["W > floor(x/2)+C(J,2)"] += 1
        ej.setdefault("W", (etiqueta, n, K, sorted(big, reverse=True), W, cota))
    if peor["W"] is None or cota - W < peor["W"][0]:
        peor["W"] = (cota - W, n, K, k, J, W, sorted(big, reverse=True)[:12])
    for orden in (False, True):
        for quitar in ("medio", "cola"):
            fl = pisos(n, K, ch, orden=orden, quitar=quitar)
            if fl is None:
                st["sin pisos"] += 1
                continue
            rs = [r for c, r, U in fl]
            Us = [U for c, r, U in fl]
            assert sum(Us) == b, "suma de unidades distinta de b"
            vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
            perd = sum(Us) - sum(vs)
            clave = (orden, quitar)
            st[("pisos", clave)] += 1
            if any(r < f for r, f in zip(rs, phi)):
                st[("r_j < phi_j", clave)] += 1
                ej.setdefault(("phi", clave), (etiqueta, n, K, sorted(big, reverse=True), rs, phi))
            if perd > W:
                st[("perdida > W", clave)] += 1
            if perd > k - 1:
                st[("perdida > x-1", clave)] += 1
            if quitar == "medio" and orden:
                if peor["perd"] is None or W - perd < peor["perd"][0]:
                    peor["perd"] = (W - perd, n, K, k, J, W, perd)

modo = sys.argv[1]
if modo == "catalogo":
    for m, L in catalogo(4, int(sys.argv[2])):
        big = max(len(y) for y in L)
        for L0 in L:
            if len(L0) != big:
                continue
            K, x, sec, b, bext = datos(m, L, L0)
            control(m, K, sec, b, "catalogo")
elif modo == "azar":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        L0 = [y for y in L if len(y) == big][0]
        K, x, sec, b, bext = datos(m, L, L0)
        control(m, K, sec, b, "azar")
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        K = rng.randint(3, 30)
        k = rng.randint(2, 40)
        area = k*K + comb(k, 2)
        left = area
        big = []
        tope = min(K, k + 1)
        estilo = rng.random()
        while True:
            if estilo < 0.3:
                m = rng.randint(3, max(3, tope))
            elif estilo < 0.6:
                m = rng.choice([3, 3, 4, 4, 5, tope])
            else:
                m = max(3, min(tope, int(rng.expovariate(0.5)) + 3))
            if comb(m, 2) > left or rng.random() < 0.02:
                break
            big.append(m)
            left -= comb(m, 2)
        if not big:
            continue
        big.sort(reverse=True)
        J = big[0] - 2
        if J > min(K - 2, k - 1):
            continue
        ms = [m - 1 for m in big]
        b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
        h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
                 for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
        h2 = b >= k//2 + comb(J, 2) + J
        if not (h1 and h2):
            continue
        control(K + k, K, big, b, "numerico")
for kk in sorted(st, key=str):
    print(kk, st[kk])
print("peor W (cota - W, n, K, x, J, W, rectas):", peor["W"])
print("peor pérdida (W - pérdida, n, K, x, J, W, pérdida):", peor["perd"])
for kk in ej:
    print("ejemplo", kk, ej[kk])
