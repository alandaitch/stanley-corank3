# Patrones mas densos: 1-factorizaciones de K_k (cada lugar aloja k/2 rectas). Todas las de K_8; muestras al azar de K_10 y K_12.
# Uso: python3 factorizaciones.py todas8 | python3 factorizaciones.py azar K CANT SEMILLA
import itertools, sys, random, time
from particulas import orden_de_lugares, control_F
def emparejamientos(vs):
    if not vs: yield []; return
    a = vs[0]
    for i in range(1, len(vs)):
        b = vs[i]; resto = vs[1:i] + vs[i + 1:]
        for m in emparejamientos(resto): yield [(a, b)] + m
def todas(k):
    """Todas las 1-factorizaciones etiquetadas de K_k: el factor de la arista (0, j) queda en el lugar j - 1."""
    PM = [frozenset(m) for m in emparejamientos(list(range(k)))]
    porArista = {j: [m for m in PM if (0, j) in m] for j in range(1, k)}
    def rec(j, usados, elegidos):
        if j == k: yield list(elegidos); return
        for m in porArista[j]:
            if not (m & usados):
                elegidos.append(m); yield from rec(j + 1, usados | m, elegidos); elegidos.pop()
    yield from rec(1, frozenset(), [])
def al_azar(k, rng):
    PM = [frozenset(m) for m in emparejamientos(list(range(k)))]
    porArista = {j: [m for m in PM if (0, j) in m] for j in range(1, k)}
    while True:
        usados = frozenset(); elegidos = []; ok = True
        for j in range(1, k):
            c = [m for m in porArista[j] if not (m & usados)]
            if not c: ok = False; break
            m = rng.choice(c); elegidos.append(m); usados |= m
        if ok: return elegidos
def probar(k, F, rng, tope=5000):
    bloques = [sorted(m) for m in F]
    for n in range(tope):
        sigma = list(range(k)); rng.shuffle(sigma)
        om = orden_de_lugares(k, bloques, sigma)
        if om is not None:
            assert control_F(k, bloques, sigma, om); return n + 1
    return None
if __name__ == "__main__":
    t0 = time.time(); rng = random.Random(5)
    if sys.argv[1] == "todas8":
        tot = sin = peor = suma = 0
        for F in todas(8):
            tot += 1; n = probar(8, F, rng)
            if n is None: sin += 1; print("SIN HALLAR:", [sorted(m) for m in F], flush=True)
            else: suma += n; peor = max(peor, n)
        print("1-factorizaciones etiquetadas de K_8: %d; sin orden hallado %d; ordenes probados: promedio %.1f, maximo %d (%.0f s)" % (tot, sin, suma / max(1, tot - sin), peor, time.time() - t0), flush=True)
    else:
        k, cant = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(int(sys.argv[4])); sin = peor = suma = 0
        for _ in range(cant):
            F = al_azar(k, rng); n = probar(k, F, rng, 20000)
            if n is None: sin += 1; print("SIN HALLAR en 20000 ordenes:", [sorted(m) for m in F], flush=True)
            else: suma += n; peor = max(peor, n)
        print("1-factorizaciones al azar de K_%d: %d; sin orden hallado %d; ordenes probados: promedio %.1f, maximo %d (%.0f s)" % (k, cant, sin, suma / max(1, cant - sin), peor, time.time() - t0), flush=True)
