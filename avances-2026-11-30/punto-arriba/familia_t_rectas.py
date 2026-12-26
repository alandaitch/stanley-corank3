"""S = {p} ∪ L_0 ∪ R_2 ∪ F_1 ∪ ... ∪ F_t en PG(2,q), F_j rectas sin p al azar (o subconjuntos al azar de ellas)."""
import sys, random
from caza_pg import pg_puntos, rectas_de, colineales
from tablero_arriba import tablero_MT, tablero_arriba
from control_teorema_od import run_original_D, check_criterio_OD

def recta_por(a, b, P, q):
    return [x for x in P if colineales(a, b, x, q)]

def corre_D(k, r, holes, nu):
    if len(nu) <= 1 or max(nu) == 0: return True, 0, 0
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    return ok, W, razon

q = int(sys.argv[1]); t = int(sys.argv[2]); NT = int(sys.argv[3]); frac = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
rng = random.Random(q * 100 + t)
P = pg_puntos(q); p = (0, 0, 1)
L0 = recta_por(p, (1, 0, 1), P, q); R2 = recta_por(p, (0, 1, 1), P, q)
peor = None; fallos = 0
for it in range(NT):
    S = L0 + R2
    for j in range(t):
        while True:
            a, b = rng.sample(P, 2)
            F = recta_por(a, b, P, q)
            if p not in F: break
        Fs = [x for x in F if rng.random() < frac or x in L0 or x in R2]
        S += Fs
    S = list(dict.fromkeys(S)); ip = S.index(p); m = len(S)
    L = rectas_de(S, q)
    k, r, holes, nu = tablero_MT(m, L, ip)
    e = sum(1 for x in L if ip not in x)
    ok, W, razon = corre_D(k, r, holes, nu)
    cands = [x for x in L if ip not in x and len(x) < m - 1]
    okta = None
    if cands:
        Kmax = max(len(x) for x in cands)
        for L0b in [x for x in cands if len(x) == Kmax][:2]:
            kp, r2, h2, nu2 = tablero_arriba(m, L, ip, L0b)
            if kp >= 2:
                okta = corre_D(kp, r2, h2, nu2)[0]
                if okta: break
    if not ok: fallos += 1; print('FALLA MT', q, t, m, razon, 'TA', okta, 'J', len(nu) - 1, flush=True)
    marg = (e - W) if ok else -1
    if peor is None or marg < peor[0]: peor = (marg, m, len(nu) - 1, e, W)
print(f"q={q} t={t} frac={frac} NT={NT} fallas MT={fallos} peor margen (e-W, m, J, e, W)={peor}")
