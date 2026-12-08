# Cruce de la construcción con el modelo z3 de DS′ (lib_seg.py).
# Toma casos al azar, fija las incógnitas de DS′ en la solución construida
# y pide a z3 que acepte las condiciones de DS′ y los conteos.
# Compara la cuadrícula de z3 con la del constructor.
# Uso: python3 fijas_z3.py SEG NCASOS SEMILLA
import sys, os, signal, time, random
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(1, os.path.dirname(AQUI))
import z3
from lib_seg import modelo_ds, extrae, construye
from construccion import construye_caso

SEG, NCASOS, SEMILLA = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
signal.alarm(SEG)
t0 = time.time()
rng = random.Random(SEMILLA)
cnt = Counter()
hechos = 0
while hechos < NCASOS and time.time() - t0 < SEG - 60:
    n = rng.choice([2, 4, 6, 8, 10])
    m = rng.randint(3, 16)
    kmax = min(n - 1, m // 2)
    ks = [rng.randint(0, kmax) for _ in range(n)]
    if sum(ks) % 2 or sum(ks) < 2:
        continue
    vmax = sum((m - 2 * k) // 3 for k in ks)
    if vmax < 1:
        continue
    V3 = rng.randint(1, vmax)
    C = sum(ks) // 2
    modo = rng.choice(['orden', 'azar'])
    sol, disp, traza = construye_caso(n, m, ks, V3, modo, rng)
    S, var, c = modelo_ds(n, m, timeout_ms=60000)
    S.add(c['H'] == 0, c['C'] == C, c['V'] == 0, c['V3'] == V3)
    for key in ('s', 'h', 't', 'g', 'c', 'v', 'z', 'gam'):
        for x, val in zip(var[key], sol[key]):
            S.add(x == val)
    for key in ('es', 'ew', 'gl'):
        S.add(var[key] == sol[key])
    r = S.check()
    hechos += 1
    if r != z3.sat:
        cnt['rechaza_' + str(r)] += 1
        print('Z3 RECHAZA', (n, m, ks, V3, modo), r)
        continue
    sol2, val = extrae(n, m, S.model(), var)
    if val != construye(sol):
        cnt['cuadricula_distinta'] += 1
        print('CUADRICULA DISTINTA', (n, m, ks, V3, modo))
        continue
    cnt['acepta'] += 1
    for k_ in traza:
        cnt['traza ' + k_] += 1
print('RESUMEN', dict(sorted(cnt.items())))
print('FIN %.0fs' % (time.time() - t0))
