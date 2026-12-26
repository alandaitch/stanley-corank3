"""¿Cuántos vectores necesitan el Lema de orden?

Un vector lo necesita si cumple R-es solo con h* >= 2 y no cumple R-ew.
Con h* <= 1 la cuadrícula de R-es es una solución de DS′ (cruce_construir2.py).
Uso: python3 orden_necesario.py
Recorre los rangos de la tarea 2 (V3 >= 1) y los vectores cubiertos del residuo (registros de residuo.py).
En la tarea 2 mira además si los vectores que lo necesitan están en el modelo por punto (barrido.factible).
"""
import ast
import re
from collections import Counter
import lib_es as L
from barrido import factible


def clasificar(n, m, H, C, V, V3):
    ces = L.candidatos(n, m, H, C, V, V3, 'es')
    cew = L.candidatos(n, m, H, C, V, V3, 'ew')
    if cew:
        return 'R-ew'
    if any(Z[1] <= 1 for F, Z in ces):
        return 'R-es con h* <= 1'
    if ces:
        return 'solo R-es con h* >= 2'
    return 'ninguna'


def main():
    for n, m1 in ((5, 11), (7, 9), (9, 7)):
        est = Counter()
        for m in range(2, m1 + 1):
            for (H, C, V, V3) in L.vectores(n, m, Vmin3=1):
                c = clasificar(n, m, H, C, V, V3)
                est[c] += 1
                if c == 'solo R-es con h* >= 2' and factible(n, m, H, C, V, V3):
                    est[c + ', en el modelo por punto'] += 1
        print('tarea 2, n', n, 'm <=', m1, dict(sorted(est.items())), flush=True)
    est = Counter()
    ejemplos = []
    for n in (5, 7, 9, 11):
        for li in open(f'residuo_n{n}.log', encoding='utf-8'):
            mo = re.match(r'\s+cubierto (\S+) (\(.*?\))', li)
            if not mo:
                continue
            vec = ast.literal_eval(mo.group(2))
            c = clasificar(*vec)
            est[c] += 1
            if c == 'solo R-es con h* >= 2' and len(ejemplos) < 8:
                ejemplos.append(vec)
    print('residuo cubierto', dict(sorted(est.items())), flush=True)
    print('ejemplos que necesitan el Lema de orden:', ejemplos, flush=True)


if __name__ == '__main__':
    main()
