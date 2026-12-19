# Control del Lema EC escrito por la sesión coordinadora.
# No leí arbol_ec.cpp, verificar_ec.py ni verificar_ec_b.py. Uso solo el formato de RESULTADO.md §3.
# No importa ningún programa de esta carpeta. Usa enteros exactos.
#
# Controles por árbol:
#  1. El orden es una permutación de los N puntos. Cada forma h tiene N enteros.
#  2. Cada hoja es una pila: centro en Q, Q de rango 3, clases = rectas del centro en Q.
#     El resto final es colineal.
#  3. Cada corte nuevo tiene un certificado válido en la celda de la hoja.
#     Testigo fijo w: f_w - Σμh >= 0 y g_w - Σμh >= 0 por coeficiente, con μ >= 0.
#     Testigo -1: cada selección tiene λ >= 0 no nulo y μ >= 0 con Σλφ - Σμh >= 0 por coeficiente.
#  Las formas h del camino llevan signo: + en la rama "mayor", - en la rama "menor".
#  Un nodo interno parte su celda en h >= 0 y h <= 0. Entonces las hojas cubren el cono d >= 0.
#
# Control de lista: los órdenes de los árboles son los órdenes SIN de la fase 2a, sin repetir.
#
# Uso: python3 control_coordinador_ec.py N archivo.jsonl [máximo de árboles] [saltear]
#      python3 control_coordinador_ec.py N --lista directorio_fN archivo.jsonl ...
import glob
import json
import os
import re
import sys
from fractions import Fraction
from itertools import combinations, product
from math import lcm


class Falla(Exception):
    pass


def geometria(N):
    pts = [v for v in product(range(3), repeat=3) if any(v) and [x for x in v if x][0] == 1]
    rectas = set()
    for u in pts:
        R = frozenset(i for i in range(N) if sum(x * y for x, y in zip(u, pts[i])) % 3 == 0)
        if len(R) >= 2:
            rectas.add(R)
    rectas = list(rectas)
    for x, y in combinations(range(N), 2):
        assert sum(1 for R in rectas if x in R and y in R) == 1
    return rectas


def colineal(Q, rectas):
    return len(Q) <= 2 or any(Q <= R for R in rectas)


def clases_en(j, Q, rectas):
    return {frozenset((R & Q) - {j}) for R in rectas if j in R and (R & Q) - {j}}


def es_entero(x):
    return isinstance(x, int) and not isinstance(x, bool)


def fraccion(x):
    # Acepta enteros y textos como "3/2". Rechaza flotantes y booleanos.
    if es_entero(x) or isinstance(x, str):
        return Fraction(x)
    raise Falla('coeficiente no exacto')


def cortes(clases):
    total = frozenset().union(*clases)
    out, L = [], frozenset()
    for C in clases[:-1]:
        L = L | C
        out.append((L, total - L))
    return out


def estructura(tipo, N, rectas, cache):
    # Devuelve los cortes de cada etapa. Falla si el tipo no es una pila.
    clave = json.dumps(tipo)
    if clave in cache:
        return cache[clave]
    Q = frozenset(range(N))
    etapas = []
    for etapa in tipo:
        centro, ms = etapa
        if not es_entero(centro) or centro not in Q or colineal(Q, rectas):
            raise Falla('centro fuera de Q o Q sin rango 3')
        cl = []
        for m in ms:
            if not es_entero(m) or m <= 0 or m >> N:
                raise Falla('máscara inválida')
            cl.append(frozenset(p for p in range(N) if m >> p & 1))
        if len(cl) < 2 or len(set(cl)) != len(cl) or set(cl) != clases_en(centro, Q, rectas):
            raise Falla('clases distintas de las rectas del centro')
        etapas.append(cl)
        Q = Q - {centro}
    if not colineal(Q, rectas):
        raise Falla('resto final no colineal')
    cache[clave] = [cortes(cl) for cl in etapas]
    return cache[clave]


def revisar(formas, mu, camino, N):
    # formas: pares (λ_w, φ_w). Exige Σλφ - Σμh >= 0 en cada coeficiente.
    if not isinstance(mu, list):
        raise Falla('μ inválido')
    terminos = []
    for e in mu:
        if not isinstance(e, list) or len(e) != 2:
            raise Falla('μ inválido')
        j, x = e
        if not es_entero(j) or not 0 <= j < len(camino):
            raise Falla('índice de camino inválido')
        x = fraccion(x)
        if x < 0:
            raise Falla('μ negativo')
        terminos.append((-x, camino[j]))
    den = lcm(*(x.denominator for x, _ in formas + terminos))
    acc = [0] * N
    for x, v in formas + terminos:
        k = x.numerator * (den // x.denominator)
        if k:
            for i in range(N):
                acc[i] += k * v[i]
    if min(acc) < 0:
        raise Falla('certificado con un coeficiente negativo')


def controlar_hoja(hoja, camino, pos, N, rectas, cache_tipos, cache_c, cuenta):
    cps = estructura(hoja['tipo'], N, rectas, cache_tipos)
    testigos, mult = hoja['testigos'], hoja['mult']
    if len(testigos) != len(cps) - 1 or len(mult) != len(cps) - 1:
        raise Falla('cantidad de transiciones')

    def c(X):
        if X not in cache_c:
            v = [0] * N
            for x in X:
                for k in range(pos[x], N):
                    v[k] += 1
            cache_c[X] = v
        return cache_c[X]

    for t in range(len(cps) - 1):
        previos, nuevos = cps[t], cps[t + 1]
        r = len(previos)
        if len(testigos[t]) != len(nuevos) or len(mult[t]) != len(nuevos):
            raise Falla('cantidad de cortes')
        for i, (L2, U2) in enumerate(nuevos):
            f = [[a - b for a, b in zip(c(L1), c(L2))] for L1, _ in previos]
            g = [[a - b for a, b in zip(c(U1), c(U2))] for _, U1 in previos]
            w, m = testigos[t][i], mult[t][i]
            if not es_entero(w):
                raise Falla('testigo inválido')
            if 0 <= w < r:
                if not isinstance(m, list) or len(m) != 2:
                    raise Falla('multiplicadores del testigo fijo')
                revisar([(Fraction(1), f[w])], m[0], camino, N)
                revisar([(Fraction(1), g[w])], m[1], camino, N)
                cuenta['cortes_fijos'] += 1
            elif w == -1:
                if not isinstance(m, dict) or set(m) != {'ec'} or len(m['ec']) != 2 ** r:
                    raise Falla('certificado EC inválido')
                for s, par in enumerate(m['ec']):
                    if not isinstance(par, list) or len(par) != 2 or len(par[0]) != r:
                        raise Falla('selección inválida')
                    lam = [fraccion(x) for x in par[0]]
                    if min(lam) < 0 or max(lam) == 0:
                        raise Falla('λ negativo o nulo')
                    formas = [(lam[v], g[v] if s >> v & 1 else f[v]) for v in range(r) if lam[v]]
                    revisar(formas, par[1], camino, N)
                    cuenta['selecciones_ec'] += 1
                cuenta['cortes_ec'] += 1
            else:
                raise Falla('testigo inválido')


def recorrer(nodo, camino, pos, N, rectas, cache_tipos, cache_c, cuenta):
    if 'h' in nodo:
        if set(nodo) != {'h', 'mayor', 'menor'}:
            raise Falla('nodo interno inválido')
        h = nodo['h']
        if not isinstance(h, list) or len(h) != N or not all(es_entero(x) for x in h):
            raise Falla('forma h inválida')
        recorrer(nodo['mayor'], camino + [h], pos, N, rectas, cache_tipos, cache_c, cuenta)
        recorrer(nodo['menor'], camino + [[-x for x in h]], pos, N, rectas, cache_tipos, cache_c, cuenta)
    else:
        if set(nodo) != {'tipo', 'testigos', 'mult'}:
            raise Falla('hoja inválida')
        cuenta['hojas'] += 1
        cuenta['profundidad'] = max(cuenta['profundidad'], len(camino))
        controlar_hoja(nodo, camino, pos, N, rectas, cache_tipos, cache_c, cuenta)


def controlar_arbol(obj, N, rectas, cache_tipos, cuenta):
    if not {'N', 'orden', 'arbol'} <= set(obj) or obj['N'] != N:
        raise Falla('cabecera')
    orden = obj['orden']
    if not all(es_entero(x) for x in orden) or sorted(orden) != list(range(N)):
        raise Falla('orden inválido')
    pos = {x: k for k, x in enumerate(orden)}
    recorrer(obj['arbol'], [], pos, N, rectas, cache_tipos, {}, cuenta)


def arboles(N, ruta, tope, saltear):
    rectas = geometria(N)
    cuenta = dict(arboles=0, hojas=0, cortes_fijos=0, cortes_ec=0, selecciones_ec=0, profundidad=0, errores=0)
    cache_tipos = {}
    with open(ruta) as fh:
        for n, linea in enumerate(fh):
            if n < saltear:
                continue
            if tope is not None and cuenta['arboles'] >= tope:
                break
            if not linea.endswith('\n'):
                break  # línea incompleta de una corrida en marcha
            try:
                controlar_arbol(json.loads(linea), N, rectas, cache_tipos, cuenta)
            except (Falla, ValueError, TypeError, KeyError, IndexError, ZeroDivisionError) as e:
                cuenta['errores'] += 1
                print('FALLA línea', n + 1, type(e).__name__, e)
            cuenta['arboles'] += 1
            if len(cache_tipos) > 100000:
                cache_tipos.clear()  # acota la memoria; la estructura no depende del orden
    print('N', N, 'archivo', os.path.basename(ruta), ' '.join(f'{k} {v}' for k, v in cuenta.items()))


def lista(N, dir_f, rutas):
    sin = []
    for ruta in sorted(glob.glob(os.path.join(dir_f, 'c*.txt'))):
        for linea in open(ruta):
            if linea.startswith('SIN'):
                v = linea.split()
                i = v.index('orden')
                sin.append(tuple(int(x) for x in v[i + 1:i + 1 + N]))
    patron = re.compile(r'"orden":\s*\[([0-9,\s]*)\]')
    vistos, repetidos = set(), 0
    for ruta in rutas:
        with open(ruta) as fh:
            for linea in fh:
                o = tuple(int(x) for x in patron.search(linea, 0, 300).group(1).split(','))
                repetidos += o in vistos
                vistos.add(o)
    print('N', N, 'órdenes SIN de la fase 2a', len(sin), 'distintos', len(set(sin)),
          '| árboles', len(vistos) + repetidos, 'repetidos', repetidos)
    print('lista de árboles igual a los SIN de la fase 2a:', repetidos == 0 and vistos == set(sin) and len(sin) == len(set(sin)))


def main():
    N = int(sys.argv[1])
    if sys.argv[2] == '--lista':
        lista(N, sys.argv[3], sys.argv[4:])
        return
    tope = int(sys.argv[3]) if len(sys.argv) > 3 else None
    saltear = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    arboles(N, sys.argv[2], tope, saltear)


if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    main()
