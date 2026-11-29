# Datos numéricos admisibles (identidad de área, (1), (2), J <= min(K-2,k-1)).
# Pregunta 1: ¿las etiquetas regulares menores que k se repiten entre rondas?
# Pregunta 2: ¿la etiqueta de nivel uno decrece estrictamente bajo k?
# Pregunta 3: ¿vale la pérdida <= x-1 con datos sólo numéricos?
import sys
from math import comb
from collections import Counter
from base import dprima, pisos

def hip(K, k, big):
    ms = [m - 1 for m in big]
    J = max(ms) - 1
    area = k*K + comb(k, 2)
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
             for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
    return h1, b >= k//2 + comb(J, 2) + J, b

st = Counter()
ej = {}
amax = int(sys.argv[1])
for K in range(3, 40):
    for k in range(1, 40):
        area = k*K + comb(k, 2)
        if area > amax:
            break
        def rec(prefix, maxsize, left):
            if prefix:
                yield prefix
            for m in range(maxsize, 2, -1):
                if comb(m, 2) <= left and m - 2 <= min(k - 1, K - 2):
                    prefix.append(m)
                    yield from rec(prefix, m, left - comb(m, 2))
                    prefix.pop()
        for big in rec([], K, area):
            h1, h2, b = hip(K, k, big)
            if not (h1 and h2):
                continue
            tr = []
            ch = dprima(K + k, K, list(big), tr)
            st["casos"] += 1
            if ch is None:
                st["D' falla"] += 1
                continue
            # etiquetas regulares
            reg = []
            niv1 = []
            for info in tr:
                if "p" not in info:
                    continue
                reg.append([u for (i, u, f) in info["reg"][1:] if u < k])
                if info["cadena"]:
                    niv1.append(info["cadena"][0])
            plano = [u for r in reg for u in r]
            if len(plano) != len(set(plano)):
                st["regulares repetidas"] += 1
                ej.setdefault("reg", (K, k, list(big), ch))
            n1 = [v for v in niv1 if v < k]
            if any(niv1[i] < niv1[i + 1] for i in range(len(niv1) - 1)):
                st["nivel uno crece"] += 1
                ej.setdefault("crece", (K, k, list(big), ch))
            if len(n1) != len(set(n1)):
                st["nivel uno repite bajo k"] += 1
                ej.setdefault("rep1", (K, k, list(big), ch))
            fl = pisos(K + k, K, ch, orden=True)
            if fl is None:
                st["sin pisos"] += 1
                continue
            rs = [r for c, r, U in fl]
            Us = [U for c, r, U in fl]
            perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
            if perd > k - 1:
                st["perdida > x-1"] += 1
                ej.setdefault("perd", (K, k, list(big), ch, rs, Us))
            st[("perd - (x-1)", min(0, max(-3, perd - (k - 1))))] += 1
for kk in sorted(st, key=str):
    print(kk, st[kk])
for kk in ej:
    print(kk, ej[kk])
