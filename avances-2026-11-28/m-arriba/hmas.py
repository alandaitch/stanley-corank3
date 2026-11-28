# Corolario H.2: unidades exteriores genéricas.
# Pisos finos reales abajo (una contracción por unidad exterior). Pila gruesa de haz arriba.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from haz import pila_haz
from collections import Counter

def borrar(G, z):
    pts = [p for p in G.pts if p != z]
    return Geo(pts, [L - {z} for L in G.lines if len(L - {z}) >= 2], {p: G.w[p] for p in pts})

def orden_generico(G, L0):
    """Busca un orden z_1..z_r de las unidades exteriores: masas <= 3 por z_i (i<r) y <= 4 por z_r."""
    Ue = [p for p in G.pts if G.w[p] == 1 and p not in L0]
    orden = []; H = G
    while Ue:
        tope = 4 if len(Ue) == 1 else 3
        z = next((z for z in Ue if all(H.wl(L) <= tope for L in H.lines if z in L)), None)
        if z is None: return None
        orden.append(z); Ue.remove(z); H = borrar(H, z)
    return orden

def pila_Hmas(G, L0):
    orden = orden_generico(G, L0)
    if orden is None: return None, "sin orden generico"
    pisos = []; H = G
    for z in orden:
        comp = sorted((H.wl(L) - 1 for L in H.lines if z in L), reverse=True)
        pisos.append((1, comp)); H = borrar(H, z)
    L0h = [L for L in H.lines if L == L0][0]
    arriba, why = pila_haz(H, L0h)
    if arriba is None: return None, why
    return pisos + arriba, "ok"

if __name__ == "__main__":
    seed, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); st = Counter(); c0 = 0
    out = open("control_Hmas_%d.log" % seed, "w")
    while c0 < N:
        q = rng.choice([5, 7, 7, 11]); P, lines = pg_lines(q)
        L0 = lines[rng.randrange(len(lines))]
        resto = [i for i in range(len(P)) if i not in L0]
        a = rng.sample(L0, rng.randint(3, len(L0))); nu = rng.randint(0, 2)
        X = rng.sample(resto, rng.randint(3, 16))
        pts = a + X; U = a[:nu]
        base = restrict(pts, lines)
        r = rng.randint(1, 3); Z = [-1 - i for i in range(r)]   # unidades exteriores libres
        allpts = pts + Z
        L = [list(x) for x in base] + [[z, p] for z in Z for p in pts] + [[Z[i], Z[j]] for i in range(r) for j in range(i)]
        # a veces la última unidad exterior queda en una recta {z, doble, unidad de L0}
        w = {p: 2 for p in pts}; w.update({p: 1 for p in U}); w.update({z: 1 for z in Z})
        if U and rng.random() < 0.5:
            z, d, u = Z[0], rng.choice(X), U[0]
            if not any(d in x and u in x for x in base if len(x) > 2):
                L = [x for x in L if not ({z, d} == set(x) or {z, u} == set(x) or {d, u} == set(x))] + [[z, d, u]]
        try: G = Geo(allpts, L, w)
        except AssertionError: continue
        L0g = [x for x in G.lines if set(a) <= x][0]
        pisos, why = pila_Hmas(G, L0g)
        c0 += 1; st["instancias"] += 1
        if pisos is None:
            st["sin pila: " + why[:25]] += 1; continue
        ok, msg = check_ideal(stack_ideal(pisos), target_h(G))
        st["ok" if ok else "mal: " + msg[:20]] += 1
        st["patron %d finos" % r] += ok
        print(json.dumps({"n": G.n, "K": G.wl(L0g), "finos": r, "ok": ok, "patron": [t for t, _ in pisos]}), file=out, flush=True)
    print(json.dumps(st)); print(json.dumps(st), file=out)
