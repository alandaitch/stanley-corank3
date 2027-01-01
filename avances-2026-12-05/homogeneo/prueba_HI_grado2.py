# Pregunta: si cada punto esta en a lo sumo 2 pares fusionados, sirve todo orden sigma?
# (Con a lo sumo 1, es el Corolario D1 de RESULTADO.md.)
# Patrones al azar con "grado fusionado" <= G; para K <= 8 prueba todos los ordenes; para K > 8, ORD ordenes al azar.
# Uso: python3 prueba_HI_grado2.py K G CANT ORD SEMILLA
import sys, random, itertools, time
from particulas import tipos, secuenciable

def patron(k, G, rng):
    """Arma un patron sumando pares a lugares compatibles, sin pasar el grado fusionado G. Intenta llegar a grado G."""
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares); bl = []
    fd = [0] * k
    for e in pares:
        cand = []
        for b in bl:
            if any(set(e) & set(f) for f in b): continue
            nuevos = list(e) + (list(b[0]) if len(b) == 1 else [])   # si b tenia un par solo, ese par pasa a fusionado
            if all(fd[x] + nuevos.count(x) <= G for x in set(nuevos)): cand.append(b)
        if cand and rng.random() < 0.95:
            b = rng.choice(cand)
            if len(b) == 1:
                for x in b[0]: fd[x] += 1
            b.append(e)
            for x in e: fd[x] += 1
        else: bl.append([e])
    return bl, fd

if __name__ == "__main__":
    k, G, cant, nord, sem = map(int, sys.argv[1:6]); rng = random.Random(sem); t0 = time.time()
    peor = None; malos = 0
    for _ in range(cant):
        bl, fd = patron(k, G, rng); assert max(fd) <= G
        if k <= 8: ordenes = itertools.permutations(range(k)); tot = 1
        else:
            ordenes = []
            for _ in range(nord):
                s = list(range(k)); rng.shuffle(s); ordenes.append(s)
        n = v = 0; ejemplo = None
        for s in ordenes:
            n += 1
            if secuenciable(tipos(k, bl, s)) is not None: v += 1
            elif ejemplo is None: ejemplo = s
        if v < n:
            malos += 1
            if malos <= 3: print("ORDEN INVALIDO: patron %s, sigma %s, grados fusionados %s" % (bl, list(ejemplo), fd), flush=True)
        f = v / n
        if peor is None or f < peor: peor = f
    print("k = %d, grado fusionado <= %d: %d patrones; con algun sigma invalido %d; peor fraccion de sigma validos %.4f (%.0f s)" % (k, G, cant, malos, peor, time.time() - t0), flush=True)
