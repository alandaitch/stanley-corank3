# Control de la fase 1 por muestra, escrito por la sesión coordinadora.
# Busca un tipo anidado por dominancia (RESULTADO.md de la raíz, §5) con un programa propio.
# Predicción de la fase 1: hay tipo si y solo si el orden no cae en una órbita aplazada.
#
# Uso: python3 control_coordinador_fase1.py catalogo_10.txt fase1_aplazados.txt semilla
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import control_coordinador_fase2 as C

N = 10
LIMITE = 2_000_000


class Limite(Exception):
    pass


def buscar(rectas, orden):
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
        if C.colineal(Q, rectas):
            return True
        clave = (Q, previos)
        if clave in fallidos:
            return False
        nodos[0] += 1
        if nodos[0] > LIMITE:
            raise Limite
        for j in sorted(Q, key=lambda x: -pos[x]):
            Qn = Q - {j}
            cls = sorted(C.clases_en(j, Q, rectas), key=lambda X: sorted(X))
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
    espacios = C.leer_catalogo(sys.argv[1])
    rng = random.Random(int(sys.argv[3]))
    aplazados = {}
    for linea in open(sys.argv[2]):
        v = linea.split()
        aplazados.setdefault(int(v[2]), []).append(tuple(int(x) for x in v[4:]))
    # Órbitas aplazadas completas, por automorfismos.
    cubiertos = {}
    for e, reps in aplazados.items():
        rectas = C.todas_las_rectas(espacios[e][1])
        auts = C.automorfismos(rectas)
        cubiertos[e] = {tuple(g[x] for x in o) for o in reps for g in auts}
    rango3 = [e for e, (aut, largas) in enumerate(espacios) if not (len(largas) == 1 and len(largas[0]) == N)]
    muestra = rng.sample(rango3, 60) + sorted(aplazados)
    acuerdo = desacuerdo = indecisos = 0
    sin_tipo = 0
    for e in muestra:
        rectas = C.todas_las_rectas(espacios[e][1])
        ordenes = [tuple(rng.sample(range(N), N)) for _ in range(8)]
        if e in aplazados:
            ordenes += rng.sample(aplazados[e], min(3, len(aplazados[e])))
        for o in ordenes:
            esperado = o not in cubiertos.get(e, set())
            sin_tipo += not esperado
            hay, nodos = buscar(rectas, o)
            if hay is None:
                indecisos += 1
                print('INDECISO', e, o, nodos)
            elif hay == esperado:
                acuerdo += 1
            else:
                desacuerdo += 1
                print('DESACUERDO', e, o, 'esperado', esperado, 'propio', hay, nodos)
        print('espacio', e, 'recta mayor', max(len(R) for R in rectas), 'acuerdos acumulados', acuerdo, flush=True)
    print('acuerdos', acuerdo, 'desacuerdos', desacuerdo, 'indecisos', indecisos, 'ordenes aplazados en la muestra', sin_tipo)


if __name__ == '__main__':
    main()
