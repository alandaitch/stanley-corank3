"""El testigo v_m de CONO.md, §3.5, con el blanco "tiene cuadrícula relajada" (alcance_rev.py).
Imprime el primer movimiento que lo cubre, o 0. Uso: python3 alcance_testigo.py m [m ...]"""
import sys
ms = [int(x) for x in sys.argv[1:]]
sys.argv = sys.argv[:1]
import alcance_rev as al
import residuo_rev as rr

rr.bl = al.bl
for m in ms:
    n = 2 * m + 1
    s = 1 if m % 2 == 0 else 2
    v = (n, m, 1, 1, (n * m - 7 - s) // 2, 0)
    mov = rr.movimiento(v, {k: rr.deltas(m, k) for k in range(1, 5)})
    print(f'm={m}: v_m={v}; movimiento con blanco "tiene cuadrícula": {mov}', flush=True)
