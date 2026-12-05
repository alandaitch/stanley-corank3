# Experimento: m fusiones de dos rectas sobre conjuntos de puntos disjuntos (k = 4m puntos).
# Pregunta: hay fila insertable (F) y (NA) en la camara de un orden de pesos al azar?
import random, sys, time, itertools
from insertable_dfs import fila_dfs
from insertable import posiciones
m = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(7)
k = 4 * m
fus = [((4 * i, 4 * i + 1), (4 * i + 2, 4 * i + 3)) for i in range(m)]
posidx, nh, lista = posiciones(k, fus)
ok = 0; sin = 0; lim = 0; t0 = time.time(); primeros = {}
for it in range(N):
    orden = list(range(k)); rng.shuffle(orden)
    hallada = None; hubo = False
    for r1 in orden:
        sg = [r1] + [x for x in orden if x != r1]
        om = fila_dfs(k, posidx, nh, sg, True, limite=200000)
        if om == "limite": hubo = True; continue
        if om is not None: hallada = r1; break
    if hallada is not None:
        ok += 1
        # que lugar ocupa r_1 en el orden, y si es pareja del mas pesado de su cuadrupla
        q = hallada // 4; cuad = [x for x in orden if x // 4 == q]
        pareja = hallada ^ 1
        primeros[(orden.index(hallada) == 0, cuad[0] == pareja)] = primeros.get((orden.index(hallada) == 0, cuad[0] == pareja), 0) + 1
    elif hubo: lim += 1
    else: sin += 1
print("m %d k %d posiciones %d: ordenes %d con fila %d sin fila %d por limite %d (%.0f s)" % (m, k, nh, N, ok, sin, lim, time.time() - t0))
print("   r_1 hallado: (es el mas pesado de todos, su pareja es la mas pesada de su cuadrupla) ->", primeros)
