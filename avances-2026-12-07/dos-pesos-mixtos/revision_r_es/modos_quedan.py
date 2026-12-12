"""Los vectores del residuo que R-es y R-ew no cubren: ¿qué modo de DS′ los resuelve?

Uso: python3 modos_quedan.py residuo_n5.log residuo_n7.log ...
Lee las líneas "queda" de los registros de residuo.py. Corre ds_prima.resolver2 (z3, caja negra)
tres veces por vector: modo plano, es = 1 y ew = 1. Fuerza el modo con una restricción extra.
Verifica cada solución con el verificador propio. Describe el último par de las soluciones con es o ew.
"""
import ast
import re
import sys
from collections import Counter
import z3
import lib_es as L
import ds_prima
from ds_prima import construir2


class SolverModo(z3.Solver):
    modo = None

    def check(self, *args):
        if SolverModo.modo == 'es':
            self.add(z3.Int('es') == 1)
        elif SolverModo.modo == 'ew':
            self.add(z3.Int('ew') == 1)
        elif SolverModo.modo == 'plano':
            self.add(z3.Int('es') == 0, z3.Int('ew') == 0)
        return super().check(*args)


z3.Solver = SolverModo


def quedan(rutas):
    for ruta in rutas:
        for li in open(ruta):
            mo = re.match(r'\s+queda (\S+) (\(.*?\)) D (\d+)', li)
            if mo:
                yield mo.group(1), ast.literal_eval(mo.group(2)), int(mo.group(3))


def describir(sol, n, m):
    """Último par y columna libre de una solución de DS′."""
    k = len(sol['s']) - 1
    Lc, Rc = n - 3, n - 2
    return dict(s=sol['s'][k], h=sol['h'][k], t=sol['t'][k], g=sol['g'][k],
                L=(sol['ct'][Lc], sol['v'][Lc], sol['z'][Lc]), R=(sol['ct'][Rc], sol['v'][Rc], sol['z'][Rc], sol['ga'][Rc]),
                F=(sol['ct'][n - 1], sol['v'][n - 1], sol['z'][n - 1], sol['ga'][n - 1]), gl=sol['gl'])


def main(rutas, tope):
    est = Counter()
    for clase, vec, D in quedan(rutas):
        n, m, H, C, V, V3 = vec
        modos = []
        notas = []
        for modo in ('plano', 'es', 'ew'):
            SolverModo.modo = modo
            sol = ds_prima.resolver2(n, m, H, C, V, V3, tope=tope)
            if sol == 'tope':
                modos.append(modo + '?')
                continue
            if sol is None:
                continue
            P = construir2(sol)
            cp = L.verificar_propio(P, n, m, H, C, V, V3, unidad=(modo != 'plano'))
            modos.append(modo)
            if modo != 'plano':
                notas.append((modo, describir(sol, n, m)))
        est[clase + ' ' + (','.join(modos) if modos else 'sin DS′')] += 1
        print(clase, vec, 'D', D, modos if modos else 'sin solución de DS′', flush=True)
        for no in notas:
            print('     ', *no, flush=True)
    print('TOTAL', dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:], 120)
