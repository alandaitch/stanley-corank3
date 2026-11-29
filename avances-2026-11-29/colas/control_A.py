# Control del Teorema A y de sus corolarios, con las reglas de orden del Teorema 9.1.
#  (A1) r_j >= phi_j para todo piso j.            phi_j = filas libres finales de largo >= j.
#  (A2) A(u0) >= Lambda(u0) para todo u0.         Lambda(u0) = suma de las u0 filas libres finales más largas.
#  (A3) Lambda(u0) >= suma_{i<u0} (g-i)^+ si g <= x y C(g+1,2) <= área libre.
#  (A4) pérdida = suma_{j<x} (mid_j + n_j - 1)^+  (identidad exacta).
#  (A5) pérdida <= W.                              W = b - área libre (desperdicio total).
#  (A6) W <= floor(x/2) + C(J+1,2). Si hay a lo sumo J reservas: W <= floor(x/2) + C(J,2).
#  (A7, sólo evidencia) W <= floor(x/2) + C(J,2) en espacios reales.
# Modos: catalogo M | azar N semilla | numerico N semilla | sinhip N semilla
import sys, random
from math import comb, isqrt
from collections import Counter
from base import *

st = Counter()
ej = {}
maxexc = [None]

def control(n, K, sec, b, real):
    k = n - K
    tr = []
    ch = dprima(n, K, sec, tr)
    if ch is None:
        st["D' no termina"] += 1
        return
    libres = tr[-1]["final_libres"] if tr else sorted([k]*K + list(range(1, k)))
    F = sum(libres)
    W = b - F
    big = [m for m in sec if m >= 3]
    J = max(big) - 2 if big else 0
    z = sum(len(info["sal"]) for info in tr if "p" in info)
    phi = [sum(1 for f in libres if f >= j) for j in range(1, k + 1)]
    st["casos"] += 1
    if W > k//2 + comb(J + 1, 2):
        st["FALLA A6"] += 1
        ej.setdefault("A6", (n, K, sorted(big, reverse=True), W))
    if z <= J and W > k//2 + comb(J, 2):
        st["FALLA A6 (z<=J)"] += 1
    if W > k//2 + comb(J, 2):
        st["W > floor(x/2)+C(J,2)" + (" EN ESPACIO REAL" if real else " (dato numérico)")] += 1
    g = min(k, (isqrt(8*F + 1) - 1)//2)
    assert comb(g + 1, 2) <= F
    ordenados = sorted(libres, reverse=True)
    for orden in (False, True):
        fl = pisos(n, K, ch, orden=orden)
        if fl is None:
            st["sin pisos"] += 1
            continue
        rs = [r for c, r, U in fl]
        Us = [U for c, r, U in fl]
        assert sum(Us) == b
        vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
        perd = b - sum(vs)
        st["pilas"] += 1
        if any(r < f for r, f in zip(rs, phi)):
            st["FALLA A1"] += 1
        ident = sum(max(0, (Us[j] - rs[j]) + (Us[j + 1] - Us[j] + 1) - 1) for j in range(k - 1))
        if ident != perd:
            st["FALLA A4"] += 1
            ej.setdefault("A4", (n, K, sorted(big, reverse=True), perd, ident))
        if perd > W:
            st["FALLA A5"] += 1
        if perd > k - 1:
            st["pérdida > x-1" + (" EN ESPACIO REAL" if real else " (dato numérico)")] += 1
        if maxexc[0] is None or perd - (k - 1) > maxexc[0][0]:
            maxexc[0] = (perd - (k - 1), n, K, k, J, perd, W)
        for u0 in range(1, k + 2):
            A = sum(min(v, u0) for v in vs)
            lam = sum(ordenados[:u0])
            esc = sum(max(0, g - i) for i in range(u0))
            st["u0"] += 1
            if A < lam:
                st["FALLA A2"] += 1
            if lam < esc:
                st["FALLA A3"] += 1
                ej.setdefault("A3", (n, K, sorted(big, reverse=True), u0, lam, esc, libres))
            st[("A - Lambda", min(A - lam, 3))] += 1

def numerico(rng, hip):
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
        return None
    big.sort(reverse=True)
    J = big[0] - 2
    if J > min(K - 2, k - 1):
        return None
    ms = [m - 1 for m in big]
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    if hip:
        h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
                 for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
        h2 = b >= k//2 + comb(J, 2) + J
        if not (h1 and h2):
            return None
    return K + k, K, big, b

modo = sys.argv[1]
if modo == "catalogo":
    for m, L in catalogo(4, int(sys.argv[2])):
        big = max(len(y) for y in L)
        for L0 in L:
            if len(L0) != big:
                continue
            K, x, sec, b, bext = datos(m, L, L0)
            control(m, K, sec, b, True)
elif modo == "azar":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        L0 = rng.choice([y for y in L if len(y) == big])
        K, x, sec, b, bext = datos(m, L, L0)
        control(m, K, sec, b, True)
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        d = numerico(rng, modo == "numerico")
        if d is not None:
            control(*d, False)
for kk in sorted(st, key=str):
    print(kk, st[kk])
print("máximo de pérdida - (x-1): (exceso, n, K, x, J, pérdida, W) =", maxexc[0])
for kk in ej:
    print("ejemplo", kk, ej[kk])
