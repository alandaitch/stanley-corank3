"""Puntos 3 y 5: los vectores a1 y a2 del modelo por punto.

Uso: python3 modelo_a.py NMIN NMAX MMAX
Toma cada vector a1 o a2 del conjunto relajado y consulta barrido.factible.
En los vectores del modelo controla:
- que ninguna F cumpla la hipótesis R (exhaustivo);
- el primer candidato de la tabla de la §2 que cumple su hipótesis;
- si hay alguna (F, Z*) con R-es o con R-ew (exhaustivo, sin la tabla).
Escribe cada vector del modelo en una línea VEC para usos posteriores.
"""
import sys
from collections import Counter
from lib_par import (vectores_relajados, caso, hipotesis_R, primer_candidato,
                     admitida_es, admitida_ew, factible)


def main():
    nmin, nmax, mmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    tot = Counter()
    for n in range(nmin, nmax + 1, 2):
        for m in range(4, mmax + 1, 2):
            c = Counter()
            for vec in vectores_relajados(n, m):
                k = caso(*vec)
                if not k:
                    continue
                c[k + ' relajado'] += 1
                if not factible(*vec):
                    continue
                c[k + ' modelo'] += 1
                if hipotesis_R(*vec) is not None:
                    c[k + ' modelo con R (contradice el lema)'] += 1
                pc = primer_candidato(*vec)
                es = admitida_es(*vec) is not None
                ew = admitida_ew(*vec) is not None
                c['%s modelo: primer candidato %s' % (k, pc[0] if pc else 'ninguno')] += 1
                c['%s modelo: R-es exhaustiva %s, R-ew exhaustiva %s' % (k, es, ew)] += 1
                print('VEC', k, vec, pc[0] if pc else 'ninguno', es, ew, flush=True)
            print('n', n, 'm', m, dict(sorted(c.items())), flush=True)
            tot.update(c)
    print('TOTAL', dict(sorted(tot.items())), flush=True)


if __name__ == '__main__':
    main()
