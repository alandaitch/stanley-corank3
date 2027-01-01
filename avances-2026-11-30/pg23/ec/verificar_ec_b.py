# Segundo verificador de los árboles del Lema EC, con otra implementación.
# No importa verificar_ec.py ni ningún otro programa de la carpeta. Lo escribió el mismo autor.
#
# Diferencias con verificar_ec.py:
#  - Rectas de PG(2,3): span de dos puntos {p, q, p + q, p + 2q}, no núcleos de formas.
#  - Vectores c(X): sumas acumuladas del indicador de X en el orden.
#  - Desigualdades: enteros con denominador común (mínimo común múltiplo), sin Fraction en el bucle.
#  - Recorrido del árbol con una pila explícita.
#
# Controla en cada hoja: pila válida (centro en Q, Q de rango 3, clases = rectas del centro en Q,
# resto final colineal) y cada corte nuevo con testigo fijo (dos desigualdades) o con certificado EC
# (exactamente 2^r selecciones; λ >= 0 no nulo; μ >= 0; índices válidos; desigualdad por coeficiente).
# Uso: python3 verificar_ec_b.py N certificados.jsonl
import json
import sys
from fractions import Fraction
from math import gcd


def puntos_pg23():
    pts = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                v = (a, b, c)
                if v != (0, 0, 0) and next(x for x in v if x) == 1:
                    pts.append(v)
    return pts


def normalizar(v):
    v = tuple(x % 3 for x in v)
    lider = next(x for x in v if x)
    inv = 1 if lider == 1 else 2  # 2 * 2 = 4 = 1 en GF(3)
    return tuple((x * inv) % 3 for x in v)


def rectas_por_span(N):
    pts = puntos_pg23()
    indice = {p: i for i, p in enumerate(pts)}
    rectas = set()
    for i in range(13):
        for j in range(i + 1, 13):
            p, q = pts[i], pts[j]
            span = {indice[normalizar(tuple(p[k] + t * q[k] for k in range(3)))] for t in (1, 2)} | {i, j}
            r = frozenset(x for x in span if x < N)
            if len(r) >= 2:
                rectas.add(r)
    return rectas


def entero_o_fraccion(x):
    if type(x) is int:
        return Fraction(x)
    if type(x) is str:
        return Fraction(x)
    raise ValueError('número mal formado')


class Rechazo(Exception):
    pass


def geometria(N):
    rectas = rectas_por_span(N)
    return rectas, {x: [r for r in rectas if x in r] for x in range(N)}


def controlar_certificado(N, cert, rectas, por_punto, total):
    def colineal(Q):
        return len(Q) <= 2 or any(Q <= r for r in rectas)

    if True:
        orden = cert['orden']
        if cert.get('N') != N or sorted(orden) != list(range(N)):
            raise Rechazo('orden inválido')
        rango = [0] * N
        for k, x in enumerate(orden):
            rango[x] = k

        def cvec(X):
            ind = [0] * N
            for x in X:
                ind[rango[x]] = 1
            out, acc = [], 0
            for k in range(N):
                acc += ind[k]
                out.append(acc)
            return out

        if True:
            pila = [(cert['arbol'], [])]
            while pila:
                nodo, camino = pila.pop()
                if 'tipo' not in nodo:
                    h = nodo['h']
                    if len(h) != N or any(type(x) is not int for x in h):
                        raise Rechazo('forma de corte mal formada')
                    pila.append((nodo['menor'], camino + [[-x for x in h]]))
                    pila.append((nodo['mayor'], camino + [list(h)]))
                    continue
                total['hojas'] += 1
                # Pila.
                Q = set(range(N))
                etapas = []
                for centro, mascaras in nodo['tipo']:
                    if centro not in Q or colineal(Q):
                        raise Rechazo('centro o rango')
                    clases = [frozenset(x for x in range(N) if m >> x & 1) for m in mascaras]
                    esperadas = {frozenset((r & Q) - {centro}) for r in por_punto[centro]} - {frozenset()}
                    if len(clases) < 2 or len(set(clases)) != len(clases) or set(clases) != esperadas:
                        raise Rechazo('clases')
                    etapas.append((centro, clases))
                    Q.discard(centro)
                if not colineal(Q):
                    raise Rechazo('resto final')
                tes, mul = nodo['testigos'], nodo['mult']
                if len(tes) != len(etapas) - 1 or len(mul) != len(etapas) - 1:
                    raise Rechazo('transiciones')
                for t in range(1, len(etapas)):
                    def cortes(clases):
                        acum, out = frozenset(), []
                        todo = frozenset().union(*clases)
                        for c in clases[:-1]:
                            acum = acum | c
                            out.append((acum, todo - acum))
                        return out
                    prev, nuevos = cortes(etapas[t - 1][1]), cortes(etapas[t][1])
                    if len(tes[t - 1]) != len(nuevos) or len(mul[t - 1]) != len(nuevos):
                        raise Rechazo('cortes')
                    for i, (L2, U2) in enumerate(nuevos):
                        for (L1, U1) in prev:
                            if L1 | U1 != L2 | U2 | {etapas[t][0]}:
                                raise Rechazo('identidad')
                        cL2, cU2 = cvec(L2), cvec(U2)
                        F = [[a - b for a, b in zip(cvec(L1), cL2)] for (L1, U1) in prev]
                        G = [[a - b for a, b in zip(cvec(U1), cU2)] for (L1, U1) in prev]
                        w = tes[t - 1][i]
                        if type(w) is not int:
                            raise Rechazo('testigo')
                        if w >= 0:
                            if w >= len(prev) or type(mul[t - 1][i]) is not list or len(mul[t - 1][i]) != 2:
                                raise Rechazo('testigo fijo')
                            pares = [([Fraction(1) if q == w else Fraction(0) for q in range(len(prev))], mul[t - 1][i][0], 0),
                                     ([Fraction(1) if q == w else Fraction(0) for q in range(len(prev))], mul[t - 1][i][1], -1)]
                        elif w == -1:
                            m = mul[t - 1][i]
                            if type(m) is not dict or list(m.keys()) != ['ec'] or len(m['ec']) != 2 ** len(prev):
                                raise Rechazo('certificado EC')
                            pares = []
                            for sg, par in enumerate(m['ec']):
                                if type(par) is not list or len(par) != 2 or len(par[0]) != len(prev):
                                    raise Rechazo('selección')
                                pares.append(([entero_o_fraccion(x) for x in par[0]], par[1], sg))
                            total['selecciones'] += len(pares)
                        else:
                            raise Rechazo('testigo')
                        for lam, mus, sg in pares:
                            if min(lam) < 0 or max(lam) <= 0:
                                raise Rechazo('λ')
                            if type(mus) is not list:
                                raise Rechazo('μ')
                            mu = []
                            for item in mus:
                                if type(item) is not list or len(item) != 2 or type(item[0]) is not int:
                                    raise Rechazo('μ')
                                j, val = item[0], entero_o_fraccion(item[1])
                                if not (0 <= j < len(camino)) or val < 0:
                                    raise Rechazo('μ')
                                mu.append((j, val))
                            # Denominador común: todo pasa a enteros.
                            den = 1
                            for x in lam + [v for _, v in mu]:
                                den = den * x.denominator // gcd(den, x.denominator)
                            lam_e = [int(x * den) for x in lam]
                            mu_e = [(j, int(v * den)) for j, v in mu]
                            for k in range(N):
                                s = 0
                                for q in range(len(prev)):
                                    if sg == 0 and w >= 0:
                                        phi = F[q][k]
                                    elif sg == -1:
                                        phi = G[q][k]
                                    else:
                                        phi = G[q][k] if sg >> q & 1 else F[q][k]
                                    s += lam_e[q] * phi
                                for j, v in mu_e:
                                    s -= v * camino[j][k]
                                if s < 0:
                                    raise Rechazo('desigualdad')
                            total['desigualdades'] += 1


def verificar(N, ruta):
    rectas, por_punto = geometria(N)
    total = {'arboles': 0, 'hojas': 0, 'desigualdades': 0, 'selecciones': 0, 'errores': 0}
    for linea in open(ruta):
        cert = json.loads(linea)
        total['arboles'] += 1
        try:
            controlar_certificado(N, cert, rectas, por_punto, total)
        except (Rechazo, KeyError, TypeError, ValueError, IndexError, AttributeError) as e:
            total['errores'] += 1
            print('RECHAZO', cert.get('orden'), type(e).__name__, e)
    print('archivo', ruta.split('/')[-1], ' '.join(f'{k} {v}' for k, v in total.items()))


if __name__ == '__main__':
    verificar(int(sys.argv[1]), sys.argv[2])
