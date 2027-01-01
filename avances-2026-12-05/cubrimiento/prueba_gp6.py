# Prueba de escala: algunas configuraciones con 6 puntos en posicion general fuera de L.
#   hiperovalo: los 15 lados de K_6 repartidos en 5 emparejamientos perfectos; cada uno comparte anfitrion (5 puntos en L, cada uno en 3 rectas).
#   simples: las 15 rectas con anfitrion propio (15 puntos en L).
#   mixta: 2 anfitriones triples, 3 dobles y 3 simples.
# Uso: python3 prueba_gp6.py NOMBRE ORDEN [TOPE]
import sys, os, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C
F1 = [[(0, 1), (2, 3), (4, 5)], [(0, 2), (1, 4), (3, 5)], [(0, 3), (1, 5), (2, 4)], [(0, 4), (1, 3), (2, 5)], [(0, 5), (1, 2), (3, 4)]]
CONF = {
    "hiperovalo": F1,
    "simples": [[l] for l in itertools.combinations(range(6), 2)],
    "mixta": [F1[0], F1[1], [(0, 3), (1, 5)], [(0, 4), (1, 3)], [(0, 5), (1, 2)], [(2, 4)], [(2, 5)], [(3, 4)]],
}
if __name__ == "__main__":
    nombre, orden = sys.argv[1], sys.argv[2]; tope = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    for grupo in CONF[nombre]:
        for l1, l2 in itertools.combinations(grupo, 2): assert not set(l1) & set(l2)
    t0 = time.time()
    ok, cons = C.cubrir_config(6, [], CONF[nombre], 0, orden, tope, log=lambda s: print(s, flush=True), nombre="gp6_" + nombre)

def camaras_de(conf, k=6):
    """Una camara por orbita del estabilizador de la configuracion."""
    fl = lambda l, pm: tuple(sorted(pm[x] for x in l))
    norm = lambda c, pm: tuple(sorted(tuple(sorted(fl(l, pm) for l in g)) for g in c))
    base = norm(conf, tuple(range(k))); perms = list(itertools.permutations(range(k)))
    G = [pm for pm in perms if norm(conf, pm) == base]; vis = set(); reps = []
    for o in perms:
        if o in vis: continue
        reps.append(o)
        for gp in G: vis.add(tuple(gp[x] for x in o))
    return reps, len(G)
