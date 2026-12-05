# Prediccion: en gp5 4, si (F) no tiene solucion para los pesos de R y los puntos de L son muy pesados y genericos,
# no hay pila (P1) en 1 eje. Usa el buscador exacto de otra IA (gp5_4_ag_buscar.py) como arbitro.
# Uso: python3 prueba_necesidad.py SEMILLA CANTIDAD MAXPESO
import itertools, random, sys, os, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import w2fichas as W
from gp5_4_ag_lib import Geo
from gp5_4_ag_buscar import search

K, FUS = W.CLASES["gp5_4"]
POSIDX, NH, LISTA, TIPO = W.estructura(K, FUS, ())

def F_numerico(a):
    """Devuelve (sigma, omega) con (F) para los pesos a, o None. Busqueda exhaustiva en sigma y en omega."""
    B, levels = W.bits(NH)
    P = lambda x, y: POSIDX[(min(x, y), max(x, y))]
    a = np.array(a, dtype=np.int64)
    for sg in itertools.permutations(range(K)):
        good = np.ones(1 << NH, dtype=bool)
        for s in range(K - 1):
            d = np.zeros(NH, dtype=np.int64)
            for t in range(s + 1, K): d[P(sg[s], sg[t])] += a[sg[t]]
            for t in range(s + 2, K): d[P(sg[s + 1], sg[t])] -= a[sg[t]]
            D = B @ d
            good &= (D >= 0) & (D <= a[sg[s + 1]])
        om = W.dp(NH, good, [0] * NH)
        if om is not None: return sg, om
    return None

if __name__ == "__main__":
    seed, cnt, mx = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    nombres = ["r1", "r2", "r3", "r4", "e"]        # indices 0..3 del cuadrangulo, 4 = e
    # fusiones de w2fichas: 01|23 -> A, 02|13 -> B, 03|12 -> C. En gp5_4_ag_lib: A = 12|34, B = 13|24, C = 14|23. Coinciden.
    sinF = conF = 0; t0 = time.time(); res = {"sinF_sin_pila": 0, "sinF_con_pila": 0, "conF_con_pila": 0, "conF_sin_pila": 0}
    ejemplos = []
    while sinF < cnt:
        a = [rng.randint(1, mx) for _ in range(K)]
        f = F_numerico(a)
        if f is not None and conF >= cnt: continue
        gen = [1000 * mx + rng.randint(0, 50) * 7, 2100 * mx + rng.randint(0, 50) * 11, 4300 * mx + rng.randint(0, 50) * 13,
               8700 * mx + rng.randint(0, 50) * 17, 17900 * mx + rng.randint(0, 50) * 19, 35300 * mx + rng.randint(0, 50) * 23, 71100 * mx + rng.randint(0, 50) * 29]
        rng.shuffle(gen)
        modo = rng.choice(["solo_ABC", "todos"])
        pres = {"A", "B", "C"} | ({"h1", "h2", "h3", "h4"} if modo == "todos" else set())
        g = Geo(pres, 0)
        w = dict(zip(nombres, a))
        for x, v in zip(["A", "B", "C", "h1", "h2", "h3", "h4"], gen):
            if x in pres: w[x] = v
        r = search(g, w)
        clave = ("sinF" if f is None else "conF") + ("_con_pila" if r else "_sin_pila")
        res[clave] += 1
        if f is None: sinF += 1
        else: conF += 1
        if clave in ("sinF_con_pila", "conF_sin_pila") and len(ejemplos) < 5: ejemplos.append((clave, modo, w, r[0][0] if r else None))
        if clave == "sinF_sin_pila" and res[clave] <= 3: print("  ejemplo sin (F) y sin pila (P1):", modo, w, flush=True)
    print("instancias:", res, " (%.0f s)" % (time.time() - t0))
    for e in ejemplos: print("  CONTRA la prediccion:", e)
