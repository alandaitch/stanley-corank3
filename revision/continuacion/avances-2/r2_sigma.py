# Proposiciones 9.1 y 10.3 y construcción G. Código propio.
import random, sys, time
from math import comb
from collections import Counter
from r2_nucleo import *
from r2_pilas import *
from r2_sec10 import ag

def tau(w):
    m = w // 2
    return m * (m - 1) if w % 2 == 0 else m * m

def identidad_91(G):
    L0 = max(G.lines, key=G.mass); K = G.mass(L0); n = G.n
    if (n - K) % 2: return None
    h = (n - K) // 2
    area = sum(n - 2 * j for j in range(1, h + 1))
    return 2 * (area - sum(tau(G.mass(L)) for L in G.lines if L != L0)) == sigma(G)

def espacios(rng, N, lo=10, hi=14):
    fuentes = [("PG", 3), ("PG", 5), ("PG", 7), ("AG", 4), ("AG", 5)]
    for _ in range(N):
        tp, q = rng.choice(fuentes)
        P, Ls = pg(q) if tp == "PG" else ag(q)
        sub = rng.sample(P, rng.randint(lo, min(hi, len(P))))
        pd = rng.random()
        w = {p: 2 if rng.random() < pd else 1 for p in sub}
        G = Geo(sub, Ls, w)
        if G.rank3(): yield G

def main():
    rng = random.Random(13)
    st = Counter(); t0 = time.time(); ej = []
    # (1) sigma >= 0 e identidad 9.1 fuera del catálogo
    smin = None
    for G in espacios(rng, 30000):
        s = sigma(G); st["10.3 espacios de 10 a 14 puntos"] += 1
        smin = s if smin is None else min(smin, s)
        if s < 0: st["10.3 SIGMA NEGATIVO"] += 1; ej.append(("sigma<0", sorted(G.pts), G.w))
        r = identidad_91(G)
        if r is not None:
            st["9.1 identidad probada en H par"] += 1
            if not r: st["9.1 IDENTIDAD FALLA"] += 1
    st["10.3 sigma mínimo"] = smin
    # (2) pilas todas gruesas por búsqueda exacta, n <= 13
    for G in espacios(rng, 4000, 6, 9):
        L0 = max(G.lines, key=G.mass); K = G.mass(L0)
        H = G.n - K
        if H % 2 or G.n > 13 or H < 2: continue
        s = sigma(G)
        r, e = buscar_todas_L0(G, [2] * (H // 2), 100000)
        clave = "9.1 todo grueso, sigma %s: %s" % ("=0" if s == 0 else "!=0", e)
        st[clave] += 1
        if s != 0 and r is not None: ej.append(("pila gruesa con sigma!=0", sorted(G.pts), G.w))
    # (3) construcción G y proposición 9.2
    for G in espacios(rng, 1500, 8, 16):
        L0 = max(G.lines, key=G.mass); K = G.mass(L0); n = G.n
        neg = bprima(G) < 0
        exito = False
        for m in range(1, (n - K) // 2 + 1):
            for _ in range(6):
                v = [rng.randint(0, (n - 2 * (j + 1)) // 2) for j in range(m)]
                e, info = construir_G(G, m, v, rng)
                if e == "inválida": continue
                hip, bres, formula = info
                st["G configuraciones válidas"] += 1
                if bres != formula: st["G PRESUPUESTO DISTINTO DE b'+sum(v-1)"] += 1
                if hip:
                    st["G con hipótesis de 9.2"] += 1
                    st["G con hipótesis: %s" % e] += 1
                    if e != "ok": ej.append(("9.2", sorted(G.pts), G.w, m, v, e))
                else:
                    st["G sin hipótesis: %s" % ("ok" if e == "ok" else "no")] += 1
                exito |= (e == "ok")
        if neg:
            st["G perfiles b'<0"] += 1
            st["G perfiles b'<0 con éxito"] += exito
    for k in sorted(st): print(k, st[k])
    for e in ej[:6]: print("EJ", e)
    print("%.0fs" % (time.time() - t0))

if __name__ == '__main__':
    main()
