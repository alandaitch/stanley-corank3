"""Pocas unidades en DS″: el menor |U| y la esquina (TEOREMA_R_SAT.md, §8).

Uso:
  python3 bandas_unidades.py minimo n,m,H,C,V,V3 ...    menor |U| que halla z3
  python3 bandas_unidades.py esquina n,m,H,C,V,V3 ...   bandas solo en los pares p-2 y p-1

Exploración: no prueba un teorema. Cada cuadrícula pasa bandas.verificar3.
En la esquina, U queda dentro de {n-5, n-4, n-3}.
"""
import sys
import z3
import bandas as B

_BASE = z3.Solver
P = [0]


class Esquina(_BASE):
    """Solver que prohíbe bandas fuera de los pares p - 2 y p - 1."""

    def check(self, *a):
        for k in range(P[0] - 2):
            self.add(z3.Int('b%d' % k) == 0)
        return super().check(*a)


def informe(s):
    return ('U', s['U'], 's', s['s'], 'h', s['h'], 'g', s['g'], 'b', s['b'], 'x', s['x'],
            'cF', s['c'][-1], 'vF', s['v'][-1], 'ew', s['ew'])


def minimo(v):
    for k in range(1, v[0]):
        s = B.resolver3(*v, tope=120, max_unid=k)
        if isinstance(s, dict):
            B.verificar3(B.construir3(s), s, *v[2:])
            print(v, '|U|', len(s['U']), *informe(s), flush=True)
            return
        if s == 'tope':
            print(v, 'tope con |U| <=', k, flush=True)
    print(v, 'SIN SOLUCION', flush=True)


def esquina(v):
    n = v[0]
    P[0] = n // 2
    z3.Solver = Esquina
    try:
        s = B.resolver3(*v, tope=300)
    finally:
        z3.Solver = _BASE
    if isinstance(s, dict):
        B.verificar3(B.construir3(s), s, *v[2:])
        assert set(s['U']) <= {n - 5, n - 4, n - 3}, s['U']
        print(v, 'esquina', *informe(s), flush=True)
    else:
        print(v, 'sin DS″ en la esquina:', s, flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    for arg in sys.argv[2:]:
        vec = tuple(map(int, arg.split(',')))
        (minimo if modo == 'minimo' else esquina)(vec)
