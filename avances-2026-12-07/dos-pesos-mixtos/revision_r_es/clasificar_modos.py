"""¿Por qué el último par designado no alcanza a los saturados que quedan?

Lee modos_quedan.log: el último par y la columna libre de la solución de DS′ con es que dio z3.
Separa tres formas del último par:
  - colgante: g = 1;
  - ceros en su zona: z_L >= 1 o z_R > t (con t = 1, un cero de R es el de la H superior);
  - tipo Z: sin colgante ni ceros propios. Entonces calcula V* = V + 1 - v - nu*. Si V* < 0, el conteo
    de DS′ da sum_k g_k >= -V* en el resto: la columna libre lleva las verticales de colgantes del resto.
Uso: python3 clasificar_modos.py
"""
import ast
import re
from collections import Counter


def main():
    est = Counter()
    vec = None
    for li in open('modos_quedan.log', encoding='utf-8'):
        mo = re.match(r'saturado (\(.*?\)) D (\d+) (.*)', li)
        if mo:
            vec = ast.literal_eval(mo.group(1))
            continue
        mo = re.match(r'\s+es (\{.*\})', li)
        if not mo:
            continue
        d = ast.literal_eval(mo.group(1))
        n, m, H, C, V, V3 = vec
        Lz, Rz, F = d['L'], d['R'], d['F']
        assert d['gl'] == 0 and F[3] == 0
        if d['g']:
            k = 'colgante en el último par'
        elif Lz[2] or Rz[2] > d['t']:
            k = 'ceros en la zona del último par'
        else:
            nu = Lz[1] + Rz[1]
            Vs = V + 1 - F[1] - nu
            assert Vs < 0, vec
            k = 'último par de tipo Z, V* < 0'
            print('   tipo Z', vec, 'Z* =', (d['s'], d['h'], nu), 't =', d['t'], 'F =', F[:3], 'V* =', Vs)
        est[k] += 1
    print('TOTAL', dict(sorted(est.items())), 'suma', sum(est.values()))


if __name__ == '__main__':
    main()
