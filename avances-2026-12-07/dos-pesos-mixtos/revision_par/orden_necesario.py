"""¿Cuántos vectores a1 y a2 del modelo dependen del Lema de orden (R-es con h* >= 2)?

Lee las líneas VEC de modelo_a.py. Para cada vector mira los candidatos de la tabla que sirven:
- el primero que sirve, y su h*;
- si alguno da una solución de DS′: R-ew, o R-es con h* <= 1 (TEOREMA_R_ES, §1);
- si alguna (F, Z*) de R-es con h* <= 1 o de R-ew sirve (búsqueda exhaustiva).
Uso: python3 orden_necesario.py LOG [LOG ...]
"""
import ast
import re
import sys
from collections import Counter
from lib_par import candidatos, cumple_es, cumple_ew, todas_F, todas_Z

c = Counter()
for f in sys.argv[1:]:
    for linea in open(f, encoding='utf-8'):
        mo = re.match(r'^VEC (a[12]) (\(.*?\))', linea)
        if not mo:
            continue
        k, vec = mo.group(1), ast.literal_eval(mo.group(2))
        m = vec[1]
        sirven = [(md, F, Z) for md, F, Z, y in candidatos(*vec)
                  if y >= 0 and (cumple_es if md == 'es' else cumple_ew)(*vec, F, Z)]
        md, F, Z = sirven[0]
        c[k + ': primero ' + md + (' con h* >= 2' if md == 'es' and Z[1] >= 2 else '')] += 1
        ds = any(md2 == 'ew' or Z2[1] <= 1 for md2, F2, Z2 in sirven)
        c[k + ': algún candidato da DS′: ' + str(ds)] += 1
        if not ds:
            ex = any(cumple_es(*vec, F2, Z2) for F2 in todas_F(m - 2) for Z2 in todas_Z(m, 'es') if Z2[1] <= 1) or \
                 any(cumple_ew(*vec, F2, Z2) for F2 in todas_F(m) for Z2 in todas_Z(m, 'ew'))
            c[k + ': sin candidato DS′; búsqueda exhaustiva da DS′: ' + str(ex)] += 1
            if not ex:
                print('SOLO CON EL LEMA DE ORDEN', vec, flush=True)
for key, v in sorted(c.items()):
    print(key, v)
