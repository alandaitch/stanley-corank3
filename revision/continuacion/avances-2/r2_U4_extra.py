# U4: necesidad de las hipótesis y corolario U4-bosque. Código propio.
import random, sys, itertools
from collections import Counter, deque
from r2_nucleo import *
from r2_insercion import *
from r2_U4 import *

def gamma_grafo(G):
    U = set(unidades(G))
    E = []
    for L in G.lines:
        if G.mass(L) == 4 and len(L) == 3:
            d = [p for p in L if G.w[p] == 2]
            us = [p for p in L if p in U]
            if len(d) == 1 and len(us) == 2:
                E.append(tuple(sorted(us)))
    return E

def es_bosque(V, E):
    par = {v: v for v in V}
    def f(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    for a, b in E:
        ra, rb = f(a), f(b)
        if ra == rb:
            return False
        par[ra] = rb
    return True

def orden_bfs(V, E, rng, raiz=None):
    ady = {v: [] for v in V}
    for a, b in E:
        ady[a].append(b); ady[b].append(a)
    vis = set(); orden = []
    Vs = V[:]; rng.shuffle(Vs)
    if raiz is not None:
        Vs.remove(raiz); Vs.insert(0, raiz)
    for r in Vs:
        if r in vis: continue
        vis.add(r); dq = deque([r])
        while dq:
            v = dq.popleft(); orden.append(v)
            nb = ady[v][:]; rng.shuffle(nb)
            for x in nb:
                if x not in vis:
                    vis.add(x); dq.append(x)
    return orden

def orden_codicioso(G, rng):
    """Orden cualquiera que minimiza, paso a paso, las rectas de traza tres."""
    D = dobles(G); prev = list(D); resto = unidades(G); orden = []
    while resto:
        best = min(pesadas(G, u, prev) for u in resto)
        u = rng.choice([v for v in resto if pesadas(G, v, prev) == best])
        orden.append(u); prev.append(u); resto.remove(u)
    return orden

def generar(rng, n_inst):
    for _ in range(n_inst):
        q = rng.choice((3, 5, 7))
        P, Ls = pg(q)
        sub = rng.sample(P, rng.randint(6, min(len(P), 20)))
        w = {p: 1 for p in sub}
        for p in rng.sample(sub, rng.randint(2, max(2, len(sub) // 3))):
            w[p] = 2
        yield Geo(sub, Ls, w)

def main(n_inst=3000, semilla=3):
    rng = random.Random(semilla)
    st = Counter(); ej = {}
    # (N1) masa <= 4 sin orden válido
    for G in itertools.chain(generar(rng, n_inst), (Geo(*g) for g in [])):
        if not G.rank3() or len(dobles(G)) < 2 or not unidades(G):
            continue
        D = dobles(G); col = not G.rank3(D)
        if rectas_unidad_ok(G):
            prim = rng.choice(unidades(G)) if col else None
            if orden_por_eliminacion(G, rng, prim) is None:
                orden = orden_codicioso(G, rng)
                if col:
                    lineaD = next(L for L in G.lines if set(D) <= L)
                    if orden[0] in lineaD: continue
                ok, why = receta_U4(G, orden, rng)
                st["N1 sin orden válido: casos"] += 1
                st["N1 receta correcta"] += (ok and why == "ok")
                if not ok: ej.setdefault("N1", (sorted(G.pts), G.w, why))
        else:
            # (N2) alguna recta por una unidad pesa >= 5
            mx = max(G.mass(L) for L in G.lines if any(G.w[p] == 1 for p in L))
            if col:
                continue
            orden = orden_codicioso(G, rng)
            ok, why = receta_U4(G, orden, rng)
            k = "N2 masa máxima por unidad %s" % (">=6" if mx >= 6 else str(mx))
            st[k + ": casos"] += 1
            st[k + ": receta correcta"] += (ok and why == "ok")
    # corolario
    for G in generar(rng, n_inst):
        if not G.rank3() or len(dobles(G)) < 2 or not unidades(G) or not rectas_unidad_ok(G):
            continue
        if any(len(L) == 4 and all(G.w[p] == 1 for p in L) for L in G.lines):
            continue
        U = unidades(G); E = gamma_grafo(G)
        valido = any(orden_por_eliminacion(G, rng, None if G.rank3(dobles(G)) else rng.choice(U)) for _ in range(3))
        if not es_bosque(U, E):
            st["corolario: Gamma no es bosque"] += 1
            st["corolario: no bosque pero U4 aplica"] += bool(valido)
            continue
        st["corolario: bosques"] += 1
        orden = orden_bfs(U, E, rng)
        st["corolario: BFS cumple el orden de U4"] += orden_valido(G, orden, dobles(G))
        ok, why = receta_U4(G, orden, rng)
        st["corolario: ideal correcto"] += (ok and why == "ok")
        if not (ok and why == "ok"):
            ej.setdefault("COR", (sorted(G.pts), G.w, why))
    for k in sorted(st):
        print(k, st[k])
    for k, v in ej.items():
        print("ejemplo", k, v)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)
