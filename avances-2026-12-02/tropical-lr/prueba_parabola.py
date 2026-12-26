# Prueba rapida: k puntos de una parabola (apices (t, 2t)) mas rectas horizontales (haz al este).
import sys, os, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-29", "arreglos"))
import arreglo

def esperado(ts, S):
    """Rectas grandes esperadas: L (si |S|>=3), y {P_p, P_q, U_s} con t_p + t_q = s."""
    k = len(ts); idx = {s: k + i for i, s in enumerate(S)}
    big = []
    if len(S) >= 3: big.append(tuple(range(k, k + len(S))))
    for p, q in itertools.combinations(range(k), 2):
        s = ts[p] + ts[q]
        if s in idx: big.append((p, q, idx[s]))
    return sorted(big)

def probar(ts, S, X0=None, pesos=None):
    k = len(ts)
    if X0 is None: X0 = max(ts) + 2 * (max(S + [2 * t for t in ts]) - min(S + [2 * t for t in ts])) + 5
    ap = [(t, 2 * t) for t in ts] + [(X0, s) for s in sorted(S, reverse=True)]
    Sord = sorted(S, reverse=True)
    cel = arreglo.celdas(ap)
    phi, nc = arreglo.suma_formal(cel)
    big = arreglo.matroide_de(phi, len(ap))
    exp = esperado(ts, Sord)
    ok = (big == exp)
    okh = None
    if pesos is not None and big is not None:
        r = arreglo.analizar(ap, pesos)
        okh = (r["puro"], r["ok_h"], r["artiniano"])
    return ok, big, exp, okh

if __name__ == "__main__":
    rng = random.Random(1)
    print(probar([1, 2, 3, 4], [3, 4, 5, 6, 7], pesos=[2, 1, 3, 1, 1, 2, 1, 1, 2]))
    print(probar([1, 2, 3, 4], [3, 4, 5, 6, 7, 20, -3], pesos=[1] * 11))
    print(probar([1, 2, 4, 7], [3, 5, 8, 6, 9, 11], pesos=[1, 2, 1, 2, 1, 1, 3, 1, 1, 2]))
    fallas = 0; tot = 0
    for it in range(60):
        k = rng.randint(3, 5)
        ts = sorted(rng.sample(range(1, 9), k))
        sums = sorted(set(ts[p] + ts[q] for p, q in itertools.combinations(range(k), 2)))
        S = [s for s in sums if rng.random() < 0.7]
        extra = [h for h in range(0, 20) if h not in sums and rng.random() < 0.15]
        S = S + extra
        if len(S) < 2: continue
        n = k + len(S)
        pesos = [rng.randint(1, 3) for _ in range(n)]
        if sum(pesos) > 26: pesos = [1] * n
        ok, big, exp, okh = probar(ts, S, pesos=pesos)
        tot += 1
        if not ok or okh != (True, True, True):
            fallas += 1; print("FALLA", ts, S, big, exp, okh)
    print("casos", tot, "fallas", fallas)
