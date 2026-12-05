# Verificador exacto de los árboles del Lema EC (arbol_ec.cpp) en PG(2,3) menos puntos.
# Copia pg23/verificar_fase2b.py. Cambia solo el control de hoja: acepta certificados EC.
# No importa ningún programa de esta carpeta. No usa z3. Usa enteros y fracciones.
#
# Controles por certificado:
#  1. La geometría sale de PG(2,3): puntos normalizados en orden lexicográfico, rectas = núcleos.
#     N = 13: plano completo. N = 12: sin el punto 12. N = 11: sin los puntos 11 y 12.
#  2. El orden es una permutación de los N puntos.
#  3. Cada nodo interno tiene forma h y dos ramas. Las hojas cubren el cono d >= 0.
#  4. Cada hoja es una pila: centro en Q, Q de rango 3, clases = rectas del centro en Q. Resto final colineal.
#  5. Cada corte nuevo tiene un certificado de alguno de estos dos tipos.
#     Testigo fijo w >= 0 (Lema C): f = c(L) - c(L') y g = c(U) - c(U') cumplen
#       f - sum mu_j h_j >= 0 y g - sum mu_j h_j >= 0 por coeficiente, con mu >= 0.
#     Testigo -1 (Lema EC): exactamente 2^r selecciones, r = cortes de la etapa anterior.
#       Selección σ: bit w en 1 elige g_w; bit w en 0 elige f_w.
#       Cada selección da lambda >= 0 no nulo y mu >= 0 con sum lambda_w phi_w - sum mu_j h_j >= 0.
# Controles globales (modo --lista):
#  6. La lista de certificados coincide con la lista de órdenes sin tipo de la fase 2a.
#  7. Las órbitas de los representantes son disjuntas bajo Aut (vuelta atrás propia).
#
# Uso: python3 verificar_ec.py N --arboles certificados.jsonl
#      python3 verificar_ec.py N --lista sin_todos.txt certificados.jsonl...
import json
import sys
from fractions import Fraction
from itertools import combinations


def geometria(N):
    pts = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                v = (a, b, c)
                nz = [x for x in v if x]
                if nz and nz[0] == 1:
                    pts.append(v)
    assert len(pts) == 13
    rectas = set()
    for u in pts:
        R = frozenset(i for i in range(N) if sum(x * y for x, y in zip(u, pts[i])) % 3 == 0)
        if len(R) >= 2:
            rectas.add(R)
    rectas = list(rectas)
    for x, y in combinations(range(N), 2):
        assert sum(1 for R in rectas if x in R and y in R) == 1, 'no es espacio lineal'
    return rectas


def colineal(Q, rectas):
    return len(Q) <= 2 or any(Q <= R for R in rectas)


def clases_en(j, Q, rectas):
    out = set()
    for R in rectas:
        if j in R:
            C = (R & Q) - {j}
            if C:
                out.add(frozenset(C))
    return out


def vector_c(X, pos, N):
    v = [0] * N
    for x in X:
        for k in range(pos[x], N):
            v[k] += 1
    return v


class Falla(Exception):
    pass


def cortes(clases):
    total = frozenset().union(*clases)
    out = []
    L = frozenset()
    for C in clases[:-1]:
        L = L | C
        out.append((L, total - L))
    return out


ESTAD = {'cortes_ec': 0, 'selecciones': 0}


def numero_exacto(x):
    # Acepta enteros y fracciones escritas como texto. Rechaza flotantes y booleanos.
    if type(x) is int:
        return Fraction(x)
    if type(x) is str:
        return Fraction(x)
    raise Falla('número mal formado')


def controlar_ec(cert, previos, L2, U2, centro, pos, camino, N):
    # Certificado del Lema EC para el corte nuevo (L2, U2).
    # cert = {"ec": lista de 2^r pares [λ, μ]}, en el orden σ = 0 .. 2^r - 1.
    # Bit w de σ en 1: φ_w = g_w = c(U_w) - c(U2). Bit w en 0: φ_w = f_w = c(L_w) - c(L2).
    # Exige λ >= 0 no nulo, μ >= 0, índices válidos y sum λ_w φ_w - sum μ_j h_j >= 0 por coeficiente.
    if type(cert) is not dict or set(cert) != {'ec'} or type(cert['ec']) is not list:
        raise Falla('certificado EC mal formado')
    r = len(previos)
    sels = cert['ec']
    if len(sels) != 2 ** r:
        raise Falla('cantidad de selecciones')
    cL2, cU2 = vector_c(L2, pos, N), vector_c(U2, pos, N)
    F, G = [], []
    for L1, U1 in previos:
        if (L1 | U1) != (L2 | U2 | {centro}):
            raise Falla('identidad de conjuntos')
        cL1, cU1 = vector_c(L1, pos, N), vector_c(U1, pos, N)
        F.append([cL1[k] - cL2[k] for k in range(N)])
        G.append([cU1[k] - cU2[k] for k in range(N)])
    for sg, par in enumerate(sels):
        if type(par) is not list or len(par) != 2 or type(par[0]) is not list or type(par[1]) is not list:
            raise Falla('selección mal formada')
        lam, mus = par
        if len(lam) != r:
            raise Falla('largo de λ')
        lam = [numero_exacto(x) for x in lam]
        if min(lam) < 0 or max(lam) <= 0:
            raise Falla('λ negativo o nulo')
        resto = [Fraction(0)] * N
        for w in range(r):
            phi = G[w] if sg >> w & 1 else F[w]
            for k in range(N):
                resto[k] += lam[w] * phi[k]
        for item in mus:
            if type(item) is not list or len(item) != 2 or type(item[0]) is not int:
                raise Falla('multiplicador mal formado')
            idx, val = item
            mu = numero_exacto(val)
            if mu < 0 or not (0 <= idx < len(camino)):
                raise Falla('multiplicador inválido')
            for k in range(N):
                resto[k] -= mu * camino[idx][k]
        if min(resto) < 0:
            raise Falla('selección sin certificado')
    ESTAD['cortes_ec'] += 1
    ESTAD['selecciones'] += len(sels)
    return len(sels)


def controlar_hoja(hoja, rectas, pos, camino, N):
    mascara = lambda m: frozenset(i for i in range(N) if m >> i & 1)
    Q = frozenset(range(N))
    etapas = []
    for centro, ms in hoja['tipo']:
        if centro not in Q:
            raise Falla('centro fuera de Q')
        if colineal(Q, rectas):
            raise Falla('Q sin rango 3')
        cl = [mascara(m) for m in ms]
        if len(cl) < 2:
            raise Falla('menos de dos clases')
        if len(set(cl)) != len(cl) or set(cl) != clases_en(centro, Q, rectas):
            raise Falla('clases distintas de las rectas del centro')
        etapas.append((centro, cl))
        Q = Q - {centro}
    if not colineal(Q, rectas):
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
            if type(w) is not int:
                raise Falla('testigo mal formado')
            if w == -1:
                n_formas += controlar_ec(mult[t - 1][i], previos, L2, U2, etapas[t][0], pos, camino, N)
                continue
            if not (0 <= w < len(previos)):
                raise Falla('testigo fuera de rango')
            L1, U1 = previos[w]
            if (L1 | U1) != (L2 | U2 | {etapas[t][0]}):
                raise Falla('identidad de conjuntos')
            cL1, cU1, cL2, cU2 = (vector_c(X, pos, N) for X in (L1, U1, L2, U2))
            f = [cL1[k] - cL2[k] for k in range(N)]
            g = [cU1[k] - cU2[k] for k in range(N)]
            if len(mult[t - 1][i]) != 2:
                raise Falla('multiplicadores mal formados')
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


def recorrer(nodo, rectas, pos, camino, cuenta, N, prof=0):
    if 'tipo' in nodo:
        cuenta['hojas'] += 1
        cuenta['prof'] = max(cuenta['prof'], prof)
        cuenta['formas'] += controlar_hoja(nodo, rectas, pos, camino, N)
        return
    h = nodo['h']
    if len(h) != N or 'mayor' not in nodo or 'menor' not in nodo:
        raise Falla('nodo interno incompleto')
    if any(type(x) is not int for x in h):
        raise Falla('forma de corte no entera')  # con enteros, μ·h queda exacto
    recorrer(nodo['mayor'], rectas, pos, camino + [list(h)], cuenta, N, prof + 1)
    recorrer(nodo['menor'], rectas, pos, camino + [[-x for x in h]], cuenta, N, prof + 1)


def automorfismos(rectas, N):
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


def modo_arboles(N, ruta):
    rectas = geometria(N)
    cuenta = {'hojas': 0, 'formas': 0, 'prof': 0}
    certs = errores = 0
    for linea in open(ruta):
        c = json.loads(linea)
        orden = tuple(c['orden'])
        if c.get('N') != N or sorted(orden) != list(range(N)):
            raise Falla('orden inválido')
        pos = {x: k for k, x in enumerate(orden)}
        certs += 1
        try:
            recorrer(c['arbol'], rectas, pos, [], cuenta, N)
        except Falla as ex:
            errores += 1
            print('FALLA', orden, ex)
    print('archivo', ruta.split('/')[-1], 'certificados', certs, 'hojas', cuenta['hojas'],
          'desigualdades', cuenta['formas'], 'profundidad', cuenta['prof'], 'errores', errores,
          'cortes_ec', ESTAD['cortes_ec'], 'selecciones_ec', ESTAD['selecciones'])


def modo_lista(N, ruta_sin, rutas):
    rectas = geometria(N)
    esperados = set()
    for linea in open(ruta_sin):
        v = linea.split()
        if v and v[0] == 'SIN':
            i = v.index('orden')
            esperados.add(tuple(int(x) for x in v[i + 1:i + 1 + N]))
    vistos = []
    for ruta in rutas:
        for linea in open(ruta):
            i = linea.index('"orden":')
            j = linea.index(']', i)
            vistos.append(tuple(json.loads(linea[i + 8:j + 1])))
    print('certificados', len(vistos), 'distintos', len(set(vistos)), 'esperados', len(esperados))
    print('coincide con la lista de la fase 2a:', set(vistos) == esperados and len(vistos) == len(set(vistos)))
    auts = automorfismos(rectas, N)
    print('aut por vuelta atrás', len(auts))
    if len(vistos) * len(auts) > 30_000_000:
        # Variante sin memoria grande (P12: 352 millones de órdenes no caben en un conjunto).
        # Cada representante es el mínimo lexicográfico de su órbita y los representantes son distintos.
        # Dos órbitas que se cortan son iguales y tendrían el mismo mínimo. Entonces son disjuntas.
        for orden in vistos:
            orbita = {tuple(g[x] for x in orden) for g in auts}
            if len(orbita) != len(auts):
                raise Falla('acción no libre')
            if min(orbita) != orden:
                raise Falla('representante no canónico')
        if len(vistos) != len(set(vistos)):
            raise Falla('representantes repetidos')
        print('órbitas disjuntas (representantes canónicos y distintos); órdenes cubiertos', len(vistos) * len(auts))
        return
    cubiertos = set()
    base = [N ** k for k in range(N)]
    for orden in vistos:
        orbita = {sum(g[x] * base[k] for k, x in enumerate(orden)) for g in auts}
        if len(orbita) != len(auts):
            raise Falla('acción no libre')
        if cubiertos & orbita:
            raise Falla('órbitas que se cortan')
        cubiertos |= orbita
    print('órbitas disjuntas; órdenes cubiertos', len(cubiertos))


def main():
    N = int(sys.argv[1])
    if sys.argv[2] == '--arboles':
        modo_arboles(N, sys.argv[3])
    elif sys.argv[2] == '--lista':
        modo_lista(N, sys.argv[3], sys.argv[4:])
    else:
        raise SystemExit('modo desconocido')


if __name__ == '__main__':
    main()
