# Ataque al Teorema U4 y al corolario U4-bosque. Código propio.
import sys, random, time
from collections import Counter, deque
from r2_nucleo import *
from r2_insercion import *

def unidades(G): return [p for p in G.pts if G.w[p] == 1]
def dobles(G): return [p for p in G.pts if G.w[p] == 2]

def rectas_unidad_ok(G, lim=4):
    return all(G.mass(L) <= lim for L in G.lines if any(G.w[p] == 1 for p in L))

def pesadas(G, u, prev):
    """Rectas por u cuya traza en prev pesa tres."""
    S = set(prev)
    return sum(1 for L in G.thru(u) if sum(G.w[x] for x in (L - {u}) & S) == 3)

def orden_valido(G, orden, D):
    prev = list(D)
    for u in orden:
        if pesadas(G, u, prev) > 1:
            return False
        prev.append(u)
    return True

def orden_por_eliminacion(G, rng, primero=None):
    """Eliminación inversa al azar: quita una unidad con a lo sumo una recta de traza tres.
    Es completa porque quitar puntos sólo baja las trazas."""
    D = dobles(G)
    resto = [u for u in unidades(G) if u != primero]
    fin = []
    while resto:
        base = D + ([primero] if primero is not None else [])
        cand = [u for u in resto if pesadas(G, u, base + [v for v in resto if v != u]) <= 1]
        if not cand:
            return None
        u = rng.choice(cand)
        resto.remove(u)
        fin.append(u)
    orden = ([primero] if primero is not None else []) + fin[::-1]
    if primero is not None and pesadas(G, primero, D) > 1:
        return None
    return orden

def hip_U4(G):
    D = dobles(G)
    return len(D) >= 2 and G.rank3() and rectas_unidad_ok(G)

def hip_U(G):
    return all(sum(1 for L in G.thru(u) if G.mass(L) >= 4) <= 1 for u in unidades(G))

def receta_U4(G, orden, rng):
    D = dobles(G)
    h = hvec(G)
    if G.rank3(D):
        I0 = base_dilatada(G, D)
        if I0 is None:
            return False, "base D' falló"
        I, mot, reg = insertar(G, I0, D, orden, rng)
    else:
        x = orden[0]
        lineaD = next(L for L in G.lines if set(D) <= L)
        if x in lineaD:
            return False, "ápice en la recta de D"
        I0 = base_apice(G, D, x, rng)
        I, mot, reg = insertar(G, I0, D + [x], orden[1:], rng)
    if I is None:
        return False, mot
    ok, why = verificar(I, h)
    bad = [c for c in reg if c != "ok"]
    if bad:
        return ok, "condiciones %s con ideal %s" % (bad, why)
    return ok, why

# ---------------------------------------------------------------- generadores
def dobles_compatibles(pts, lines, rng, tmax):
    """Elige dobles uno a uno manteniendo masa <= 4 en las rectas con unidades."""
    w = {p: 1 for p in pts}
    orden = pts[:]; rng.shuffle(orden)
    for p in orden:
        if sum(1 for q in pts if w[q] == 2) >= tmax:
            break
        w[p] = 2
        G = Geo(pts, lines, w)
        if not rectas_unidad_ok(G):
            w[p] = 1
    return w

def instancias(rng, modo):
    if modo == "catalogo":
        for m in range(4, 9):
            for pts, lines in catalogo(m):
                for mask in range(1 << m):
                    w = {p: 2 if mask >> p & 1 else 1 for p in pts}
                    yield "cat%d" % m, pts, lines, w
    elif modo == "azar":
        for q in (3, 5, 7):
            P, Ls = pg(q)
            for _ in range({3: 400, 5: 300, 7: 150}[q]):
                sub = rng.sample(P, rng.randint(5, min(len(P), 22)))
                w = dobles_compatibles(sub, Ls, rng, rng.randint(2, 8))
                yield "pg%d" % q, sub, Ls, w
    elif modo == "colineal":
        for q in (3, 5, 7):
            P, Ls = pg(q)
            for _ in range(150):
                ell = rng.choice(Ls)
                t = rng.randint(2, q + 1)
                Dd = rng.sample(sorted(ell), t)
                fuera = [p for p in P if p not in ell]
                U = rng.sample(fuera, rng.randint(3, min(len(fuera), 16)))
                w = {p: 2 for p in Dd}; w.update({p: 1 for p in U})
                # quitar unidades que violan masa <= 4
                G = Geo(Dd + U, Ls, w)
                while not rectas_unidad_ok(G):
                    malas = [u for u in U if any(G.mass(L) > 4 for L in G.thru(u))]
                    U.remove(rng.choice(malas))
                    w = {p: 2 for p in Dd}; w.update({p: 1 for p in U})
                    G = Geo(Dd + U, Ls, w)
                yield "col%d" % q, Dd + U, Ls, w

def main(modo, intentos=2, semilla=1):
    rng = random.Random(semilla)
    st = Counter(); fallas = []
    t0 = time.time()
    for tag, pts, lines, w in instancias(rng, modo):
        G = Geo(pts, lines, w)
        if not hip_U4(G):
            continue
        st["con hipótesis de masa"] += 1
        D = dobles(G)
        col = not G.rank3(D)
        if col:
            lineaD = next(L for L in G.lines if set(D) <= L)
            fuera = [u for u in unidades(G) if u not in lineaD]
            assert len(fuera) == len(unidades(G)), "unidad en la recta de D"
        hechos = 0
        for it in range(intentos):
            prim = rng.choice(unidades(G)) if col else None
            orden = orden_por_eliminacion(G, rng, prim)
            if orden is None:
                continue
            assert orden_valido(G, orden, D)
            hechos += 1
            ok, why = receta_U4(G, orden, rng)
            st["ideales"] += 1
            if col: st["ideales base 3"] += 1
            if not hip_U(G): st["ideales fuera de U"] += 1
            if ok and why == "ok":
                st["ideales ok"] += 1
            else:
                st["FALLA"] += 1
                fallas.append((tag, sorted(G.pts), {p: G.w[p] for p in G.pts}, orden, why))
        if hechos == 0:
            st["sin orden válido"] += 1
    print(modo, dict(st), "%.0fs" % (time.time() - t0))
    for f in fallas[:5]:
        print("  FALLA", f)

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2)
