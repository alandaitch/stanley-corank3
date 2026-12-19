"""Controla sin z3 las cuadrículas que halló z3 en las bases (INDUCCION.md, §4).

Lee cuadriculas_z3.txt. Cada línea trae un vector y su testigo, como en los testigos de bloques.py:
  n,m,H3,C,H,V;fila;fila;...                      cuadrícula relajada única
  n,m,H3,C,H,V;eje:m1,q1,q2;fila;fila;...         eje partido Γ(m1, m2) con σ = 0
Cada fila es una cadena de dígitos: 0 = 0, 1 = a, 2 = w, 3 = w + a, 4 = 2w. La fila 0 va arriba.
La cuadrícula relajada se controla con induccion.controla.
El eje partido se controla como en cuadricula_pb.controla_partido.
Ningún control llama a z3. mezcla.py importa z3, pero verifica_grilla no lo usa.

Uso: python3 controla_z3.py [cuadriculas_z3.txt]
"""
import os
import sys
from collections import Counter

import induccion as ind
import mezcla as mz


def controla_partido(v, dat):
    """Datos del Lema de Dos Caras, reglas estándar y conteo (igual que cuadricula_pb.py)."""
    n, m, H3, C, H, V = v
    m1, q1, q2, f1, f2 = dat
    assert 1 <= m1 <= m - 1 and len(f1) == m1 and len(f2) == m - m1
    assert q1 <= n // 3 and (q2 == 0 or q2 <= n // 3 - 1) and q1 + q2 <= H3
    k1 = mz.verifica_grilla(n, m1, f1, {3 * t for t in range(q1)})
    k2 = mz.verifica_grilla(n, m - m1, f2, {3 * u for u in range(q2)})
    mz.verifica_conteo(k1 + k2, v)


def main(ruta):
    por_m = Counter()
    ejes = Counter()
    for lin in open(ruta, encoding='utf-8'):
        lin = lin.strip()
        if not lin or lin.startswith('#'):
            continue
        partes = lin.split(';')
        v = tuple(int(x) for x in partes[0].split(','))
        n, m = v[0], v[1]
        if partes[1].startswith('eje:'):
            m1, q1, q2 = (int(x) for x in partes[1][4:].split(','))
            filas = [[int(c) for c in r] for r in partes[2:]]
            assert len(filas) == m and all(len(r) == n for r in filas), v
            controla_partido(v, (m1, q1, q2, filas[:m1], filas[m1:]))
            ejes[m] += 1
        else:
            filas = [[int(c) for c in r] for r in partes[1:]]
            assert len(filas) == m and all(len(r) == n for r in filas), v
            ind.controla(v, filas)
            por_m[m] += 1
    for m in sorted(set(por_m) | set(ejes)):
        print(f'm={m}: {por_m[m]} cuadrículas relajadas y {ejes[m]} ejes partidos, controlados sin z3')
    print(f'total: {sum(por_m.values())} cuadrículas relajadas y {sum(ejes.values())} ejes partidos')


if __name__ == '__main__':
    aqui = os.path.dirname(os.path.abspath(__file__))
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, 'cuadriculas_z3.txt'))
