# Controles de las hipótesis del Teorema P.
#  1. La construcción con C = 0 o con V3 = 0.
#  2. La construcción sin la cota k_q <= n - 1, con n >= 4.
#  3. Con n = 2, la cota k_q <= n - 1 hace falta: un vector sin ella y sin solución de DS′.
# Uso: python3 extras.py SEG
import sys, os, signal, time
from collections import Counter
from itertools import combinations_with_replacement as cwr
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(1, os.path.dirname(AQUI))
from construccion import Falla, parejas, disposicion_maxima, quita, verifica_sol
from lib_seg import resuelve_ds

SEG = int(sys.argv[1])
signal.alarm(SEG)
t0 = time.time()


def corre(n, m, kmax, filtro, nombre, cnt):
    for ks in cwr(range(kmax + 1), n):
        if sum(ks) % 2:
            continue
        C = sum(ks) // 2
        vmax = sum((m - 2 * k) // 3 for k in ks)
        for V3 in range(0, vmax + 1):
            if not filtro(C, V3, ks):
                continue
            try:
                disp = disposicion_maxima(n, m, parejas(ks, 'orden'), 'orden')
                sol = quita(disp, V3)
            except Falla as ex:
                cnt[nombre + ' falla_borrador'] += 1
                if cnt[nombre + ' falla_borrador'] <= 5:
                    print('  FALLA', nombre, (n, m, ks, V3), ex)
                continue
            f, d = verifica_sol(sol, C, V3)
            cnt[nombre + (' falla' if f else ' ok')] += 1
            if f and cnt[nombre + ' falla'] <= 5:
                print('  FALLA', nombre, (n, m, ks, V3), f)


cnt = Counter()
print('1. C = 0 o V3 = 0, n par <= 10, m <= 14')
for n in (2, 4, 6, 8, 10):
    for m in range(1, 15):
        corre(n, m, min(n - 1, m // 2), lambda C, V3, ks: C == 0 or V3 == 0, 'C0_o_V0', cnt)
print('  ', {k: v for k, v in cnt.items() if k.startswith('C0')}, '%.0fs' % (time.time() - t0))
print('2. Sin la cota k_q <= n - 1: n = 4, 6, 8 y k_q <= m/2')
for n, mmax in ((4, 16), (6, 16), (8, 14)):
    for m in range(1, mmax + 1):
        if m // 2 <= n - 1:
            continue
        corre(n, m, m // 2, lambda C, V3, ks, n=n: C >= 1 and V3 >= 1 and max(ks) > n - 1, 'sin_cota', cnt)
print('  ', {k: v for k, v in cnt.items() if k.startswith('sin_cota')}, '%.0fs' % (time.time() - t0))
print('3. n = 2 sin la cota: k = (5, 3), x = (0, 1), m = 10. Vector (2, 10, 0, 4, 0, 1).')
r = resuelve_ds(2, 10, 0, 4, 0, 1)
print('   DS′:', r if isinstance(r, str) else 'tiene solución')
lista = []
for m in range(3, 17):
    for k1 in range(0, m // 2 + 1):
        for k2 in range(k1 % 2, k1 + 1, 2):
            C = (k1 + k2) // 2
            if C < 1 or k1 <= 1:
                continue
            vmax = (m - 2 * k1) // 3 + (m - 2 * k2) // 3
            for V3 in range(1, vmax + 1):
                lista.append((m, C, V3))
lista = sorted(set(lista))
sinsol = []
for (m, C, V3) in lista:
    r = resuelve_ds(2, m, 0, C, 0, V3)
    if r == 'unsat':
        sinsol.append((2, m, 0, C, 0, V3))
    elif r == 'unknown':
        print('   SIN DECIDIR', (2, m, 0, C, 0, V3))
print('   n = 2, m <= 16: vectores por q sin la cota', len(lista), 'sin solución de DS′', len(sinsol))
print('   primeros', sinsol[:8])
print('FIN %.0fs' % (time.time() - t0))
