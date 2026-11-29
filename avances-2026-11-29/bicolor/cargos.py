# u0 = 1: cargos reales del Lema 2 de INF sobre el tablero perforado.
# Cargo regular: f_i - u_i unidades a las reservas o agujeros más altos entre f_p y f_i. Cargo de salida: cada reserva en [v, w).
# Sólo cargos (sin pares pendientes, porque el final normal no es un estado sin filas). Compara con J_E por agujero.
import pickle, sys
from bisect import bisect_left
def corre(x, rows, ms, holes):
    free = sorted(rows); ms = [m for m in ms if m >= 2]
    J = max(ms) - 1; nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]; p = J
    res = {("h", h): 0 for h in holes}; inc = 0
    def reservas_entre(a, b):            # reservas con a < longitud < b, de mayor a menor
        return sorted([k for k in res if a < k[1] < b], key=lambda k: -k[1])
    while p >= 1 and any(nu[1:p + 1]):
        f = lambda i: free[-(i + 1)]
        o = [min(x, f(p) + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= o[q + 1]: q += 1
        if q:
            inc += o[0] - o[1]
            for i in range(0, q + 1):
                d = f(i) - o[i]
                if d > 0:
                    cand = reservas_entre(f(p), f(i))
                    assert len(cand) >= d, "faltan reservas para el cargo regular"
                    for k in cand[:d]: res[k] += 1
            for i in range(1, q + 1): nu[i] -= o[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            if nu[i] == 0: continue
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, nu[i]); w = free[pos]; del free[pos]
                for k in res:
                    if nu[i] <= k[1] < w: res[k] += 1
                res[("r", w, len(res))] = 0
            nu[i] = 0
        p = q
    # sin pares pendientes: sólo cargos (el final normal no es un estado sin filas)
    hmax = max([v for k, v in res.items() if k[0] == "h"], default=0)
    htot = sum(v for k, v in res.items() if k[0] == "h")
    return inc, hmax, htot, sum(v for k, v in res.items() if k[0] == "r")
def caso(x, a0, mi, me):
    mi = [m for m in mi if m >= 2]; JO = max(mi) - 1 if mi else 0
    RO = [sum(max(0, m - c) for m in mi) for c in range(1, JO + 1)]
    rows = [x] * a0 + [l for l in range(1, x) if l not in RO]
    JE = max(m for m in me if m >= 2) - 1
    return JO, JE, corre(x, rows, me, RO)
for q in (7, 11, 13):
    x = q * q - q; JO, JE, (inc, hmax, htot, rtot) = caso(x, q, [q] * (q - 1), [q - 1] * (q * q))
    print("AG(2,%d) menos recta: x=%d J_O=%d J_E=%d b_E=%d | incrementos %d (cota %d) | cargo máx por agujero %d (cota J_E=%d) | agujeros %d (cota %d) | reservas pares %d" % (q, x, JO, JE, q * q, inc, x // 2, hmax, JE, htot, JO * JE, rtot))
mx = 0; tot = 0
for fn in sys.argv[1:]:
    for f in pickle.load(open(fn, "rb")):
        if f["u0"] != 1 or not [m for m in f["me"] if m >= 2]: continue
        JO, JE, (inc, hmax, htot, rtot) = caso(f["x"], f["a0"], f["mi"], f["me"])
        tot += 1; mx = max(mx, hmax - JE)
print("corridas u0=1 con proceso par:", tot, "máx (cargo por agujero - J_E):", mx)
