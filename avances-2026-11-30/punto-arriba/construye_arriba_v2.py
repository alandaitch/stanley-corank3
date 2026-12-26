"""Version con filas llenas de largo k' (tablero B'). Valida si a_p >= T, T = max de etiquetas iguales a k' en una cadena.
Construye el multicomplejo completo y lo verifica."""
import os, sys, random
from collections import Counter
from construye_arriba import datos, hvec, pisos, multicomplejo, verifica
from control_teorema_od import run_original_D

def cadenas_Bp(kp, r_full, holes, nu):
    if len(nu) <= 1 or max(nu) == 0:
        return True, []
    ok, ch, razon, W = run_original_D(kp, r_full, holes, nu)
    return ok, ch

def prueba_v2(m, L, p, L0, a_p):
    a = [1] * m; a[p] = a_p; n = sum(a)
    K, kp, xs, Z, r_full, holes, nu = datos(m, L, p, L0)
    ok, ch = cadenas_Bp(kp, r_full, holes, nu)
    if not ok: return 'D falla', None
    T = max([sum(1 for v in c if v == kp) for c in ch], default=0)
    if a_p < T: return 'a_p < T', T
    try:
        P = pisos(kp, xs, a_p, ch, n)
    except (AssertionError, ValueError) as e:
        return 'pisos', T
    capas = [(c, 1) for c in P] + [([1] * K, a_p)]
    return verifica(multicomplejo(capas), hvec(m, L, a), n), T

if __name__ == '__main__':
    from caza_pg import pg_puntos, rectas_de
    q = int(sys.argv[1]); M = int(sys.argv[2]); NT = int(sys.argv[3]); pesos = [int(x) for x in sys.argv[4].split(',')]
    rng = random.Random(q * 7 + M)
    P = pg_puntos(q)
    res = Counter(); Ts = Counter()
    for t in range(NT):
        sub = P if M >= len(P) else rng.sample(P, M)
        m = len(sub); L = rectas_de(sub, q)
        ps = list(range(m)); rng.shuffle(ps)
        for p in ps[:4]:
            cands = [x for x in L if p not in x and len(x) < m - 1]
            if not cands: continue
            K = max(len(x) for x in cands)
            L0 = [x for x in cands if len(x) == K][0]
            for a_p in pesos:
                r, T = prueba_v2(m, L, p, L0, a_p)
                res[r] += 1; Ts[T] += 1
    print('q', q, 'M', M, dict(res), 'T:', dict(Ts), flush=True)
