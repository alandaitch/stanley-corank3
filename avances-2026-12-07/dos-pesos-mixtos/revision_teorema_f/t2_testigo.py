"""Testigo de T2(m) de CONO.md, §3.5: u_m = (2m + 2, m, 2, 1, m(m + 1) - 5, 0), con s = 0.
Control con código propio: en la región, fuera de X, en T2. Con m <= 8: ningún movimiento lo cubre.
Uso: python3 t2_testigo.py MMAX"""
import sys
MMAX = int(sys.argv[1])
sys.argv = sys.argv[:1]
import region_rev as rg
import residuo_rev as rr

bad = 0
for m in range(3, MMAX + 1):
    n = 2 * m + 2
    v = (n, m, 2, 1, m * (m + 1) - 5, 0)
    s = n * m - rg.carga(v)
    ok = rg.en_R(v) and not rg.en_X(v) and rr.nucleo(n, m, s, 0)
    mov = rr.movimiento(v, {k: rr.deltas(m, k) for k in range(1, 5)}) if m <= 8 else None
    bad += not ok or mov not in (0, None)
    print(f'm={m}: u={v} s={s} en R {rg.en_R(v)} en X {rg.en_X(v)} en T2 {rr.nucleo(n, m, s, 0)} movimiento {mov}')
print('fallas:', bad)
