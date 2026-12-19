# Reglas para elegir sigma: en que patrones existe un sigma que cumple
#   TP  (Teorema TP de recta-liviana/regla_INFORME.md §5.1: pares de un lugar incomparables y sin ciclos),
#   U1  (a lo sumo un tramo fusionado termina en cada sitio; prueba_HI2_INFORME.md §3),
#   U1+ (finales corribles a puntos distintos).
# Cada sigma que cumple una regla se controla con la busqueda completa (particulas.py).
# Uso: python3 prueba_HI2_reglas.py reps6 | k7 CANT SEMILLA | fact8 CANT SEMILLA | azar K CANT SEMILLA PF MB
import sys, random, time, json, itertools, os
from prueba_HI2_lib import *
from prueba_HI2_u1 import cumple_U1, cumple_U1mas

def cumple_TP(k, bloques, sigma):
    pos = {v: i + 1 for i, v in enumerate(sigma)}
    pares = []  # (t, g, lugar)
    for u, b in enumerate(bloques):
        for x, y in b:
            s, t = sorted((pos[x], pos[y])); pares.append((t, t - s, u))
    # TP1
    for u, b in enumerate(bloques):
        P = [(t, g) for (t, g, w) in pares if w == u]
        for (t1, g1), (t2, g2) in itertools.combinations(P, 2):
            if (t2 <= t1 and g2 <= g1) or (t1 <= t2 and g1 <= g2): return False
    # TP2: u < v si algun par p de u va antes que algun par q de v: p ⊏ q  sii  t_q <= t_p y g_q <= g_p
    m = len(bloques); ady = [set() for _ in range(m)]
    for (tp, gp, u) in pares:
        for (tq, gq, v) in pares:
            if u != v and tq <= tp and gq <= gp: ady[u].add(v)
    color = [0] * m
    def ciclo(u):
        color[u] = 1
        for v in ady[u]:
            if color[v] == 1: return True
            if color[v] == 0 and ciclo(v): return True
        color[u] = 2; return False
    return not any(color[u] == 0 and ciclo(u) for u in range(m))

def medir(k, bloques, sigmas):
    r = {"TP": None, "U1": None, "U1+": None}
    for sigma in sigmas:
        Ss = fusionados(k, bloques, sigma)
        if r["U1"] is None and cumple_U1(k, Ss): r["U1"] = sigma
        if r["U1+"] is None and cumple_U1mas(k, Ss): r["U1+"] = sigma
        if r["TP"] is None and cumple_TP(k, bloques, sigma): r["TP"] = sigma
        if all(v is not None for v in r.values()): break
    for nombre, sigma in r.items():
        if sigma is not None: assert completo(k, bloques, sigma), (nombre, bloques, sigma)
    return {n: (v is not None) for n, v in r.items()}

if __name__ == "__main__":
    modo = sys.argv[1]; t0 = time.time(); cuenta = {"TP": 0, "U1": 0, "U1+": 0, "alguna": 0}; tot = 0
    if modo == "reps6":
        reps = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reps6.json")))
        fuente = ((6, [[tuple(e) for e in b] for b in r]) for r in reps); todos = True
    elif modo == "k7":
        cant, sem = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(sem)
        fuente = ((7, patron_libre(7, rng, rng.choice([0.5, 0.8, 0.95]), rng.choice([2, 3]))) for _ in range(cant)); todos = True
    elif modo == "fact8":
        from factorizaciones import al_azar
        cant, sem = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(sem)
        fuente = ((8, [sorted(m) for m in al_azar(8, rng)]) for _ in range(cant)); todos = True
    else:
        k, cant, sem = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); pf, mb = float(sys.argv[5]), int(sys.argv[6])
        rng = random.Random(sem); fuente = ((k, patron_libre(k, rng, pf, mb)) for _ in range(cant)); todos = False
    for k, bl in fuente:
        tot += 1
        if todos: sigmas = itertools.permutations(range(k))
        else: sigmas = [rng.sample(range(k), k) for _ in range(20000)]
        r = medir(k, bl, sigmas)
        for n in ("TP", "U1", "U1+"): cuenta[n] += r[n]
        cuenta["alguna"] += any(r.values())
    print("%s %s: patrones %d; con algun sigma que cumple: %s%s (%.0f s)" % (modo, " ".join(sys.argv[2:]), tot, cuenta,
          "" if modo in ("reps6", "k7", "fact8") else " [20.000 sigma al azar por patron]", time.time() - t0), flush=True)
