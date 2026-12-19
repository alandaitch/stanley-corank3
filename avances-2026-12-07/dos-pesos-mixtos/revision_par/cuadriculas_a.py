"""Control extra del Corolario m par: cuadrículas con m par fuera del rango de la §4.

Arma cada cuadrícula con la construcción del autor (reduccion_r y reduccion_es).
La verifica con verificador_propio.py y también con ds_alineada.verificar del autor.

Uso:
  python3 cuadriculas_a.py a LOG [LOG ...]   vectores a1 y a2 del modelo (líneas VEC de modelo_a.py);
                                            arma una cuadrícula por cada candidato de la tabla que sirve
  python3 cuadriculas_a.py R N M            vectores relajados fuera de a1 y a2, con la F del Lema R par
  python3 cuadriculas_a.py mutar LOG        cambia celdas de cuadrículas buenas y compara los dos verificadores
"""
import ast
import os
import random
import re
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'segmentos'))

from lib_par import (candidatos, cumple_es, cumple_ew, vectores_relajados, caso, F_lema, cumple_R)
from verificador_propio import verificar as verificar_propio
import reduccion_r as R
import reduccion_es as E
from ds_alineada import verificar as verificar_autor
from ds_prima import construir2


def grilla_es(vec, modo, F, Z):
    n, m, H, C, V, V3 = vec
    c, v, z = F
    s, h, nu = Z
    x = m - 2 * s - h - nu
    if modo == 'es':
        Cs, Hs, Vs = C - 1 - s, H - h, V + 1 - v - nu
    else:
        Cs, Hs, Vs = C - s, H - 1 - h, V - v - nu
    sol, rama = E.resto(n - 3, m, Hs, Cs, Vs, V3 - c - 2 * x // 3)
    P, cs = E.grilla(n, m, sol, Z, F, modo)
    return P, dict(c=cs, es=int(modo == 'es'), ew=int(modo == 'ew')), rama


def autor_ok(P, vec, sol):
    try:
        verificar_autor(P, *vec, sol)
        return True
    except Exception:
        return False


def leer_vec(archivos):
    for f in archivos:
        for linea in open(f, encoding='utf-8'):
            mo = re.match(r'^VEC (a[12]) (\(.*?\))', linea)
            if mo:
                yield ast.literal_eval(mo.group(2))


def modo_a(archivos):
    c = Counter()
    for vec in leer_vec(archivos):
        c['vectores'] += 1
        usados = set()
        for modo, F, Z, y in candidatos(*vec):
            if y < 0 or (modo, F, Z) in usados:
                continue
            f = cumple_es if modo == 'es' else cumple_ew
            if not f(*vec, F, Z):
                continue
            usados.add((modo, F, Z))
            try:
                P, sol, rama = grilla_es(vec, modo, F, Z)
            except Exception as e:
                c['construcción fallida ' + modo] += 1
                print('CONSTRUCCIÓN FALLIDA', vec, modo, F, Z, repr(e), flush=True)
                continue
            fp = verificar_propio(P, *vec, unidad=True)
            fa = autor_ok(P, vec, sol)
            c['cuadrículas %s (rama %s)' % (modo, rama)] += 1
            c['propio %s, autor %s' % ('pasa' if not fp else 'falla', 'pasa' if fa else 'falla')] += 1
            if fp or not fa:
                print('FALLA', vec, modo, F, Z, fp[:4], fa, flush=True)
    print(dict(sorted(c.items())), flush=True)


def modo_R(n, m):
    c = Counter()
    for vec in vectores_relajados(n, m):
        if caso(*vec):
            continue
        F = F_lema(*vec)
        if not cumple_R(*vec, F):
            continue
        s = R.construir(*vec, F)
        P = construir2(s)
        fp = verificar_propio(P, *vec, unidad=False)
        c['cuadrículas R'] += 1
        if fp:
            c['falla el verificador propio'] += 1
            print('FALLA', vec, F, fp[:4], flush=True)
    print('n', n, 'm', m, dict(sorted(c.items())), flush=True)


def modo_mutar(archivos):
    random.seed(1)
    c = Counter()
    for k, vec in enumerate(leer_vec(archivos)):
        if k % 5:
            continue
        for modo, F, Z, y in candidatos(*vec):
            f = cumple_es if modo == 'es' else cumple_ew
            if y >= 0 and f(*vec, F, Z):
                break
        else:
            continue
        P, sol, rama = grilla_es(vec, modo, F, Z)
        n, m = vec[0], vec[1]
        for _ in range(20):
            Q = [list(col) for col in P]
            if random.random() < 0.5:
                j, i = random.randrange(n), random.randrange(m)
                Q[j][i] = random.choice([x for x in range(5) if x != Q[j][i]])
            else:
                j1, i1, j2, i2 = random.randrange(n), random.randrange(m), random.randrange(n), random.randrange(m)
                Q[j1][i1], Q[j2][i2] = Q[j2][i2], Q[j1][i1]
            fp = not verificar_propio(Q, *vec, unidad=True)
            fa = autor_ok(Q, vec, sol)
            c['propio %s, autor %s' % ('pasa' if fp else 'falla', 'pasa' if fa else 'falla')] += 1
    print(dict(sorted(c.items())), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'a':
        modo_a(sys.argv[2:])
    elif sys.argv[1] == 'R':
        modo_R(int(sys.argv[2]), int(sys.argv[3]))
    else:
        modo_mutar(sys.argv[2:])
