#!/usr/bin/env python3
# Control de la nota «El paso abstracto por clases de peso». Ningún humano revisó este programa.
#
# Comprueba tres enunciados contra la definición literal de la transición:
#   1. Lema de clases: reordenar una clase de Y en el orden de S conserva la transición.
#   2. Lema de borrado: quitar de S y de Y una letra suelta que conserva su lugar, o lo atrasa en uno,
#      conserva la transición.
#   3. Corolario de dos pasos: «C tiene cadena» depende solo de la palabra de clases finas de C.
#
# Uso: python3 control_paso_por_clases.py [semilla] [casos de un paso] [casos de dos pasos]
import itertools
import random
import sys


def leq(P, V):
    return all(x <= y for x, y in zip(sorted(P), sorted(V)))


def sirve(P, V, g):
    if len(V) == len(P):
        return leq(P, V)
    if len(V) == len(P) + 1:
        return leq(V, list(P) + [g])
    return False


def prefijos(X):
    out = []
    acc = []
    for blk in X[:-1]:
        acc = acc + list(blk)
        out.append(list(acc))
    return out


def transicion(S, Y, g):
    pY = prefijos(Y)
    return all(any(sirve(P, V, g) for V in pY) for P in prefijos(S))


def disposiciones(letras, parejas):
    enpar = {z for q in parejas for z in q}
    bloques = [tuple(q) for q in parejas] + [(z,) for z in letras if z not in enpar]
    return itertools.permutations(bloques)


def al_azar(rng, N, prob_pareja, prohibidas):
    perm = list(range(N))
    rng.shuffle(perm)
    S = []
    i = 0
    while i < N:
        if i + 1 < N and rng.random() < prob_pareja and {perm[i], perm[i + 1]} not in prohibidas:
            S.append((perm[i], perm[i + 1]))
            i += 2
        else:
            S.append((perm[i],))
            i += 1
    return S


def un_paso(rng, casos):
    tot = mal_clases = borrados = mal_borrado = 0
    for it in range(casos):
        N = rng.randint(5, 7)
        g = N
        a, b, e, f = sorted(rng.sample(range(N), 4))
        S = al_azar(rng, N, 0.2, ({a, b}, {e, f}))
        if it % 2 == 0:
            # la mitad de los casos en el régimen: a, luego e y f, luego b
            orden = [z for blk in S for z in blk]
            lug = sorted(orden.index(z) for z in (a, b, e, f))
            ef = [e, f]
            rng.shuffle(ef)
            cambio = dict(zip([orden[q] for q in lug], [a, ef[0], ef[1], b]))
            S = [tuple(cambio.get(z, z) for z in blk) for blk in S]
            S = [blk for blk in S]
            if any(set(blk) in ({a, b}, {e, f}) for blk in S if len(blk) == 2):
                continue
        ordS = [z for blk in S for z in blk]
        posS = {z: i + 1 for i, z in enumerate(ordS)}
        sueltas = {blk[0] for blk in S if len(blk) == 1} - {a, b, e, f}

        def clase(z):
            return 0 if z < a else 1 if z < b else 2 if z < e else 3 if z < f else 4

        for Y in disposiciones(range(g + 1), [(a, b), (e, f)]):
            Y = list(Y)
            if not transicion(S, Y, g):
                continue
            tot += 1
            Y2 = list(Y)
            for k in range(5):
                lugares = [i for i, blk in enumerate(Y2) if len(blk) == 1 and blk[0] != g and clase(blk[0]) == k]
                orden = sorted((Y2[i][0] for i in lugares), key=lambda z: posS[z])
                for i, z in zip(lugares, orden):
                    Y2[i] = (z,)
            if not transicion(S, Y2, g):
                mal_clases += 1
            ordY = [z for blk in Y for z in blk]
            posY = {z: i + 1 for i, z in enumerate(ordY)}
            for z in sueltas:
                if posY[z] - posS[z] in (0, 1):
                    borrados += 1
                    ren = lambda w: w - (w > z)
                    S2 = [tuple(ren(w) for w in blk) for blk in S if blk != (z,)]
                    Yb = [tuple(ren(w) for w in blk) for blk in Y if blk != (z,)]
                    if not transicion(S2, Yb, g - 1):
                        mal_borrado += 1
    print('un paso: continuaciones %d; fallos del lema de clases %d; borrados %d; fallos del lema de borrado %d'
          % (tot, mal_clases, borrados, mal_borrado))
    return mal_clases + mal_borrado


def tiene_cadena(C, parB, parE, N):
    for B in disposiciones(range(N + 1), parB):
        B = list(B)
        if not transicion(C, B, N):
            continue
        for E in disposiciones(range(N + 2), parE):
            if transicion(B, list(E), N + 1):
                return True
    return False


def tiene_continuacion(C, parB, N):
    return any(transicion(C, list(B), N) for B in disposiciones(range(N + 1), parB))


def dos_pasos(rng, casos):
    con = sin = mal = hechos = fallas = 0
    it = 0
    while hechos < casos:
        it += 1
        N = 7
        # cuatro o cinco letras especiales seguidas: las genéricas quedan en una o dos clases finas
        nesp = rng.choice([4, 5])
        inicio = rng.randint(0, N - nesp)
        especiales = list(range(inicio, inicio + nesp))
        while True:
            e1 = rng.sample(especiales, 4)
            e2 = rng.sample(especiales, 4)
            parB = [tuple(sorted(e1[:2])), tuple(sorted(e1[2:]))]
            parE = [tuple(sorted(e2[:2])), tuple(sorted(e2[2:]))]
            if it % 2 == 0:
                e2 = sorted(e2)                      # la mitad: parejas de E separadas por peso
                parE = [(e2[0], e2[1]), (e2[2], e2[3])]
            if not any(set(q) == set(r) for q in parE for r in parB):
                break
        C = al_azar(rng, N, 0.15, [set(q) for q in parB])
        genericas = [z for z in range(N) if z not in especiales]
        fina = {z: sum(1 for w in especiales if w < z) for z in genericas}
        # otra C con la misma palabra de clases finas: permuta las genéricas dentro de cada clase
        cambio = {}
        for k in set(fina.values()):
            grupo = [z for z in genericas if fina[z] == k]
            otro = grupo[1:] + grupo[:1]             # giro: cambia toda clase con dos letras o más
            cambio.update(zip(grupo, otro))
        C2 = [tuple(cambio.get(z, z) for z in blk) for blk in C]
        if [frozenset(blk) for blk in C2] == [frozenset(blk) for blk in C]:
            continue                                 # la misma disposición: no hay nada que comparar
        hechos += 1
        r1 = tiene_cadena(C, parB, parE, N)
        r2 = tiene_cadena(C2, parB, parE, N)
        if r1:
            con += 1
        else:
            sin += 1
            if tiene_continuacion(C, parB, N):
                fallas += 1                          # sin cadena y con continuación: falla de dos pasos
        if r1 != r2:
            mal += 1
    print('dos pasos: casos %d; con cadena %d; sin cadena %d (con continuacion: %d); diferencias %d' % (casos, con, sin, fallas, mal))
    return mal


def main():
    semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(semilla)
    mal = un_paso(rng, int(sys.argv[2]) if len(sys.argv) > 2 else 400)
    mal += dos_pasos(rng, int(sys.argv[3]) if len(sys.argv) > 3 else 300)
    print('TODO BIEN' if mal == 0 else 'HAY FALLOS')


if __name__ == '__main__':
    main()
