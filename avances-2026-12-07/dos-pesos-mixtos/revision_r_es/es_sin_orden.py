"""¿Tiene DS′ una solución genuina con es cuando R-es vale solo con h* >= 2?

La viñeta de Resultados dice: "DS′ tiene solución con la cadena es". La construcción da una solución
de DS′ solo con h* <= 1. Este programa toma los vectores con R-es y sin (F, Z*) de h* <= 1.
Corre ds_prima.resolver2 (z3, caja negra) con es = 1 forzado y verifica la solución.
Si no hay solución, dice si el vector está en el modelo por punto (barrido.factible) y si cumple R-ew.
Uso: python3 es_sin_orden.py n MMIN MMAX
     python3 es_sin_orden.py ejemplo      # cuadrícula de R-es para (5, 4, 3, 2, 0, 1), fuera de DS′
"""
import sys
from collections import Counter
import z3
import lib_es as L
import ds_prima
from ds_prima import construir2
from barrido import factible


class SolverEs(z3.Solver):
    def check(self, *args):
        self.add(z3.Int('es') == 1)
        return super().check(*args)


SolverBase = z3.Solver
z3.Solver = SolverEs


def main(n, m0, m1):
    est = Counter()
    for m in range(m0, m1 + 1):
        for (H, C, V, V3) in L.vectores(n, m, Vmin3=1):
            ces = L.candidatos(n, m, H, C, V, V3, 'es')
            if not ces or any(Z[1] <= 1 for F, Z in ces):
                continue
            est['R-es solo con h* >= 2'] += 1
            sol = ds_prima.resolver2(n, m, H, C, V, V3, tope=120)
            if sol is None:
                est['sin solución de DS′ con es'] += 1
                z3.Solver = SolverBase
                modelo = factible(n, m, H, C, V, V3)
                z3.Solver = SolverEs
                rew = bool(L.candidatos(n, m, H, C, V, V3, 'ew'))
                est['sin solución de DS′ con es' + (', en el modelo' if modelo else ', fuera del modelo')] += 1
                print('SIN DS′ CON es', (n, m, H, C, V, V3), 'D', L.holgura(n, m, H, C, V, V3),
                      'modelo' if modelo else 'fuera del modelo', 'R-ew' if rew else 'sin R-ew', flush=True)
            elif sol == 'tope':
                est['tope'] += 1
                print('TOPE', (n, m, H, C, V, V3), flush=True)
            else:
                P = construir2(sol)
                L.verificar_propio(P, n, m, H, C, V, V3, unidad=True)
                est['con solución de DS′ con es, verificada'] += 1
        print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


SIMBOLO = {0: '0', 1: 'a', 2: '2a', 3: 'w', 4: 'w+a'}


def ejemplo():
    """Arma con R-es la cuadrícula de (5, 4, 3, 2, 0, 1). La verifica y la imprime por filas."""
    n, m, H, C, V, V3 = 5, 4, 3, 2, 0, 1
    z3.Solver = SolverBase
    print('vector', (n, m, H, C, V, V3), 'holgura', L.holgura(n, m, H, C, V, V3),
          'modelo por punto:', factible(n, m, H, C, V, V3))
    z3.Solver = SolverEs
    ces = L.candidatos(n, m, H, C, V, V3, 'es')
    print('(F, Z*) admitidas con es:', ces)
    print('admitidas con ew:', len(L.candidatos(n, m, H, C, V, V3, 'ew')))
    print('DS′ con es = 1 (z3):', ds_prima.resolver2(n, m, H, C, V, V3, tope=120))
    cache = L.Resto()
    for F, Zs in ces:
        Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, F, Zs, 'es')
        rama, resto = cache.obtener(n - 3, m, Hs, Cs, Vs, ts)
        P = L.armar(n, m, resto, Zs, F, 'es')
        cp = L.verificar_propio(P, n, m, H, C, V, V3, unidad=True)
        L.verificar_autor(P, n, m, H, C, V, V3, cp, 1, 0)
        print('F =', F, 'Z* =', Zs, 'resto', rama, '- verificada con los dos verificadores')
        for i in range(m):
            print('   fila', i, ' '.join('%4s' % SIMBOLO[P[j][i]] for j in range(n)))


if __name__ == '__main__':
    if sys.argv[1] == 'ejemplo':
        ejemplo()
    else:
        main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
