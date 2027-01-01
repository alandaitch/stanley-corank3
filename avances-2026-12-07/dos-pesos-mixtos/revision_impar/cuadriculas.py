"""Cuadrículas con la construcción del autor, controladas con el verificador propio.

La construcción es la de reduccion_r.construir (R), r_prima.construir_S (R′) y
reduccion_es.construir (R-es y R-ew). Cada una llama a ds_alineada.verificar con
la cuadrícula. Aquí se reemplaza ese nombre en los tres módulos para guardar la
cuadrícula y pasarla también por verificador_propio.

Modos:
  primero NMIN NMAX MMAX     el primer candidato que sirve (lib_impar), por vector
  todos NMIN NMAX MMAX       todo candidato que sirve, por vector
  mutar NMIN NMAX MMAX K     K cuadrículas: cambia una celda o permuta dos, y compara
                             el veredicto propio con el de ds_alineada.verificar
"""
import sys
import os
import random
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'segmentos'))
import reduccion_r as R      # noqa: E402  (fija las rutas)
import r_prima as RP         # noqa: E402
import reduccion_es as E     # noqa: E402
import ds_alineada           # noqa: E402
from lib_impar import relajados, candidatos, HIP   # noqa: E402
import verificador_propio as VP                     # noqa: E402

CAPTURA = []
_orig = ds_alineada.verificar


def _captura(P, n, m, H, C, V, V3, sol):
    CAPTURA.append(([list(col) for col in P], (n, m, H, C, V, V3), dict(sol)))
    return _orig(P, n, m, H, C, V, V3, sol)


for mod in (R, RP, E):
    mod.verificar = _captura


def construir(vec, tipo, F, Z):
    CAPTURA.clear()
    if tipo == 'R':
        R.construir(*vec, F)
    elif tipo == "R'":
        RP.construir_S(*vec, F)
    else:
        E.construir(*vec, 'es' if tipo == 'R-es' else 'ew', F, Z)
    assert len(CAPTURA) == 1
    return CAPTURA[0]


def veredicto_propio(P, vec, sol):
    ok, motivo, unidad = VP.verificar(P, *vec)
    if ok and unidad and not (sol.get('es') or sol.get('ew')):
        return False, 'unidad en modo plano'
    return ok, motivo


def veredicto_autor(P, vec, sol):
    try:
        _orig(P, *vec, sol)
        return True
    except Exception:
        return False


def modo_construir(nmin, nmax, mmax, todos):
    cnt, fallas, h2 = Counter(), Counter(), 0
    for n in range(nmin, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            for vec in relajados(n, m):
                for fila, tipo, F, Z in candidatos(vec):
                    if not HIP[tipo](vec, F, Z):
                        continue
                    try:
                        P, v2, sol = construir(vec, tipo, F, Z)
                    except Exception as e:
                        fallas['construcción ' + tipo] += 1
                        print('FALLA CONSTRUCCION', vec, fila, tipo, F, Z, repr(e), flush=True)
                        if not todos:
                            break
                        continue
                    ok, motivo = veredicto_propio(P, vec, sol)
                    cnt[tipo] += 1
                    if tipo == 'R-es' and Z[1] >= 2:
                        h2 += 1
                    if not ok:
                        fallas['verificador ' + tipo] += 1
                        print('FALLA VERIFICADOR', vec, fila, tipo, F, Z, motivo, flush=True)
                    if not todos:
                        break
            print('n=%d hasta m=%d: %s' % (n, mmax, dict(cnt)), flush=True)
    print('cuadrículas verificadas por tipo', dict(cnt), 'total', sum(cnt.values()))
    print('de R-es con h* >= 2 (Lema de orden):', h2)
    print('fallas', dict(fallas))


def mutaciones(P, rng):
    n, m = len(P), len(P[0])
    out = []
    for _ in range(3):
        Q = [list(c) for c in P]
        j, i = rng.randrange(n), rng.randrange(m)
        Q[j][i] = rng.choice([x for x in range(5) if x != Q[j][i]])
        out.append(Q)
    for _ in range(3):
        Q = [list(c) for c in P]
        j1, i1, j2, i2 = rng.randrange(n), rng.randrange(m), rng.randrange(n), rng.randrange(m)
        Q[j1][i1], Q[j2][i2] = Q[j2][i2], Q[j1][i1]
        out.append(Q)
    return out


def modo_mutar(nmin, nmax, mmax, K):
    rng = random.Random(20261209)
    vistos = 0
    total = Counter()
    difs = []
    for n in range(nmin, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            for vec in relajados(n, m):
                if vistos >= K:
                    break
                for fila, tipo, F, Z in candidatos(vec):
                    if not HIP[tipo](vec, F, Z):
                        continue
                    if rng.random() > 0.05 and tipo == 'R':
                        break
                    P, v2, sol = construir(vec, tipo, F, Z)
                    vistos += 1
                    total['originales'] += 1
                    for Q in mutaciones(P, rng):
                        a = veredicto_autor(Q, vec, sol)
                        b, motivo = veredicto_propio(Q, vec, sol)
                        total['mutadas'] += 1
                        total['aceptadas por los dos' if a and b else
                              ('rechazadas por los dos' if not a and not b else 'distintas')] += 1
                        if a != b:
                            difs.append((vec, tipo, a, b, motivo))
                    break
    print('mutación:', dict(total))
    for d in difs[:20]:
        print('DISTINTAS', d)


if __name__ == '__main__':
    modo = sys.argv[1]
    args = list(map(int, sys.argv[2:]))
    if modo in ('primero', 'todos'):
        modo_construir(*args[:3], todos=(modo == 'todos'))
    elif modo == 'mutar':
        modo_mutar(*args)
