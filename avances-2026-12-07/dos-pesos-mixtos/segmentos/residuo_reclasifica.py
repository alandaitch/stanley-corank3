"""Aplica R-sat con delta libre a los vectores sin cubrir de registros del residuo total (TEOREMA_R_SAT.md, §7).

Los registros de n = 11 y n = 13 vienen de la versión anterior de saturados.hipotesis, que pedía delta en {0, 1, 2}.
La versión actual pide 0 <= delta <= p y nada más cambia. R-sat es el último paso del residuo total.
Así, solo pueden cambiar de clase los vectores que la versión anterior dejó sin cubrir.

Uso: python3 residuo_reclasifica.py residuo_total_n11.log residuo_total_n13.log
"""
import re
import sys

import saturados as S

CLASES = ('OTRO', 'saturado sin R-sat', 'exceso')

for f in sys.argv[1:]:
    for linea in open(f, encoding='utf-8'):
        mo = re.match(r"^\s+(.+?) \((\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\)", linea)
        if not mo or not mo.group(1).startswith(CLASES):
            continue
        v = tuple(int(mo.group(k)) for k in range(2, 8))
        print(v, mo.group(1), '->', 'R-sat' if S.hipotesis(*v) else 'sin R-sat', flush=True)
