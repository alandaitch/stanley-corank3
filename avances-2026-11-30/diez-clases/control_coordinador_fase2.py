# Control de la fase 2 escrito por la sesión coordinadora.
# No importa ningún programa de esta carpeta. No leí la lógica de verificar_conos.py.
# Usa enteros y fracciones. Toma las definiciones de RESULTADO.md de la raíz (§2, §4, §5).
#
# Controles por certificado:
#  1. El espacio sale de catalogo_10.txt. Cada par de puntos está en una sola recta.
#  2. El orden es una permutación de los 10 puntos.
#  3. Cada nodo interno tiene forma h y dos ramas. Las hojas cubren el cono d >= 0.
#  4. Cada hoja es una pila: centro en Q, Q de rango 3, clases = rectas del centro en Q.
#     El resto final es colineal.
#  5. Cada corte nuevo tiene testigo en la etapa anterior.
#     f = c(L) - c(L') y g = c(U) - c(U') cumplen f - sum mu_j h_j >= 0 por coeficiente.
#  6. La lista de certificados coincide con las órbitas aplazadas de la fase 1.
#  7. Las órbitas de los representantes son disjuntas. Se suman los órdenes cubiertos.
#
# Uso: python3 control_coordinador_fase2.py catalogo_10.txt fase2_certificados.jsonl.gz fase1_aplazados.txt fallas_b.log
import gzip
import json
import sys
from fractions import Fraction
from itertools import combinations, permutations

N = 10


def leer_catalogo(ruta):
    espacios = []
    for linea in open(ruta):
        v = [int(x) for x in linea.split()]
        aut, k, masks = v[0], v[1], v[2:]
        assert len(masks) == k, 'línea mal formada'
        largas = [frozenset(i for i in range(N) if m >> i & 1) for m in masks]
        espacios.append((aut, largas))
    return espacios


def todas_las_rectas(largas):
    rectas = list(largas)
    for x, y in combinations(range(N), 2):
        if not any(x in R and y in R for R in largas):
            rectas.append(frozenset((x, y)))
    for x, y in combinations(range(N), 2):
        assert sum(1 for R in rectas if x in R and y in R) == 1, 'no es espacio lineal'
    return rectas


def colineal(Q, rectas):
    return any(Q <= R for R in rectas)


def clases_en(j, Q, rectas):
    out = set()
    for R in rectas:
        if j in R:
            C = (R & Q) - {j}
            if C:
                out.add(frozenset(C))
    return out


def vector_c(X, pos):
    # c(X)[k] = |X ∩ {s_0, ..., s_k}|
    v = [0] * N
    for x in X:
        for k in range(pos[x], N):
            v[k] += 1
    return v


def mascara(m):
    return frozenset(i for i in range(N) if m >> i & 1)


class Falla(Exception):
    pass


def cortes(clases):
    # Devuelve la lista de (L, U) para los cortes 1..d-1.
    total = frozenset().union(*clases)
    out = []
    L = frozenset()
    for C in clases[:-1]:
        L = L | C
        out.append((L, total - L))
    return out


def controlar_hoja(hoja, rectas, pos, camino):
    tipo = hoja['tipo']
    Q = frozenset(range(N))
    etapas = []
    for centro, ms in tipo:
        if centro not in Q:
            raise Falla('centro fuera de Q')
        if len(Q) < 3 or colineal(Q, rectas):
            raise Falla('Q sin rango 3')
        cl = [mascara(m) for m in ms]
        if len(cl) < 2:
            raise Falla('menos de dos clases')
        if len(set(cl)) != len(cl) or set(cl) != clases_en(centro, Q, rectas):
            raise Falla('clases distintas de las rectas del centro')
        etapas.append((centro, cl))
        Q = Q - {centro}
    if len(Q) < 2 or not colineal(Q, rectas):
        raise Falla('resto final no colineal')
    testigos, mult = hoja['testigos'], hoja['mult']
    if len(testigos) != len(etapas) - 1 or len(mult) != len(etapas) - 1:
        raise Falla('cantidad de transiciones')
    n_formas = 0
    for t in range(1, len(etapas)):
        previos = cortes(etapas[t - 1][1])
        nuevos = cortes(etapas[t][1])
        if len(testigos[t - 1]) != len(nuevos) or len(mult[t - 1]) != len(nuevos):
            raise Falla('cantidad de cortes')
        for i, (L2, U2) in enumerate(nuevos):
            w = testigos[t - 1][i]
            if not (0 <= w < len(previos)):
                raise Falla('testigo fuera de rango')
            L1, U1 = previos[w]
            if (L1 | U1) != (L2 | U2 | {etapas[t][0]}):
                raise Falla('identidad de conjuntos')
            cL1, cU1, cL2, cU2 = (vector_c(X, pos) for X in (L1, U1, L2, U2))
            f = [cL1[k] - cL2[k] for k in range(N)]
            g = [cU1[k] - cU2[k] for k in range(N)]
            for forma, mus in zip((f, g), mult[t - 1][i]):
                resto = [Fraction(x) for x in forma]
                for idx, val in mus:
                    mu = Fraction(val)
                    if mu < 0 or not (0 <= idx < len(camino)):
                        raise Falla('multiplicador inválido')
                    for k in range(N):
                        resto[k] -= mu * camino[idx][k]
                if min(resto) < 0:
                    raise Falla('desigualdad sin certificado')
                n_formas += 1
    return n_formas


def recorrer(nodo, rectas, pos, camino, cuenta):
    if 'tipo' in nodo:
        cuenta['hojas'] += 1
        cuenta['formas'] += controlar_hoja(nodo, rectas, pos, camino)
        return
    h = nodo['h']
    if len(h) != N or 'mayor' not in nodo or 'menor' not in nodo:
        raise Falla('nodo interno incompleto')
    recorrer(nodo['mayor'], rectas, pos, camino + [list(h)], cuenta)
    recorrer(nodo['menor'], rectas, pos, camino + [[-x for x in h]], cuenta)


def automorfismos(rectas):
    # Vuelta atrás: una biyección que conserva las ternas colineales conserva las rectas.
    col = set()
    for R in rectas:
        for t in combinations(sorted(R), 3):
            col.add(frozenset(t))
    out = []

    def extender(img):
        k = len(img)
        if k == N:
            out.append(tuple(img))
            return
        for y in range(N):
            if y in img:
                continue
            ok = True
            for a, b in combinations(range(k), 2):
                if (frozenset((a, b, k)) in col) != (frozenset((img[a], img[b], y)) in col):
                    ok = False
                    break
            if ok:
                extender(img + [y])

    extender([])
    return out


def main():
    cat, certs, apl, fallas = sys.argv[1:5]
    espacios = leer_catalogo(cat)
    # El índice "espacio" debe dar las rectas de fallas_b.log.
    esperadas = {}
    for linea in open(fallas):
        if linea.startswith('espacio ') and 'rectas:' in linea:
            e = int(linea.split()[1])
            esperadas[e] = sorted(''.join(map(str, sorted(map(int, r)))) for r in linea.split('rectas:')[1].split())
    for e, rs in esperadas.items():
        propias = sorted(''.join(map(str, sorted(R))) for R in espacios[e][1])
        assert propias == rs, f'espacio {e}: rectas distintas de fallas_b.log'
    aplazados = set()
    for linea in open(apl):
        v = linea.split()
        aplazados.add((int(v[2]), tuple(int(x) for x in v[4:])))
    vistos = set()
    cuenta = {'hojas': 0, 'formas': 0}
    errores = 0
    por_espacio = {}
    for linea in gzip.open(certs, 'rt'):
        c = json.loads(linea)
        e, orden = c['espacio'], tuple(c['orden'])
        clave = (e, orden)
        if clave in vistos:
            raise Falla('certificado repetido')
        vistos.add(clave)
        if sorted(orden) != list(range(N)):
            raise Falla('orden inválido')
        rectas = todas_las_rectas(espacios[e][1])
        pos = {x: k for k, x in enumerate(orden)}
        try:
            recorrer(c['arbol'], rectas, pos, [], cuenta)
        except Falla as ex:
            errores += 1
            print('FALLA', e, orden, ex)
        por_espacio.setdefault(e, []).append(orden)
    print('certificados', len(vistos), 'hojas', cuenta['hojas'], 'desigualdades', cuenta['formas'], 'errores', errores)
    print('coincide con la lista de aplazados:', vistos == aplazados, len(aplazados))
    total = 0
    for e in sorted(por_espacio):
        rectas = todas_las_rectas(espacios[e][1])
        auts = automorfismos(rectas)
        if len(auts) != espacios[e][0]:
            raise Falla(f'espacio {e}: |Aut| distinto del catálogo')
        cubiertos = set()
        for orden in por_espacio[e]:
            orbita = {tuple(g[x] for x in orden) for g in auts}
            if cubiertos & orbita:
                raise Falla(f'espacio {e}: órbitas que se cortan')
            cubiertos |= orbita
        total += len(cubiertos)
        print('espacio', e, 'aut', len(auts), 'representantes', len(por_espacio[e]), 'ordenes cubiertos', len(cubiertos))
    print('ordenes cubiertos en total', total)


if __name__ == '__main__':
    main()
