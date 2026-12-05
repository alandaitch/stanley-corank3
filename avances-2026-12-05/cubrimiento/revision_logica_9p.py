# Control propio del barrido de 9 puntos. No importa nada del autor.
# Enumera los espacios lineales etiquetados sobre 9 puntos {0..8} con rectas de a lo sumo 3 puntos
# que contienen la terna L = {6,7,8}. Equivale a: empaquetamientos de ternas que cortan a L en a lo sumo 1 punto.
# Cuenta con L sin orden (Burnside sobre S3 que permuta 6,7,8): total y con el filtro de invariante maximo.
# Controla ademas que todo espacio lineal de la lista tiene alguna terna de invariante maximo (trivial),
# y que el filtro es invariante por permutaciones de R (muestra al azar).
import itertools, random, time
P = list(range(9)); L = (6, 7, 8)
pid = {}
for i, (a, b) in enumerate(itertools.combinations(P, 2)): pid[(a, b)] = i
cand = [t for t in itertools.combinations(P, 3) if len(set(t) & set(L)) <= 1]
cmask = [sum(1 << pid[p] for p in itertools.combinations(t, 2)) for t in cand]
Lmask = sum(1 << pid[p] for p in itertools.combinations(L, 2))

def inv(t, grado): return tuple(sorted((grado[x] for x in t), reverse=True))

def pasa_filtro(ternas):
    todas = ternas + [L]; grado = [0] * 9
    for t in todas:
        for x in t: grado[x] += 1
    m = max(inv(t, grado) for t in todas)
    return inv(L, grado) == m

def imagen(ternas, pm):
    return frozenset(tuple(sorted(pm[x] for x in t)) for t in ternas)

ID = list(range(9))
TAU = list(range(9)); TAU[6], TAU[7] = 7, 6
CIC = list(range(9)); CIC[6], CIC[7], CIC[8] = 7, 8, 6
cont = {"N": [0, 0], "F2": [0, 0], "F3": [0, 0]}  # [sin filtro, con filtro]
muestra = []
rng = random.Random(7)

def rec(i, usados, act):
    s = frozenset(act); f = pasa_filtro(list(act))
    cont["N"][0] += 1; cont["N"][1] += f
    if imagen(act, TAU) == s: cont["F2"][0] += 1; cont["F2"][1] += f
    if imagen(act, CIC) == s: cont["F3"][0] += 1; cont["F3"][1] += f
    if rng.random() < 2e-4: muestra.append(list(act))
    for j in range(i, len(cand)):
        if cmask[j] & usados: continue
        act.append(cand[j]); rec(j + 1, usados | cmask[j], act); act.pop()

t0 = time.time(); rec(0, Lmask, [])
for k in (0, 1):
    N, F2, F3 = cont["N"][k], cont["F2"][k], cont["F3"][k]
    tot = N + 3 * F2 + 2 * F3; assert tot % 6 == 0
    print(("sin filtro" if k == 0 else "con filtro"), ": etiquetadas con L ordenado", N, "| L sin orden (Burnside)", tot // 6)
# invariancia del filtro por permutaciones de R = {0..5}
malos = 0
for act in muestra:
    for _ in range(20):
        pm = list(range(6)); rng.shuffle(pm); pm += [6, 7, 8]
        if pasa_filtro([tuple(sorted(pm[x] for x in t)) for t in act]) != pasa_filtro(act): malos += 1
print("muestra para invariancia del filtro:", len(muestra), "configuraciones x 20 permutaciones; diferencias:", malos)
print("tiempo %.0f s" % (time.time() - t0))
