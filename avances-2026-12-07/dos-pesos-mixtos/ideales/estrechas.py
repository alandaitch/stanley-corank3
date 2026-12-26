"""Configuraciones con carga nm, armadas con AG(3,3).

Q son los 27 puntos de AG(3,3), o los 18 de dos planos paralelos. Cada punto de T recibe una
dirección de AG(3,3). Sus rectas mixtas son las rectas de esa dirección, restringidas a Q:
ternas, (3,1), o pares, (2,1). Así cada punto de T toca todo Q, y la carga vale nm.
Las rectas de las direcciones libres quedan como rectas de Q: Q es pavimento.

Truco (2,2): sea {x, y, z} una terna libre de Q, y sean t_i, t_j de T con dirección "plana".
t_i pierde sus ternas por x y por y: {x, a, b} y {y, c, d}. Gana la recta (2,2) {x, y, t_i, t_j}
y las rectas (2,1) {a, b, t_i} y {c, d, t_i}. Lo mismo t_j. La carga sigue en nm.
Después se agregan rectas solo de T sobre pares libres de T ("T no uniforme").

Uso: python3 -B estrechas.py SALIDA.json
"""
import itertools as it
import json
import random
import sys

F3 = range(3)
PUNTOS = [(a, b, c) for a in F3 for b in F3 for c in F3]
IDX = {p: 9 * p[0] + 3 * p[1] + p[2] for p in PUNTOS}
DIRS = [d for d in PUNTOS if d != (0, 0, 0) and d[next(i for i in range(3) if d[i])] == 1]
assert len(DIRS) == 13


def suma(p, d, k=1):
    return tuple((p[i] + k * d[i]) % 3 for i in range(3))


def clase(d, planos):
    """Rectas de la dirección d, restringidas a los puntos con tercera coordenada en planos."""
    out = set()
    for p in PUNTOS:
        L = frozenset(q for q in (p, suma(p, d), suma(p, d, 2)) if q[2] in planos)
        if len(L) >= 2:
            out.add(L)
    return out


def armar(planos, dirs_T, k22, n_rectas_T, rng):
    Qp = [p for p in PUNTOS if p[2] in planos]
    num = {p: i for i, p in enumerate(Qp)}
    n, m = len(Qp), len(dirs_T)
    T = list(range(n, n + m))
    # por punto de T: conjunto de bloques de Q (frozensets de puntos de Q)
    bloques = {T[i]: set(clase(d, planos)) for i, d in enumerate(dirs_T)}
    libres = [d for d in DIRS if d not in dirs_T]
    ternas_libres = [L for d in libres for L in clase(d, planos) if len(L) == 3]
    rng.shuffle(ternas_libres)
    rotas, rectas22 = set(), []
    planas = [t for i, t in enumerate(T) if all(len(L) == 3 for L in bloques[t])]
    pares_T = [(s, t) for s, t in it.combinations(planas, 2)]
    rng.shuffle(pares_T)
    for terna in ternas_libres:
        if len(rectas22) >= k22 or not pares_T:
            break
        x, y = rng.sample(sorted(terna), 2)
        ok = None
        for (s, t) in pares_T:
            Bs = [L for L in bloques[s] if x in L or y in L]
            Bt = [L for L in bloques[t] if x in L or y in L]
            if all(len(L) == 3 for L in Bs + Bt) and len(Bs) == 2 and len(Bt) == 2:
                ok = (s, t, Bs, Bt)
                break
        if ok is None:
            continue
        s, t, Bs, Bt = ok
        pares_T.remove((s, t))
        for u, B in ((s, Bs), (t, Bt)):
            for L in B:
                bloques[u].remove(L)
                bloques[u].add(L - {x, y})
        rotas.add(terna)
        rectas22.append((x, y, s, t))
    mixtas = []
    for t in T:
        for L in bloques[t]:
            if len(L) >= 2:
                mixtas.append(sorted(num[p] for p in L) + [t])
    for x, y, s, t in rectas22:
        mixtas.append(sorted([num[x], num[y]]) + [s, t])
    for L in ternas_libres:
        if L not in rotas:
            mixtas.append(sorted(num[p] for p in L))
    # rectas solo de T sobre pares libres de T
    usados = {(min(s, t), max(s, t)) for _, _, s, t in rectas22}
    largos = []
    for _ in range(n_rectas_T):
        for _ in range(500):
            L = sorted(rng.sample(T, rng.choice([3, 3, 4, 5])))
            p = set(it.combinations(L, 2))
            if len(L) < m and not p & usados:
                usados |= p
                mixtas.append(L)
                largos.append(len(L))
                break
    return n, m, mixtas, len(rectas22), largos


def main(salida):
    rng = random.Random(5)
    planas = [d for d in DIRS if d[2] == 0]          # 4 direcciones dentro de un plano z = c
    otras = [d for d in DIRS if d[2] != 0]           # 9 direcciones que cruzan los planos
    pedidos = [
        # (planos, cantidad de direcciones planas, cantidad de otras, k22, rectas de T)
        ((0, 1, 2), 4, 8, 3, 3),     # n = 27, m = 12: borde del cono
        ((0, 1, 2), 3, 9, 2, 0),     # n = 27, m = 12, T uniforme
        ((0, 1, 2), 4, 7, 4, 2),     # n = 27, m = 11: arriba del cono
        ((0, 1, 2), 4, 6, 6, 2),     # n = 27, m = 10
        ((0, 1, 2), 3, 6, 3, 2),     # n = 27, m = 9
        ((0, 1, 2), 4, 3, 1, 1),     # n = 27, m = 7
        ((0, 1), 3, 9, 3, 2),        # n = 18, m = 12: cono
        ((0, 1), 3, 8, 2, 2),        # n = 18, m = 11
        ((0, 1), 3, 7, 3, 0),        # n = 18, m = 10, T uniforme
        ((0, 1), 3, 5, 1, 2),        # n = 18, m = 8
    ]
    confs = []
    for planos, kp, ko, k22, nT in pedidos:
        dirs_T = rng.sample(planas, kp) + rng.sample(otras, ko)
        if len(planos) == 2:
            # con dos planos, las direcciones planas deben dejar una libre para el truco (2,2)
            assert kp <= 3
        n, m, mixtas, hechas, largos = armar(planos, dirs_T, k22, nT, rng)
        nombre = f'ag33_n{n}_m{m}_c{hechas}_T{"-".join(map(str, largos)) or "unif"}'
        confs.append({'nombre': nombre, 'n': n, 'm': m, 'estilo': 'ag33', 'mixtas': mixtas})
        print(nombre, flush=True)
    json.dump(confs, open(salida, 'w'))


if __name__ == '__main__':
    main(sys.argv[1])
