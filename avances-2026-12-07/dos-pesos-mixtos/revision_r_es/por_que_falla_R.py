"""¿Por qué falla la hipótesis R en el residuo de R y R′?

TEOREMA_R_ES.md, Resultados, dice: "Fallan cuando la columna libre no se llena con a lo sumo Δ ceros".
Este programa toma los 599 vectores del residuo (registros residuo_n*.log) y separa tres causas:
  1. ninguna F = (c, v, z) con 3c + 2v + z = m, c <= V3, v <= V y z <= Δ;
  2. hay F con z <= Δ, pero todas fallan el acceso de R;
  3. hay F con z <= Δ y acceso, pero todas fallan (E).
Uso: python3 por_que_falla_R.py
"""
import ast
import re
from collections import Counter
import lib_es as L


def vectores_residuo():
    for n in (5, 7, 9, 11):
        for li in open('residuo_n%d.log' % n):
            mo = re.match(r'\s+(cubierto|queda) (\S+) (\(.*?\)) D', li)
            if mo:
                yield mo.group(1), mo.group(2), ast.literal_eval(mo.group(3))


def causa(n, m, H, C, V, V3):
    N = n - 1
    D = L.holgura(n, m, H, C, V, V3)
    llenas = [(c, v, z) for (c, v, z) in L.columnas_libres(m) if c <= V3 and v <= V and z <= D]
    if not llenas:
        return '1. la columna libre no se llena con a lo sumo Δ ceros'
    con_acceso = [(c, v, z) for (c, v, z) in llenas if L.acc_plano(c, v, z) >= min(m // 3, V3 - c)]
    if not con_acceso:
        return '2. se llena, pero falla el acceso'
    for (c, v, z) in con_acceso:
        o = L.O(N, m, V3 - c)
        L.exigir(o >= L.INF or D - z < max(0, o - 2 * H), 'R vale en el residuo', (n, m, H, C, V, V3))
    return '3. se llena con acceso, pero falla (E)'


def main():
    est = Counter()
    ejemplos = {}
    for estado, clase, vec in vectores_residuo():
        L.exigir(not L.hipotesis_R(*vec), 'R vale', vec)
        k = causa(*vec)
        est[(clase, k)] += 1
        ejemplos.setdefault((clase, k), vec)
    for (clase, k), v in sorted(est.items()):
        print(clase, '|', k, '|', v, '| ejemplo', ejemplos[(clase, k)])
    print('total', sum(est.values()))


if __name__ == '__main__':
    main()
