# Fase 2: certificados por celdas para los órdenes sin tipo anidado por dominancia.
#
# Marco. Fijá un espacio N de 10 puntos y un orden s (s[i] = punto de rango i, rango 0 = más pesado).
# Coordenadas: d_k = a_{s[k]} - a_{s[k+1]} (k < 9) y d_9 = a_{s[9]}. El cono del orden es d >= 0.
# Para un conjunto X: a(X) = sum_k d_k c_k(X), con c_k(X) = |X ∩ {s[0], ..., s[k]}|.
# Lema 4 de RESULTADO.md: un tipo es anidado en a si cada corte (L', U') de la etapa t+1
# tiene un corte (L, U) de la etapa t con a(L) - a(L') >= 0 y a(U) - a(U') >= 0.
#
# Certificado. Un árbol binario parte el cono con hiperplanos h·d = 0 (hijos h·d >= 0 y h·d <= 0).
# Cada hoja da un tipo, un testigo por corte y multiplicadores de Farkas (forma rala: pares índice, valor):
# cada forma requerida f cumple f - sum_j mu_j h_j >= 0 coeficiente a coeficiente, con mu >= 0.
# Entonces f >= 0 en toda la hoja. Las hojas cubren el cono cerrado. Vale para todo peso del orden.
#
# Búsqueda. Generadores de cada celda por doble descripción. Un tipo con testigo fijo vale en la celda
# si vale en cada generador. Si no hay tipo, se corta la celda con una forma violada de un tipo
# hallado en un punto interior. Los generadores solo guían la búsqueda: la prueba son los multiplicadores.
#
# Uso: python3 construir_conos.py catalogo_10.txt fallas.txt salida.jsonl
import json, sys
from fractions import Fraction
from math import gcd

import z3

M = 10
FULL = (1 << M) - 1


def leer_catalogo(fn):
    esp = []
    for linea in open(fn):
        t = list(map(int, linea.split()))
        aut, k, larg = t[0], t[1], t[2:]
        if k == 1 and larg[0] == FULL:
            continue
        esp.append(larg)
    return esp


def todas_rectas(larg):
    r = list(larg)
    for a in range(M):
        for b in range(a + 1, M):
            if not any((H >> a & 1) and (H >> b & 1) for H in larg):
                r.append((1 << a) | (1 << b))
    return r


def mapear(X, rk):
    Y = 0
    for p in range(M):
        if X >> p & 1:
            Y |= 1 << rk[p]
    return Y


class EspacioR:
    """Espacio en etiquetas de rango."""

    def __init__(self, rectas, orden):
        self.rk = [0] * M
        for i, p in enumerate(orden):
            self.rk[p] = i
        self.orden = orden
        R = [mapear(H, self.rk) for H in rectas]
        self.por = [[H for H in R if H >> p & 1] for p in range(M)]
        self.l2 = [[0] * M for _ in range(M)]
        for H in R:
            for a in range(M):
                if H >> a & 1:
                    for b in range(M):
                        if b != a and H >> b & 1:
                            self.l2[a][b] = H

    def colineal(self, Q):
        if bin(Q).count('1') <= 2:
            return True
        p = (Q & -Q).bit_length() - 1
        Q1 = Q & (Q - 1)
        q = (Q1 & -Q1).bit_length() - 1
        return Q & ~self.l2[p][q] == 0


def pesos_subconjuntos(v):
    a = [0] * M
    acc = 0
    for i in range(M - 1, -1, -1):
        acc += v[i]
        a[i] = acc
    w = [0] * (1 << M)
    for S in range(1, 1 << M):
        low = S & -S
        w[S] = w[S ^ low] + a[low.bit_length() - 1]
    return w


def buscar(E, gens, limite=3_000_000):
    """Tipo con testigo fijo válido en todos los generadores. Devuelve [(j, clases, cortes)] o None."""
    W = [pesos_subconjuntos(v) for v in gens]

    def dom(B, A):
        for w in W:
            if w[B] > w[A]:
                return False
        return True

    memo = set()
    traza = []
    nodos = [0]

    def etapa(Q, prev):
        if prev is not None:
            key = (Q, tuple(sorted(L for L, U in prev)))
            if key in memo:
                return False
        for j in range(M - 1, -1, -1):
            if not Q >> j & 1:
                continue
            Q2 = Q ^ (1 << j)
            cl = [H & Q2 for H in E.por[j] if H & Q2]
            if ordenar(Q2, cl, 0, 0, [], [], prev, E.colineal(Q2), j):
                return True
        if prev is not None:
            memo.add(key)
        return False

    def ordenar(Q2, cl, usados, bajo, orden, cortes, prev, ultimo, j):
        d = len(cl)
        if len(orden) == d - 1:
            resto = [i for i in range(d) if not usados >> i & 1]
            traza.append((j, [cl[i] for i in orden + resto], list(cortes)))
            ok = True if ultimo else etapa(Q2, cortes)
            if not ok:
                traza.pop()
            return ok
        for i in range(d):
            if usados >> i & 1:
                continue
            nodos[0] += 1
            if nodos[0] > limite:
                raise RuntimeError('limite de nodos')
            L = bajo | cl[i]
            U = Q2 ^ L
            if prev is not None and not any(dom(L, pl) and dom(U, pu) for pl, pu in prev):
                continue
            orden.append(i)
            cortes.append((L, U))
            if ordenar(Q2, cl, usados | (1 << i), L, orden, cortes, prev, ultimo, j):
                return True
            cortes.pop()
            orden.pop()
        return False

    return list(traza) if etapa(FULL, None) else None


def cnt(X, k):
    return bin(X & ((1 << (k + 1)) - 1)).count('1')


def forma(A, B):
    """Forma en d de a(A) - a(B) (etiquetas de rango)."""
    return [cnt(A, k) - cnt(B, k) for k in range(M)]


def dot(h, v):
    return sum(x * y for x, y in zip(h, v))


def prim(v):
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    return tuple(x // g for x in v) if g else tuple(v)


def agregar(gens, cons, h):
    """Doble descripción: generadores de cono(gens) ∩ {h·d >= 0}."""
    P = [v for v in gens if dot(h, v) > 0]
    Z = [v for v in gens if dot(h, v) == 0]
    N = [v for v in gens if dot(h, v) < 0]
    T = {v: frozenset(i for i, c in enumerate(cons) if dot(c, v) == 0) for v in gens}
    nuevos = P + Z
    for v in P:
        for w in N:
            t = T[v] & T[w]
            if any(u != v and u != w and t <= T[u] for u in gens):
                continue
            hv, hw = dot(h, v), dot(h, w)
            nuevos.append(prim([hv * b - hw * a for a, b in zip(v, w)]))
    return list(dict.fromkeys(nuevos)), cons + [list(h)]


def testigos_fijos(traza, gens):
    """Para cada etapa t>=1 y corte: índice de un corte anterior válido en todos los generadores."""
    tes = []
    for t in range(1, len(traza)):
        prev, cur = traza[t - 1][2], traza[t][2]
        fila = []
        for (L2, U2) in cur:
            k = next(k for k, (L, U) in enumerate(prev)
                     if all(dot(forma(L, L2), v) >= 0 and dot(forma(U, U2), v) >= 0 for v in gens))
            fila.append(k)
        tes.append(fila)
    return tes


def multiplicadores(f, camino):
    """mu >= 0 con f - sum mu_j h_j >= 0 coeficiente a coeficiente (z3, aritmética exacta)."""
    if all(x >= 0 for x in f):
        return [0] * len(camino)
    s = z3.Solver()
    mu = [z3.Real('mu%d' % j) for j in range(len(camino))]
    for x in mu:
        s.add(x >= 0)
    for k in range(M):
        s.add(f[k] - z3.Sum([mu[j] * camino[j][k] for j in range(len(camino))] + [z3.RealVal(0)]) >= 0)
    if s.check() != z3.sat:
        return None
    mod = s.model()
    out = []
    for x in mu:
        val = mod.eval(x, model_completion=True)
        out.append(Fraction(val.numerator_as_long(), val.denominator_as_long()))
    return out


def a_puntos(X, orden):
    Y = 0
    for i in range(M):
        if X >> i & 1:
            Y |= 1 << orden[i]
    return Y


def hoja(E, traza, gens, camino):
    tes = testigos_fijos(traza, gens)
    mults = []
    for t in range(1, len(traza)):
        prev, cur = traza[t - 1][2], traza[t][2]
        fila = []
        for i, (L2, U2) in enumerate(cur):
            L, U = prev[tes[t - 1][i]]
            par = []
            for f in (forma(L, L2), forma(U, U2)):
                mu = multiplicadores(f, camino)
                if mu is None:
                    raise RuntimeError('sin multiplicadores')
                par.append([[j, str(x)] for j, x in enumerate(mu) if x != 0])  # forma rala: (índice, valor)
            fila.append(par)
        mults.append(fila)
    tipo = [[a_puntos(1 << j, E.orden).bit_length() - 1, [a_puntos(c, E.orden) for c in cl]] for (j, cl, _) in traza]
    return {'tipo': tipo, 'testigos': tes, 'mult': mults}


def refinar(E, gens, cons, camino, prof, est, maxprof=60):
    tr = buscar(E, gens)
    if tr is not None:
        est['hojas'] += 1
        est['prof'] = max(est['prof'], prof)
        return hoja(E, tr, gens, camino)
    if prof >= maxprof:
        raise RuntimeError('profundidad')
    p = [sum(v[k] for v in gens) for k in range(M)]
    tp = buscar(E, [p])
    if tp is None:
        raise RuntimeError('sin pila en el punto interior %s' % p)
    mejor = None
    for t in range(1, len(tp)):
        prev, cur = tp[t - 1][2], tp[t][2]
        for (L2, U2) in cur:
            cand = []
            for (L, U) in prev:
                f, g = forma(L, L2), forma(U, U2)
                if dot(f, p) < 0 or dot(g, p) < 0:
                    continue
                peor = min(min(dot(f, v), dot(g, v)) for v in gens)
                cand.append((peor, f, g))
            cand.sort(key=lambda x: -x[0])
            peor, f, g = cand[0]
            if peor < 0:
                hf = min(dot(f, v) for v in gens)
                hg = min(dot(g, v) for v in gens)
                h = f if hf <= hg else g
                if mejor is None or peor < mejor[0]:
                    mejor = (peor, h)
    h = list(mejor[1])
    g1, c1 = agregar(gens, cons, h)
    r1 = refinar(E, g1, c1, camino + [h], prof + 1, est, maxprof)
    hm = [-x for x in h]
    g2, c2 = agregar(gens, cons, hm)
    r2 = refinar(E, g2, c2, camino + [hm], prof + 1, est, maxprof)
    return {'h': h, 'mayor': r1, 'menor': r2}


def certificar(rectas, orden):
    E = EspacioR(rectas, orden)
    gens = [tuple(1 if k == i else 0 for k in range(M)) for i in range(M)]
    cons = [list(g) for g in gens]
    est = {'hojas': 0, 'prof': 0}
    arbol = refinar(E, gens, cons, [], 0, est)
    return arbol, est


def main():
    esp = leer_catalogo(sys.argv[1])
    casos = []
    for linea in open(sys.argv[2]):
        t = linea.split()
        if not t or t[0] not in ('espacio', 'APLAZADO'):
            continue
        if t[0] == 'APLAZADO':
            t = t[1:]
        idx = int(t[1])
        orden = list(map(int, t[3:3 + M]))
        casos.append((idx, orden))
    casos = list(dict.fromkeys((i, tuple(o)) for i, o in casos))
    out = open(sys.argv[3], 'w')
    tot_h = 0
    sin = 0
    for idx, orden in casos:
        rectas = todas_rectas(esp[idx])
        try:
            arbol, est = certificar(rectas, list(orden))
        except (RuntimeError, StopIteration) as e:
            sin += 1
            print('SIN CERTIFICADO espacio %d orden %s: %s' % (idx, ' '.join(map(str, orden)), e))
            continue
        tot_h += est['hojas']
        out.write(json.dumps({'espacio': idx, 'orden': list(orden), 'arbol': arbol}) + '\n')
        out.flush()
        print('espacio %d orden %s hojas %d profundidad %d' % (idx, ' '.join(map(str, orden)), est['hojas'], est['prof']))
        sys.stdout.flush()
    print('casos %d con certificado %d sin certificado %d hojas %d' % (len(casos), len(casos) - sin, sin, tot_h))


if __name__ == '__main__':
    main()
