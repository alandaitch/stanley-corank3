# Validacion: arma la pila (P1) de recta fija que da el proceso de particulas y la controla con el verificador de otra IA.
# R en posicion general, todos los puntos de R con el mismo peso w, salvo el primero de sigma (peso cualquiera). Pesos de L al azar.
# Control: Lema 4 en cada transicion (check_1axis) y, con masa chica, el ideal completo contra h (full_check_1axis).
# Uso: python3 validar_homogeneo.py SEMILLA CANT [negativo]
import sys, os, random, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-04", "w2-fichas"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen
from gp5_4_ag_lib import check_1axis, full_check_1axis
from recta_fija import tablas
from particulas import patron_al_azar, orden_de_lugares
def instancia(rng, k):
    bloques = patron_al_azar(k, rng, rng.choice([0.5, 0.8, 0.95]), rng.choice([2, 3, 3]))
    alojado = [len(b) >= 2 or rng.random() < 0.6 for b in bloques]
    posiciones = [b for b, al in zip(bloques, alojado) if al]; libres = rng.randint(0, 2)
    if len(posiciones) + libres < 2: libres = 2 - len(posiciones)          # L tiene que ser una recta: al menos 2 puntos
    g = GeoGen(k, posiciones, libres)
    lugar = {}; j = 0
    for i, (b, al) in enumerate(zip(bloques, alojado)):
        if al: lugar[i] = "u%d" % j; j += 1
        else: lugar[i] = ("v",) + tuple(sorted(("r%d" % b[0][0], "r%d" % b[0][1])))
    return bloques, g, lugar, libres
if __name__ == "__main__":
    seed, cant = int(sys.argv[1]), int(sys.argv[2]); neg = len(sys.argv) > 3
    rng = random.Random(seed); t0 = time.time(); ok4 = okfull = mal = hechas = 0
    while hechas < cant:
        k = rng.choice([4, 5, 5, 6, 6, 7]); bloques, g, lugar, libres = instancia(rng, k)
        primero = rng.randrange(k); om = None
        for _ in range(4000):
            resto = [v for v in range(k) if v != primero]; rng.shuffle(resto); sigma = [primero] + resto
            om = orden_de_lugares(k, bloques, sigma)
            if om is not None: break
        if om is None: print("sin orden hallado", bloques, primero, flush=True); continue
        hechas += 1
        w = rng.randint(1, 5); a = {"r%d" % v: w for v in range(k)}; a["r%d" % primero] = rng.randint(1, 9)
        grande = rng.random() < 0.3
        for u in g.L: a[u] = rng.randint(1, 60 if grande else 9)
        omega = [lugar[i] for i in om]
        for f in range(libres): omega.insert(rng.randint(0, len(omega)), "f%d" % f)
        if neg:
            if rng.random() < 0.5:
                x = rng.choice([v for v in range(k) if v != primero]); a["r%d" % x] += rng.choice([1, 2, 3])   # rompe la igualdad de pesos
            else: rng.shuffle(omega)                                                                        # orden omega al azar
        rango = {x: i for i, x in enumerate(omega)}; nombres = ["r%d" % v for v in sigma]
        tb = tablas(g, a, nombres)
        etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(nombres, tb)]
        ok, msg = check_1axis(g, a, etapas)
        if ok and sum(a.values()) <= 110:
            ok, msg = full_check_1axis(g, a, etapas)
            if ok: okfull += 1
        if ok: ok4 += 1
        else:
            mal += 1
            if not neg: print("FALLA", bloques, sigma, omega, a, msg, flush=True)
    print("%s: %d instancias; pasan el Lema 4: %d; ideales completos controlados: %d; fallas: %d (%.0f s)" % ("control negativo" if neg else "validacion", cant, ok4, okfull, mal, time.time() - t0), flush=True)
