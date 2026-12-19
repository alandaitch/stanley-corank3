"""Tercera ronda, tareas 1 y 2: residuo total del modelo por punto, con todo C.

Uso: python3 ronda3_residuo.py N MMIN MMAX [CMIN]
Recorre m entre MMIN y MMAX (pares e impares) y todo vector (n, m, H, C, V, V3) con C >= CMIN (1 por defecto),
V3 >= 1 y holgura nm - 4C - 2H - 2V - 3V3 >= 0.
Aplica en orden, y cuenta en qué paso cae cada vector:
  1. R: reduccion_r.hipotesis con alguna F de reduccion_r.admitidas;
  2. modelo por punto: reduccion_r.factible (es barrido.factible); cae si no es factible;
  3. R′: r_prima.candidatas no vacía;
  4. R-es o R-ew: reduccion_es.admitidas con 'es' o con 'ew';
  5. R-sat con delta libre (implementación propia, nucleo.tuplas_rsat con dmax = None).
Los pasos 1 a 4 son cajas negras. Lista cada vector que queda, con delta = p mu + 1 - C (mu = m // 2) y holgura.
En los vectores del paso 5 arma y verifica toda tupla de R-sat (nucleo.control_completo).
"""
import sys
import time
from collections import Counter
import nucleo as N
import reduccion_r as R
import r_prima as RP
import reduccion_es as E

PASOS = ('vectores', 'R', 'fuera del modelo', 'R′', 'R-es o R-ew', 'R-sat', 'quedan')


def vectores(n, m, cmin):
    for C in range(max(1, cmin), n * m // 4 + 1):
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3, base - 2 * H - 2 * V - 3 * V3


ERR = object()


def caja(est, nombre, f, *args):
    """Llama una caja negra. Si lanza una excepción, la anota y devuelve ERR.
    Con ERR, el paso no cubre el vector y el vector sigue al paso siguiente."""
    try:
        return f(*args)
    except Exception as e:   # noqa: BLE001
        est['ERROR ' + nombre] += 1
        print('ERROR', nombre, args, repr(e)[:120], flush=True)
        return ERR


def hip_R(n, m, H, C, V, V3):
    return any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3))


def hip_es(v):
    return bool(E.admitidas(*v, 'es')) or bool(E.admitidas(*v, 'ew'))


def main(n, m0, m1, cmin):
    t0 = time.time()
    p = n // 2
    for m in range(m0, m1 + 1):
        mu = m // 2
        est = Counter()
        for H, C, V, V3, hol in vectores(n, m, cmin):
            v = (n, m, H, C, V, V3)
            est['vectores'] += 1
            r = caja(est, 'R', hip_R, *v)
            if r is not ERR and r:
                est['R'] += 1
                continue
            r = caja(est, 'modelo', R.factible, *v)
            if r is not ERR and not r:
                est['fuera del modelo'] += 1
                continue
            r = caja(est, 'R′', RP.candidatas, *v)
            if r is not ERR and r:
                est['R′'] += 1
                continue
            r = caja(est, 'R-es', hip_es, v)
            if r is not ERR and r:
                est['R-es o R-ew'] += 1
                continue
            delta = p * mu + 1 - C
            tu = N.tuplas_rsat(*v, dmax=None)
            if tu:
                est['R-sat'] += 1
                for tupla in tu:
                    try:
                        P, sol, sec, caso = N.armar(*v, tupla)
                        err, _ = N.control_completo(P, sol, H, C, V, V3)
                    except N.Falla as e:
                        err = ['armado: %s' % e]
                    est['tuplas R-sat armadas'] += 1
                    if err:
                        est['FALLA R-sat'] += 1
                        print('FALLA R-sat', v, tupla, err[:3], flush=True)
                print('   R-sat', v, 'delta', delta, 'holgura', hol, 'tuplas', len(tu), flush=True)
                continue
            est['quedan'] += 1
            print('   queda', v, 'delta', delta, 'holgura', hol, flush=True)
        linea = ' '.join('%s=%d' % (k, est[k]) for k in PASOS)
        extra = ' '.join('%s=%d' % (k, x) for k, x in sorted(est.items()) if k not in PASOS)
        print('n', n, 'm', m, linea, extra, '(%.0f s)' % (time.time() - t0), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1)
