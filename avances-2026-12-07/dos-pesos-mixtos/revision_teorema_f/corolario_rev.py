"""Corolario de CONO.md, §3.5: v_m = (2m+1, m, 1, 1, H, 0). Control con código propio, 4 <= m <= MMAX.
Cota por cota, la (f) incluida. Fuera de X. Dentro de T1. Con m <= 8: ningún movimiento lo cubre (control directo).
Al final compara con induccion.en_region y no_realizables.lema6 (único uso del repo).
Uso: python3 corolario_rev.py MMAX"""
import sys
from math import comb
MMAX = int(sys.argv[1])
sys.argv = sys.argv[:1]
import region_rev as rg
import residuo_rev as rr

sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import induccion as ind
import no_realizables as nr

malos = 0
for m in range(3, MMAX + 1):
    n = 2 * m + 1
    s = 1 if m % 2 == 0 else 2
    num = n * m - 7 - s
    H = num // 2
    v = (n, m, 1, 1, H, 0)
    hm = rg.h3max(n, m, 1, 0)
    cot = {'entero': num % 2 == 0, 'a': H >= 0, 'b': 1 <= comb(m, 2), 'c': 2 <= n * (m // 2),
           'd': 3 + 1 + H <= comb(n, 2), 'e': rg.carga(v) == n * m - s, 'f': hm is not None and hm >= 1}
    enR, enX = rg.en_R(v), rg.en_X(v)
    T1 = s <= 2 * m - 4 and s <= 4 * m - 13
    mov = rr.movimiento(v, {k: rr.deltas(m, k) for k in range(1, 5)}) if m <= 8 else None
    repo = (ind.en_region(v), nr.lema6(v))
    ok = all(cot.values()) and enR and not enX and T1 and mov in (0, None) and repo == (True, False)
    if m >= 4:
        malos += not ok
    print(f'm={m}: v={v} s={s} h3max={hm}; cotas {"".join(k for k, x in cot.items() if x and len(k) == 1)}; '
          f'en R {enR}; en X {enX}; en T1 {T1}; movimiento que lo cubre {mov}; repo (en_region, lema6) {repo}; {"ok" if ok else "FALLA"}')
print('fallas con 4 <= m:', malos)
