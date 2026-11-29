# Corolario 31: reconstruccion propia del espacio de 758 puntos (TD(20,37) con dos exteriores aisladas).
# Implementacion propia de la descripcion de RY seccion 12 (rayos/hueco_td.py, docstring).
import sys, os
from collections import Counter
from itertools import combinations
from math import comb, isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import torre, filas_de, primera_ronda, Bpp, Bprima, datos, algT, check_chains

def construir(g, s, c1, c2):
    lams = [x for x in range(g) if all((x + j) % g for j in range(s))]
    assert c1 + c2 <= len(lams)
    L1, L2 = lams[:c1], lams[c1:c1 + c2]
    P = 0
    pt = lambda j, x: 1 + j * g + x % g
    xs = [s * g + 1 + i for i in range(c1)]
    ys = [s * g + 1 + c1 + i for i in range(c2)]
    m = s * g + c1 + c2 + 1
    lines = [frozenset([P] + [pt(j, x) for x in range(g)]) for j in range(s)]
    lines += [frozenset((P, x)) for x in xs + ys]
    for a in range(g):
        for b in range(g):
            B = [pt(j, a * j + b) for j in range(s)]
            B += [xs[i] for i, l in enumerate(L1) if b == (l * a) % g]
            B += [ys[i] for i, l in enumerate(L2) if b == (l * (a - 1)) % g]
            lines.append(frozenset(B))
    return m, lines

def lineal(m, lines):
    cnt = Counter()
    for L in lines:
        for pq in combinations(sorted(L), 2):
            cnt[pq] += 1
    return len(cnt) == comb(m, 2) and set(cnt.values()) == {1}

def run(g, s, c1, c2, verbose=True):
    m, lines = construir(g, s, c1, c2)
    ok = lineal(m, lines)
    rays = sorted((len(L) - 1 for L in lines if 0 in L), reverse=True)
    ells = sorted((len(L) for L in lines if 0 not in L), reverse=True)
    W, e, H, J, E = datos(rays, ells)
    T = torre(rays, rays[0])
    k, Z, Hs = T['k'], T['Z'], T['Hs']
    h = len(Z)
    filas = filas_de(Hs)
    N1 = k >= h + J + 1
    N2 = all(filas[j] >= k - j for j in range(J + 1))
    q1, W1, delta = primera_ronda(k, filas, E)
    okB, pide = Bpp(k, h, J, E, e, q1, W1, delta)
    okBp, pideP = Bprima(k, h, J, e, q1, W1)
    rad = E[0] - 1 - (k if delta == 0 and q1 >= 1 else 0)
    kap = min(k // 2, isqrt(rad))
    print(f"(g,s,c1,c2)=({g},{s},{c1},{c2}) m={m} lineal={ok} rayos={Counter(rays)} ext={sorted(Counter(ells).items(), reverse=True)}")
    print(f"   W={W} e={e} H={H} J={J} k={k} h={h} E1={E[0]} N1={N1} N2={N2} q1={q1} W1={W1} delta={delta} rad={rad} kappa={kap}")
    print(f"   (B'') pide {pide} vale {okB} | (B') pide {pideP} | #E_i>=k: {sum(1 for x in E if x >= k)} | g_L>=J+1: {rays[0] >= J + 1}")
    res = algT(k, filas, E)
    if res[0]:
        c_ok, msg = check_chains(k, Hs, res[1], E)
    else:
        c_ok = False
    print(f"   T termina {res[0]} rondas {len(res[2])} cadenas OK {c_ok}")
    return E

if __name__ == '__main__':
    # suma de pares por (H2)
    run(37, 20, 14, 3)
    for (g, s, c1, c2) in [(7, 3, 4, 0), (11, 3, 7, 0), (13, 3, 8, 0), (17, 3, 13, 0)]:
        run(g, s, c1, c2)
