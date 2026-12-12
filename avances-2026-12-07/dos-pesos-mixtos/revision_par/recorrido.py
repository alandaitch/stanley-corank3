"""Puntos 3, 5 y 7: recorre el conjunto relajado de la §4 de TEOREMA_PAR.

Uso: python3 recorrido.py NMIN NMAX MMAX [MMIN]
Recorre n impar en [NMIN, NMAX] y m par en [MMIN, MMAX] (MMIN = 4 por omisión).
El conjunto relajado pide m par, C >= 1, V3 >= 1, Delta >= 0, (H1) y (H2).

Fuera de a1 y a2:
- controla la F del Lema R par (F_lema) con la hipótesis R propia;
- si falla, busca toda F (hipótesis R exhaustiva) y consulta factible.
En a1 y a2:
- controla que ninguna F cumpla R (exhaustivo);
- busca el primer candidato de la tabla de la §2 que cumple su hipótesis;
- si ninguno sirve, busca toda (F, Z*) de R-es y R-ew y consulta factible.
"""
import sys
from collections import Counter
from lib_par import (vectores_relajados, caso, F_lema, cumple_R, hipotesis_R,
                     primer_candidato, admitida_es, admitida_ew, factible)


def main():
    nmin, nmax, mmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    mmin = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    tot = Counter()
    for n in range(nmin, nmax + 1, 2):
        for m in range(mmin, mmax + 1, 2):
            c = Counter()
            for vec in vectores_relajados(n, m):
                c['vectores'] += 1
                k = caso(*vec)
                if k == '':
                    F = F_lema(*vec)
                    if F is not None and cumple_R(*vec, F):
                        c['F del lema sirve'] += 1
                        continue
                    c['F del lema no sirve'] += 1
                    G = hipotesis_R(*vec)
                    fa = factible(*vec)
                    c['fuera: R exhaustiva ' + ('vale' if G else 'no vale') + ', factible ' + str(fa)] += 1
                    if fa:
                        print('ALERTA fuera de a1/a2, en el modelo y sin la F del lema', vec, F, G, flush=True)
                    continue
                c[k] += 1
                G = hipotesis_R(*vec)
                if G is not None:
                    c[k + ': R vale (contradice el lema)'] += 1
                    print('ALERTA R vale en', k, vec, G, flush=True)
                pc = primer_candidato(*vec)
                if pc is not None:
                    c[k + ': primer candidato ' + pc[0]] += 1
                    continue
                es = admitida_es(*vec)
                ew = admitida_ew(*vec)
                fa = factible(*vec)
                clave = '%s: sin candidato; R-es %s, R-ew %s, factible %s' % (
                    k, 'si' if es else 'no', 'si' if ew else 'no', fa)
                c[clave] += 1
                if fa:
                    print('ALERTA sin candidato y en el modelo', vec, es, ew, flush=True)
            print('n', n, 'm', m, dict(sorted(c.items())), flush=True)
            tot.update(c)
    print('TOTAL', dict(sorted(tot.items())), flush=True)


if __name__ == '__main__':
    main()
