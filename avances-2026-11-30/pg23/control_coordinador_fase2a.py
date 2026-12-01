# Control de la fase 2a (Lema E) escrito por la sesión coordinadora.
# No usa los λ ni las etiquetas D/C de los certificados. Lee solo el orden y el tipo.
# No importa ningún programa de esta carpeta. Usa enteros exactos.
#
# Controles:
#  1. El tipo es una pila del orden: centro en Q, Q de rango 3, clases = rectas del centro en Q.
#     El resto final es colineal.
#  2. Cada corte nuevo cumple el Lema E con todos los cortes de la etapa anterior como testigos.
#     Para cada selección decide por Fourier-Motzkin si existe λ >= 0, no nulo,
#     con sum λ_w φ_w >= 0 por coeficiente.
#  3. Los órdenes con tipo y los órdenes SIN forman la lista de aplazados de la fase 1, sin repetir.
#
# Uso: python3 control_coordinador_fase2a.py N directorio_fN
import glob
import os
import sys
from itertools import combinations, product
from math import gcd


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


def vector_c(X, pos, N):
    v = [0] * N
    for x in X:
        for k in range(pos[x], N):
            v[k] += 1
    return v


def cortes(clases):
    total = frozenset().union(*clases)
    out, L = [], frozenset()
    for C in clases[:-1]:
        L = L | C
        out.append((L, total - L))
    return out


def normalizar(c, b):
    g = 0
    for x in c:
        g = gcd(g, abs(x))
    g = gcd(g, abs(b))
    if g > 1:
        c = tuple(x // g for x in c)
        b //= g
    return (c, b)


def factible(desig, nvar):
    # Cada desigualdad (c, b) dice c·x + b >= 0. Decide si hay x real. Fourier-Motzkin exacto.
    ds = {normalizar(c, b) for c, b in desig}
    for v in range(nvar):
        pos = [d for d in ds if d[0][v] > 0]
        neg = [d for d in ds if d[0][v] < 0]
        nuevo = {d for d in ds if d[0][v] == 0}
        for cp, bp in pos:
            for cn, bn in neg:
                a, e = -cn[v], cp[v]
                nuevo.add(normalizar(tuple(a * x + e * y for x, y in zip(cp, cn)), a * bp + e * bn))
        ds = nuevo
    return all(b >= 0 for _, b in ds)


def existe_lambda(formas):
    r = len(formas)
    desig = [(tuple(1 if w == i else 0 for w in range(r)), 0) for i in range(r)]
    desig += [(tuple(f[k] for f in formas), 0) for k in range(len(formas[0]))]
    desig.append((tuple([1] * r), -1))
    return factible(desig, r)


def leer_tipo(tokens, N):
    i = tokens.index('tipo') + 1
    k = int(tokens[i]); i += 1
    etapas = []
    for _ in range(k):
        centro, n = int(tokens[i]), int(tokens[i + 1]); i += 2
        ms = [int(x) for x in tokens[i:i + n]]; i += n
        etapas.append((centro, [frozenset(p for p in range(N) if m >> p & 1) for m in ms]))
    return etapas


def controlar(orden, etapas, rectas, N, cuenta):
    pos = {x: k for k, x in enumerate(orden)}
    Q = frozenset(range(N))
    for centro, cl in etapas:
        if centro not in Q or colineal(Q, rectas):
            return 'centro fuera de Q o Q sin rango 3'
        if len(cl) < 2 or len(set(cl)) != len(cl) or set(cl) != clases_en(centro, Q, rectas):
            return 'clases distintas de las rectas del centro'
        Q = Q - {centro}
    if not colineal(Q, rectas):
        return 'resto final no colineal'
    for t in range(1, len(etapas)):
        previos = [(vector_c(L, pos, N), vector_c(U, pos, N)) for L, U in cortes(etapas[t - 1][1])]
        for L2, U2 in cortes(etapas[t][1]):
            cL2, cU2 = vector_c(L2, pos, N), vector_c(U2, pos, N)
            pares = [([a - b for a, b in zip(cL1, cL2)], [a - b for a, b in zip(cU1, cU2)])
                     for cL1, cU1 in previos]
            cuenta['cortes'] += 1
            if any(min(f) >= 0 and min(g) >= 0 for f, g in pares):
                cuenta['dominancia'] += 1
                continue
            cuenta['lema_e'] += 1
            for sel in product((0, 1), repeat=len(pares)):
                cuenta['selecciones'] += 1
                if not existe_lambda([par[s] for par, s in zip(pares, sel)]):
                    return 'corte sin certificado del Lema E'
    return None


def main():
    N, d = int(sys.argv[1]), sys.argv[2]
    rectas = geometria(N)
    aplazados = []
    for ruta in sorted(glob.glob(os.path.join(d, 'p*.fallas'))):
        for linea in open(ruta):
            v = linea.split()
            i = v.index('orden')
            aplazados.append(tuple(int(x) for x in v[i + 1:i + 1 + N]))
    vistos = []
    cuenta = {'tipos': 0, 'sin': 0, 'errores': 0, 'cortes': 0, 'dominancia': 0, 'lema_e': 0, 'selecciones': 0}
    for ruta in sorted(glob.glob(os.path.join(d, 'c*.txt'))):
        for linea in open(ruta):
            v = linea.split()
            i = v.index('orden')
            orden = tuple(int(x) for x in v[i + 1:i + 1 + N])
            if sorted(orden) != list(range(N)):
                raise SystemExit('orden inválido')
            vistos.append(orden)
            if v[0] == 'SIN':
                cuenta['sin'] += 1
                continue
            cuenta['tipos'] += 1
            falla = controlar(orden, leer_tipo(v, N), rectas, N, cuenta)
            if falla:
                cuenta['errores'] += 1
                print('FALLA', orden, falla)
    print('N', N, ' '.join(f'{k} {v}' for k, v in cuenta.items()))
    print('lista igual a los aplazados de la fase 1:',
          len(vistos) == len(set(vistos)) and set(vistos) == set(aplazados) and len(aplazados) == len(set(aplazados)),
          len(aplazados))


if __name__ == '__main__':
    main()
