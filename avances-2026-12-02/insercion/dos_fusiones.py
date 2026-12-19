# Experimento: nucleos con dos fusiones (todos los puntos del nucleo estan en alguna recta fusionada)
# mas m puntos privados insertados con el Lema de insercion en su rango de peso.
# Pregunta: alcanza con resolver el nucleo e insertar?
import itertools, random, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento-z3"))
from fichas import solve_tokens
from insercion import chequear_F, insertar

def nucleos():
    """Clases de pares de fusiones {ab|cd}, {ef|gh} con las cuatro rectas distintas, salvo isomorfismo."""
    vistos = {}
    pts = range(8)
    pares = list(itertools.combinations(pts, 2))
    fus = [(x, y) for x, y in itertools.combinations(pares, 2) if not set(x) & set(y)]
    for f1, f2 in itertools.combinations(fus, 2):
        lineas = [f1[0], f1[1], f2[0], f2[1]]
        if len(set(lineas)) < 4: continue
        usados = sorted(set(p for l in lineas for p in l))
        k0 = len(usados)
        if usados != list(range(k0)): continue
        best = None
        for pm in itertools.permutations(range(k0)):
            c = tuple(sorted(tuple(sorted(tuple(sorted(pm[x] for x in l)) for l in f)) for f in (f1, f2)))
            if best is None or c < best: best = c
        vistos[best] = k0
    return sorted(vistos.items(), key=lambda z: (z[1], z[0]))

def config(k0, fusiones, m):
    """Posiciones de la configuracion con k0 + m puntos: anfitriones propios salvo las fusiones."""
    k = k0 + m
    pos = {frozenset(p): ("h",) + p for p in itertools.combinations(range(k), 2)}
    for f in fusiones:
        pos[frozenset(f[1])] = pos[frozenset(f[0])]
    return k, pos

def resolver_nucleo(k0, pos, a, todas=False):
    """Soluciones (sigma, omega) del nucleo de la forma (r_1; resto decreciente)."""
    rl = [frozenset(p) for p in itertools.combinations(range(k0), 2)]
    ids = sorted(set(pos[l] for l in rl))
    host = [ids.index(pos[l]) for l in rl]
    sols = []
    orden = lambda x: (-a[x], x)
    for r1 in range(k0):
        sg = [r1] + sorted([x for x in range(k0) if x != r1], key=orden)
        r = solve_tokens(k0, rl, host, len(ids), a[:k0], sigmas=[sg])
        if r is not None:
            sols.append((list(r[0]), [ids[i] for i in r[1]]))
            if not todas: break
    return sols

def probar(k0, fusiones, m, a):
    k, pos = config(k0, fusiones, m)
    orden = lambda x: (-a[x], x)
    sols = resolver_nucleo(k0, pos, a, todas=True)
    if not sols: return "sin_nucleo"
    for sigma, omega in sols:
        sg, om = list(sigma), list(omega)
        for e in sorted(range(k0, k), key=orden):
            j = 1
            while j < len(sg) and orden(sg[j]) < orden(e): j += 1
            sg, om = insertar(sg, om, pos, e, j)
        if chequear_F(sg, om, pos, a) is None: return "ok"
    return "falla_insercion"

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    for fus, k0 in nucleos():
        if k0 > 7: 
            print("nucleo", fus, "k0", k0, ": (sin resolver aqui: 8 puntos)"); continue
        st = {}
        ej = None
        for it in range(N):
            m = rng.randint(1, 4)
            modo = rng.randint(0, 2)
            k = k0 + m
            if modo == 0: a = [rng.randint(1, 6) for _ in range(k)]
            elif modo == 1: a = [rng.randint(1, 100) for _ in range(k)]
            else: a = [2 ** rng.randint(0, 10) + rng.randint(0, 1) for _ in range(k)]
            r = probar(k0, fus, m, a)
            st[r] = st.get(r, 0) + 1
            if r != "ok" and ej is None: ej = (m, a)
        print("nucleo", fus, "k0", k0, st, ("ejemplo %s" % (ej,)) if ej else ""); sys.stdout.flush()
