# Control de la fase 1 por muestra, con una búsqueda propia (exhaustividad de las fallas de B).
# Adapta diez-clases/control_coordinador_fase1.py (sesión coordinadora) a N puntos de PG(2,3).
# Predicción de la fase 1: un orden tiene tipo por dominancia si y solo si su órbita no está aplazada.
# La órbita se reconoce por su representante: el orden menor bajo Aut (vuelta atrás propia).
# Uso: python3 control_fase1_muestra.py N aplazados.txt órdenes_al_azar aplazados_directos semilla
# aplazados.txt: líneas con "orden s_0 .. s_{N-1}" (por ejemplo, la concatenación de fN/p*.fallas).
import random
import sys

import verificar_fase2b as V

LIMITE = 3_000_000


class Limite(Exception):
    pass


def buscar(N, rectas, orden):
    pos = {x: k for k, x in enumerate(orden)}

    def cv(X):
        v = [0] * N
        for x in X:
            for k in range(pos[x], N):
                v[k] += 1
        return tuple(v)

    def domina(a, b):
        return all(x <= y for x, y in zip(a, b))

    fallidos = set()
    nodos = [0]

    def ordenes(cls, Qn, previos):
        r = len(cls)

        def rec(usadas, L, seq, cortes):
            if len(seq) == r:
                yield cortes
                return
            for i in range(r):
                if usadas >> i & 1:
                    continue
                L2 = L | cls[i]
                nuevo = cortes
                if len(seq) + 1 < r:
                    par = (cv(L2), cv(Qn - L2))
                    if previos is not None and not any(domina(par[0], p) and domina(par[1], q) for p, q in previos):
                        continue
                    nuevo = cortes + (par,)
                yield from rec(usadas | 1 << i, L2, seq + [i], nuevo)

        yield from rec(0, frozenset(), [], ())

    def dfs(Q, previos):
        if V.colineal(Q, rectas):
            return True
        clave = (Q, previos)
        if clave in fallidos:
            return False
        nodos[0] += 1
        if nodos[0] > LIMITE:
            raise Limite
        for j in sorted(Q, key=lambda x: -pos[x]):
            Qn = Q - {j}
            cls = sorted(V.clases_en(j, Q, rectas), key=lambda X: sorted(X))
            vistos = set()
            for cortes in ordenes(cls, Qn, previos):
                clave2 = frozenset(cortes)
                if clave2 in vistos:
                    continue
                vistos.add(clave2)
                if dfs(Qn, clave2):
                    return True
        fallidos.add(clave)
        return False

    try:
        return dfs(frozenset(range(N)), None), nodos[0]
    except Limite:
        return None, nodos[0]


def main():
    N = int(sys.argv[1])
    rectas = V.geometria(N)
    auts = V.automorfismos(rectas, N)
    aplazados = set()
    for linea in open(sys.argv[2]):
        v = linea.split()
        if 'orden' in v:
            i = v.index('orden')
            aplazados.add(tuple(int(x) for x in v[i + 1:i + 1 + N]))
    rng = random.Random(int(sys.argv[5]))
    muestra = [tuple(rng.sample(range(N), N)) for _ in range(int(sys.argv[3]))]
    muestra += rng.sample(sorted(aplazados), int(sys.argv[4]))
    acuerdo = desacuerdo = indecisos = sin_tipo = 0
    for o in muestra:
        rep = min(tuple(g[x] for x in o) for g in auts)
        esperado = rep not in aplazados
        sin_tipo += not esperado
        hay, nodos = buscar(N, rectas, o)
        if hay is None:
            indecisos += 1
            print('INDECISO', o, nodos)
        elif hay == esperado:
            acuerdo += 1
        else:
            desacuerdo += 1
            print('DESACUERDO', o, 'esperado', esperado, 'propio', hay, nodos)
    print('N', N, 'aut', len(auts), 'órdenes', len(muestra), 'acuerdos', acuerdo, 'desacuerdos', desacuerdo,
          'indecisos', indecisos, 'órdenes aplazados en la muestra', sin_tipo)


if __name__ == '__main__':
    main()
