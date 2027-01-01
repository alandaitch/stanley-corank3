# Paralelogramo {01|23},{02|13} mas m puntos privados.
# Nucleo ampliado: los 4 puntos fusionados mas c puntos privados elegidos; el resto entra por insercion.
import itertools, random, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento-z3"))
from fichas import solve_tokens
from insercion import chequear_F, insertar
from dos_fusiones import config

FUS = (((0, 1), (2, 3)), ((0, 2), (1, 3)))

def resolver(puntos, pos, a):
    """Soluciones de forma (r_1; resto decreciente) para la subconfiguracion sobre 'puntos'."""
    n = len(puntos)
    rl = [frozenset(p) for p in itertools.combinations(range(n), 2)]
    real = lambda l: frozenset(puntos[x] for x in l)
    ids = sorted(set(pos[real(l)] for l in rl))
    host = [ids.index(pos[real(l)]) for l in rl]
    w = [a[p] for p in puntos]
    orden = lambda x: (-w[x], puntos[x])
    sols = []
    for r1 in range(n):
        sg = [r1] + sorted([x for x in range(n) if x != r1], key=orden)
        r = solve_tokens(n, rl, host, len(ids), w, sigmas=[sg])
        if r is not None:
            sols.append(([puntos[x] for x in r[0]], [ids[i] for i in r[1]]))
    return sols

def probar(m, a, c):
    k, pos = config(4, FUS, m)
    orden = lambda x: (-a[x], x)
    priv = sorted(range(4, k), key=orden)
    nuc = [0, 1, 2, 3] + priv[:c]
    resto = priv[c:]
    sols = resolver(nuc, pos, a)
    if not sols: return "sin_nucleo"
    for sigma, omega in sols:
        sg, om = list(sigma), list(omega)
        ok = True
        for e in resto:
            j = 1
            while j < len(sg) and orden(sg[j]) < orden(e): j += 1
            sg, om = insertar(sg, om, pos, e, j)
        if chequear_F(sg, om, pos, a) is None: return "ok"
    return "falla"

if __name__ == "__main__":
    rng = random.Random(3)
    for c in (0, 1, 2):
        st = {}; ej = None
        for it in range(400):
            m = rng.randint(max(1, c), 5)
            k = 4 + m
            modo = rng.randint(0, 3)
            if modo == 0: a = [rng.randint(1, 6) for _ in range(k)]
            elif modo == 1: a = [rng.randint(1, 100) for _ in range(k)]
            elif modo == 2: a = [2 ** rng.randint(0, 10) + rng.randint(0, 1) for _ in range(k)]
            else: a = [rng.randint(1, 3) for _ in range(4)] + [rng.randint(3, 9) for _ in range(m)]
            r = probar(m, a, c)
            st[r] = st.get(r, 0) + 1
            if r != "ok" and ej is None: ej = (m, a)
        print("nucleo ampliado con", c, "privados (los mas pesados):", st, ("ejemplo %s" % (ej,)) if ej else ""); sys.stdout.flush()
