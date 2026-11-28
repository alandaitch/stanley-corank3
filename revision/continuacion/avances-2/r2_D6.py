# Ataque al Teorema D6 corregido. Código propio.
import random, sys, time
from collections import Counter
from r2_nucleo import *
from r2_insercion import *

def U_(G): return [p for p in G.pts if G.w[p] == 1]
def D_(G): return [p for p in G.pts if G.w[p] == 2]

def pesadas_con_dobles(G, thr=6):
    return [L for L in G.lines if G.mass(L) >= thr and any(G.w[p] == 2 for p in L)]

def hip_masa(G, thr=6):
    return all(sum(1 for L in G.thru(d) if G.mass(L) >= thr) <= 1 for d in D_(G))

def arranques(G, thr=6):
    Us = set(U_(G))
    H = pesadas_con_dobles(G, thr)
    out = []
    if H:
        top = max(G.mass(L) for L in H)
        for L in H:
            if G.mass(L) != top: continue
            for p in L:
                if G.w[p] == 2 and all(len(M & Us) <= 2 for M in G.thru(p) if M != L):
                    out.append((p, L))
    else:
        for p in D_(G):
            Ms = G.thru(p)
            best = max(len(M & Us) for M in Ms)
            for L in Ms:
                if len(L & Us) == best and all(len(M & Us) <= 2 for M in Ms if M != L):
                    out.append((p, L))
    return out

def orden_D6(G, p0, L0, rng, thr=6):
    orden = [p0]
    r = [p for p in L0 if G.w[p] == 2 and p != p0]; rng.shuffle(r); orden += r
    H = [L for L in pesadas_con_dobles(G, thr) if L != L0]
    rng.shuffle(H); H.sort(key=lambda L: -G.mass(L))
    for L in H:
        r = [p for p in L if G.w[p] == 2 and p not in orden]; rng.shuffle(r); orden += r
    r = [p for p in D_(G) if p not in orden]; rng.shuffle(r); orden += r
    return orden

def receta(G, p0, L0, rng, thr=6):
    U = U_(G)
    I0 = gamma_simple(G.restrict(U))
    if I0 is None:
        return False, "base D' falló", None
    orden = orden_D6(G, p0, L0, rng, thr)
    G1 = frozenset(L0 & set(U))
    I, mot, reg = insertar(G, I0, U, orden, rng, desig1=G1 if G1 else None)
    if I is None:
        return False, mot, reg
    ok, why = verificar(I, hvec(G))
    if any(c != "ok" for c in reg):
        why += " con condiciones %s" % [c for c in reg if c != "ok"]
    return ok, why, reg

def generar(rng, n_inst):
    for _ in range(n_inst):
        q = rng.choice((3, 5, 7))
        P, Ls = pg(q)
        modo = rng.random()
        sub = rng.sample(P, rng.randint(7, min(len(P), 24)))
        w = {p: 1 for p in sub}
        if modo < 0.35:
            # una recta con al menos tres dobles; a veces sin unidades (G1 vacío)
            L = rng.choice(Ls)
            ptsL = sorted(L)
            Dd = rng.sample(ptsL, rng.randint(3, len(ptsL)))
            for p in Dd:
                if p not in w: sub.append(p)
                w[p] = 2
            if rng.random() < 0.6:
                for p in ptsL:
                    if w.get(p) == 1:
                        sub.remove(p); del w[p]
        for p in rng.sample(sub, rng.randint(1, max(1, len(sub) // 4))):
            w[p] = 2
        yield Geo(sub, Ls, w)

def main(n_inst, semilla=5):
    rng = random.Random(semilla)
    st = Counter(); ej = []
    t0 = time.time()
    for G in generar(rng, n_inst):
        U = U_(G)
        if not G.rank3() or not G.rank3(U) or not D_(G):
            continue
        st_ = arranques(G)
        if hip_masa(G):
            if not st_:
                st["hipótesis de masa sin arranque"] += 1
                # (N) arranque débil: doble de la recta pesada máxima, sin la condición de dos unidades
                H = pesadas_con_dobles(G)
                if H:
                    L = max(H, key=lambda L: G.mass(L))
                    p = next(x for x in L if G.w[x] == 2)
                    ok, why, reg = receta(G, p, L, rng)
                    st["N arranque débil: casos"] += 1
                    st["N arranque débil: receta correcta"] += (ok and "condiciones" not in why)
                continue
            for (p0, L0) in rng.sample(st_, min(3, len(st_))):
                ok, why, reg = receta(G, p0, L0, rng)
                st["ideales"] += 1
                if not (L0 & set(U)): st["ideales con G1 vacío"] += 1
                if pesadas_con_dobles(G): st["ideales con rectas pesadas"] += 1
                if any(G.mass(L) == 6 for L in G.lines if any(G.w[x] == 2 for x in L)): st["ideales con recta de masa 6 con doble"] += 1
                if any(G.mass(L) == 5 and sum(G.w[x] == 2 for x in L) == 1 and len(L) == 4 for L in G.lines): st["ideales con recta {doble,3 unidades}"] += 1
                if ok and why == "ok":
                    st["ideales ok"] += 1
                else:
                    st["FALLA"] += 1; ej.append((sorted(G.pts), G.w, p0, sorted(L0), why))
        else:
            st["N dos rectas pesadas por un doble: casos"] += 1
            H = pesadas_con_dobles(G)
            L = max(H, key=lambda L: G.mass(L)); p = next(x for x in L if G.w[x] == 2)
            ok, why, reg = receta(G, p, L, rng)
            st["N dos rectas pesadas por un doble: receta correcta"] += (ok and "condiciones" not in why)
    for k in sorted(st):
        print(k, st[k])
    for e in ej[:5]:
        print("FALLA", e)
    print("%.0fs" % (time.time() - t0))

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
