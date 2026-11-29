# Busqueda dirigida: datos del Lema 23 con (B'') y sin (B'), q1 >= 1. Ahi el Lema 28 aporta algo nuevo.
# Uso: python3 rt_borde28.py semilla segundos
import sys, os, random, time
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import primera_ronda, Bpp, Bprima, check_chains
from rt_control28 import T_instr, Hs_from

def gen(rng):
    k = rng.randint(6, 70)
    h = rng.randint(0, min(k - 3, k // 2))
    J = rng.randint(2, min(k - h - 1, 12))
    Z = sorted(rng.sample(range(1, k), h)) if h else []
    r = rng.randint(1, J + 2)
    filas = sorted([k] * r + [x for x in range(1, k) if x not in Z], reverse=True)
    if len(filas) < J + 1 or any(filas[j] < k - j for j in range(J + 1)):
        return None
    area = sum(filas)
    # demandas cerca del maximo: e chico y positivo
    target_e = rng.randint(0, max(1, area // rng.choice([4, 8, 16, 32])))
    budget = area - target_e  # = 2 nu1 + nu2 + ... + nuJ
    # perfil de forma: nu_i ~ budget * w_i
    w = sorted([rng.random() ** rng.choice([0.5, 1, 2, 4]) for _ in range(J)], reverse=True)
    tot = 2 * w[0] + sum(w[1:])
    nu = [max(1, int(budget * x / tot)) for x in w]
    for i in range(J - 2, -1, -1):
        if nu[i] <= nu[i + 1]:
            nu[i] = nu[i + 1] + 1
    for i in range(2, J + 1):
        beta = nu[i - 2] - nu[i - 1]
        if not any(nu[i - 1] - k <= comb(v, 2) - i * v for v in range(1, beta + 1)):
            return None
    e = area - (2 * nu[0] + sum(nu[1:]))
    return k, r, Z, len(Z), J, filas, nu, e

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
st = dict(datos=0, nuevo=0, nuevo_falla=0, nuevo_borde=0, nuevo_sqrt=0, falla_total=0, maxmargen_falla=None, chain_bad=0)
ej = []
while time.time() - t0 < secs:
    d = gen(rng)
    if d is None: continue
    k, r, Z, h, J, filas, nu, e = d
    st['datos'] += 1
    q1, W1, delta = primera_ronda(k, filas, nu)
    if W1 is None: continue
    okB, pide = Bpp(k, h, J, nu, e, q1, W1, delta)
    okP, pideP = Bprima(k, h, J, e, q1, W1)
    res = T_instr(k, filas, nu, Z)
    if not res['ok']:
        st['falla_total'] += 1
        if pide is not None:
            mg = e - pide
            st['maxmargen_falla'] = mg if st['maxmargen_falla'] is None else max(mg, st['maxmargen_falla'])
    if q1 >= 1 and okB and not okP:
        st['nuevo'] += 1
        if e - pide <= 2: st['nuevo_borde'] += 1
        if pideP - pide > 1: st['nuevo_sqrt'] += 1
        if not res['ok']:
            st['nuevo_falla'] += 1
            if len(ej) < 10: ej.append((k, r, Z, nu, e, q1, W1, delta, pide))
        else:
            ok, _ = check_chains(k, Hs_from(filas, k), res['cad'], nu)
            if not ok: st['chain_bad'] += 1
print(seed, st)
for x in ej: print(" ej", x)
