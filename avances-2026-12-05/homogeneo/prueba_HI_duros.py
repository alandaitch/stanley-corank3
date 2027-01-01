# Busqueda local de patrones "duros" para la Conjetura HI.
# Objetivo: bajar la cantidad de ordenes sigma validos dentro de una muestra fija de ordenes al azar.
# Movidas: pasar un par a otro lugar compatible o a un lugar nuevo. Se acepta si no empeora (o con probabilidad chica).
# Cuando la muestra no tiene ningun orden valido, corre la busqueda completa de buscar_sigma.py.
# "NO EXISTE" seria un contraejemplo.
# Uso: python3 prueba_HI_duros.py K MUESTRA PASOS REINICIOS SEMILLA
import sys, random, time, itertools
from particulas import tipos, secuenciable, patron_al_azar, orden_de_lugares, control_F
from buscar_sigma import buscar

def cuenta(k, bloques, ordenes):
    return sum(secuenciable(tipos(k, bloques, s)) is not None for s in ordenes)

def mover(k, bloques, rng):
    bl = [list(b) for b in bloques]
    i = rng.randrange(len(bl)); e = bl[i].pop(rng.randrange(len(bl[i])))
    if not bl[i]: bl.pop(i)
    cand = [j for j, b in enumerate(bl) if all(not (set(e) & set(f)) for f in b)]
    if cand and rng.random() < 0.9: bl[rng.choice(cand)].append(e)
    else: bl.append([e])
    return bl

if __name__ == "__main__":
    k, M, pasos, reinicios, sem = map(int, sys.argv[1:6]); rng = random.Random(sem); t0 = time.time()
    ordenes = []
    for _ in range(M):
        s = list(range(k)); rng.shuffle(s); ordenes.append(s)
    mejor_global = None
    for r in range(reinicios):
        P = patron_al_azar(k, rng, 0.97, k // 2); c = cuenta(k, P, ordenes)
        for paso in range(pasos):
            Q = mover(k, P, rng); d = cuenta(k, Q, ordenes)
            if d <= c or rng.random() < 0.02: P, c = Q, d
            if c == 0: break
        sigma, nodos = buscar(k, P, rng, 3 * 10 ** 6)
        if sigma is not None:
            om = orden_de_lugares(k, P, sigma); assert om is not None and control_F(k, P, sigma, om)
            estado = "con orden valido (busqueda: %d nodos)" % nodos
        elif nodos > 3 * 10 ** 6: estado = "CORTADA por tope"
        else: estado = "NO EXISTE ORDEN: CONTRAEJEMPLO"; print("CONTRAEJEMPLO:", P, flush=True)
        # fraccion exacta de ordenes validos si k <= 9
        exacta = ""
        if k <= 8:
            tot = sum(secuenciable(tipos(k, P, s)) is not None for s in itertools.permutations(range(k)))
            exacta = "; validos exactos %d de %d" % (tot, len(list(itertools.permutations(range(k)))))
        print("reinicio %d: %d lugares, validos en la muestra %d de %d; %s%s" % (r, len(P), c, M, estado, exacta), flush=True)
        if mejor_global is None or c < mejor_global[0]: mejor_global = (c, P)
    print("k = %d: menor cantidad de validos en la muestra %d de %d; patron %s (%.0f s)" % (k, mejor_global[0], M, mejor_global[1], time.time() - t0), flush=True)
