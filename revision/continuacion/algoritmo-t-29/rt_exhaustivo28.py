# Enumeracion exhaustiva de datos del Lema 23 con k chico: busca (B'') con falla de T.
# Uso: python3 rt_exhaustivo28.py kmax numax_factor segundos
import sys, os, time
from math import comb
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import primera_ronda, Bpp, check_chains
from rt_control28 import T_instr, Hs_from

kmax = int(sys.argv[1]); fac = float(sys.argv[2]); secs = float(sys.argv[3])
t0 = time.time()
st = dict(datos=0, B_q1pos=0, falla=0, B_falla=0, borde=0, tight=0, chain_bad=0)
ej = []
stop = False
for k in range(2, kmax + 1):
    numax = int(fac * k) + 2
    for h in range(0, k - 1):
        for Z in combinations(range(1, k), h):
            for J in range(1, k - h):
                for r in range(1, J + 3):
                    filas = sorted([k] * r + [x for x in range(1, k) if x not in Z], reverse=True)
                    if len(filas) < J + 1 or any(filas[j] < k - j for j in range(J + 1)):
                        continue
                    area = sum(filas)
                    for nus in combinations(range(1, numax + 1), J):
                        nu = sorted(nus, reverse=True)
                        okN3 = True
                        for i in range(2, J + 1):
                            beta = nu[i - 2] - nu[i - 1]
                            if not any(nu[i - 1] - k <= comb(v, 2) - i * v for v in range(1, beta + 1)):
                                okN3 = False; break
                        if not okN3:
                            continue
                        e = area - (2 * nu[0] + sum(nu[1:]))
                        st['datos'] += 1
                        q1, W1, delta = primera_ronda(k, filas, nu)
                        if W1 is None:
                            continue
                        okB, pide = Bpp(k, h, J, nu, e, q1, W1, delta)
                        res = T_instr(k, filas, nu, Z)
                        if q1 >= 1 and okB:
                            st['B_q1pos'] += 1
                            if e - pide <= 1: st['borde'] += 1
                        if res['ok']:
                            ok, msg = check_chains(k, Hs_from(filas, k), res['cad'], nu)
                            if not ok: st['chain_bad'] += 1
                        else:
                            st['falla'] += 1
                            if pide is not None and e == pide - 1: st['tight'] += 1
                            if okB:
                                st['B_falla'] += 1
                                if len(ej) < 10: ej.append((k, r, Z, nu, e, q1, W1, delta, pide))
                    if time.time() - t0 > secs:
                        stop = True; break
                if stop: break
            if stop: break
        if stop: break
    print("k=%d hecho" % k, st, flush=True)
    if stop: break
print("final", st, "tiempo %.0f" % (time.time() - t0))
for x in ej: print(" ej", x)
