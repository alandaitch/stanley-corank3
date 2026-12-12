"""Dos puntos pesados arbitrarios (v1, v2) en geometrias generales via Teorema MT con r = 2.
L_0 = recta v1 v2. Tablero: u_0 = |L_0| - 2 filas llenas de largo k; agujeros = inyeccion phi(z) >= z de los saltos
de las dos torres (Lema MT-Tablero). Demandas: rectas que no tocan {v1, v2}. Si D termina, Stanley vale para TODO (a1, a2)."""
import os, sys, pickle, itertools
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', '..', 'avances-2026-11-29', 'algoritmo-t')))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'punto-arriba')))
from control_teorema_od import run_original_D, verify_chains_C1_C2, nu_from_ms
from tablero_arriba import todas_las_rectas

def saltos(L, v, L0, ext):
    gs = [len([x for x in R if x in ext]) for R in L if v in R and tuple(R) != tuple(L0)]
    h = max(gs) - 1 if gs else 0
    return [sum(max(0, g - c) for g in gs) for c in range(1, h + 1)]

def inyeccion(M, k):
    usados = set(); out = []
    for z in sorted(M):
        y = z
        while y in usados: y += 1
        if y > k - 1: return None
        usados.add(y); out.append(y)
    return out

def tablero_dos(m, L, v1, v2):
    L0 = [R for R in L if v1 in R and v2 in R][0]
    ext = set(range(m)) - set(L0)
    k = len(ext); u0 = len(L0) - 2
    M = saltos(L, v1, L0, ext) + saltos(L, v2, L0, ext)
    holes = inyeccion(M, k)
    ms = [len(R) - 1 for R in L if v1 not in R and v2 not in R and tuple(R) != tuple(L0)]
    return k, u0, holes, nu_from_ms(ms), L0

def corre(k, u0, holes, nu):
    if holes is None: return False, 'inyeccion'
    if len(nu) <= 1 or max(nu) == 0: return True, 'trivial'
    if u0 < 1:
        # sin filas llenas: D necesita al menos una fila de largo k
        pass
    ok, ch, razon, W = run_original_D(k, max(u0, 0), holes, nu)
    return (ok and verify_chains_C1_C2(k, max(u0, 0), holes, nu, ch)), razon

if __name__ == '__main__':
    BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
    c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
    for m in range(4, 11):
        cnt = Counter(); ejemplos = []
        for big in c10[m]:
            L = todas_las_rectas(m, big)
            for v1, v2 in itertools.combinations(range(m), 2):
                k, u0, holes, nu, L0 = tablero_dos(m, L, v1, v2)
                if k < 1 or len(L0) == m:
                    cnt['trivial'] += 1; continue
                ok, razon = corre(k, u0, holes, nu)
                cnt['ok' if ok else 'falla:' + razon.split('(')[0]] += 1
                if not ok and len(ejemplos) < 3: ejemplos.append((big, v1, v2, k, u0, holes, nu, razon))
        print('m', m, dict(cnt), flush=True)
        for e in ejemplos: print('   ejemplo', e)
