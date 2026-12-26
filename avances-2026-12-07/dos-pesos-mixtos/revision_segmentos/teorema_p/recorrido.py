# Recorrido de la construcción del Teorema P.
# Recorre todo multiconjunto de valores k_q y todo V3 posible.
# Uso: python3 recorrido.py SEG MODO NS MMIN MMAX SEMILLA SALIDA
#   MODO: orden (parejas vecinas), azar (parejas y elecciones al azar), todas (toda forma de armar las parejas).
#   NS: lista de n pares separados por coma, por ejemplo 2,4,6,8,10.
import sys, os, signal, time, random, json
from collections import Counter
from itertools import combinations_with_replacement as cwr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from construccion import (Falla, parejas, todas_parejas, disposicion_maxima, quita,
                          firma, verifica_sol, rasgos_caso)

SEG = int(sys.argv[1])
MODO = sys.argv[2]
NS = [int(x) for x in sys.argv[3].split(',')]
MMIN, MMAX, SEMILLA = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
SALIDA = sys.argv[7]
signal.alarm(SEG)
t0 = time.time()
rng = random.Random(SEMILLA)
cache = {}
glob = Counter()
rz = Counter()
fallas_f = open(SALIDA + '_fallas.jsonl', 'w')
nfallas = 0


def anota_falla(rec):
    global nfallas
    nfallas += 1
    if nfallas <= 2000:
        fallas_f.write(json.dumps(rec) + '\n')
    if nfallas <= 20:
        print('FALLA', rec)
        sys.stdout.flush()


for n in NS:
    for m in range(MMIN, MMAX + 1):
        kmax = min(n - 1, m // 2)
        loc = Counter()
        tm = time.time()
        cache = {}
        for ks in cwr(range(kmax + 1), n):
            C2 = sum(ks)
            if C2 % 2 or C2 < 2:
                continue
            C = C2 // 2
            vmax = sum((m - 2 * k) // 3 for k in ks)
            if vmax < 1:
                continue
            if MODO == 'orden':
                listas = [parejas(ks, 'orden')]
            elif MODO == 'todas':
                listas = todas_parejas(ks)
            else:
                listas = [None]
            for prs in listas:
                if MODO != 'azar':
                    tr0 = Counter()
                    try:
                        disp = disposicion_maxima(n, m, prs, 'orden', None, tr0)
                    except Falla as ex:
                        anota_falla(dict(n=n, m=m, ks=ks, prs=prs, paso='disposicion', msg=str(ex)))
                        loc['falla_borrador'] += vmax
                        continue
                for V3 in range(1, vmax + 1):
                    loc['casos'] += 1
                    if MODO == 'azar':
                        tr0 = Counter()
                        try:
                            prs = parejas(ks, 'azar', rng)
                            disp = disposicion_maxima(n, m, prs, 'azar', rng, tr0)
                        except Falla as ex:
                            anota_falla(dict(n=n, m=m, ks=ks, prs=prs, V3=V3, paso='disposicion', msg=str(ex)))
                            loc['falla_borrador'] += 1
                            continue
                    tr = Counter(tr0)
                    try:
                        sol = quita(disp, V3, tr)
                    except Falla as ex:
                        anota_falla(dict(n=n, m=m, ks=ks, prs=prs, V3=V3, paso='quita', msg=str(ex)))
                        loc['falla_borrador'] += 1
                        continue
                    key = firma(sol)
                    if key not in cache:
                        f, d = verifica_sol(sol, C, V3)
                        cache[key] = f
                        loc['soluciones_distintas'] += 1
                    f = cache[key]
                    if f:
                        loc['falla_verificacion'] += 1
                        anota_falla(dict(n=n, m=m, ks=ks, prs=prs, V3=V3, paso='verificacion',
                                         fallas=[list(map(str, x)) for x in f],
                                         sol={k: sol[k] for k in ('s', 'g', 'c', 'v', 'z', 'gam')}))
                    else:
                        loc['ok'] += 1
                    for k_ in tr:
                        if tr[k_]:
                            rz[k_] += 1
                    for k_, v_ in rasgos_caso(disp, sol).items():
                        if v_:
                            rz[k_] += 1
        glob.update(loc)
        print('n=%d m=%2d' % (n, m), dict(loc), '%.1fs' % (time.time() - tm))
        sys.stdout.flush()
fallas_f.close()
print('MODO', MODO, 'NS', NS, 'm', (MMIN, MMAX), 'semilla', SEMILLA)
print('TOTAL', dict(glob))
print('RASGOS', dict(sorted(rz.items())))
print('FIN %.0fs' % (time.time() - t0))
