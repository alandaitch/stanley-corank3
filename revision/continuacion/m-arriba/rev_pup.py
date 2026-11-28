# Revisión de la Conjetura P↑ y del Teorema P con sistemas que no salen del Algoritmo H.
# 1) Catálogo: las instancias donde el Algoritmo H falla en toda recta candidata.
#    Búsqueda exacta de un sistema de pistas; si existe, pila del Teorema P y control contra h.
# 2) Al azar en PG(2,q): instancias con u0 >= 3 y a0 en {0, 1, 2} donde el Algoritmo H falla.
import sys, json, random
from collections import Counter
from geo import catalogo, vector_h, verificar_pve, pg, restringir
from pistas_rev import datos, algoritmo_H, control_sistema, pila_P, Falla
from exacto import existe_sistema

st = Counter(); rng = random.Random(7); notas = []; Q = [None]

def probar(tag, pts, Ls, w, L0):
    D = datos(pts, Ls, w, L0)
    try:
        algoritmo_H(D)
        return None
    except Falla:
        pass
    est, sis = existe_sistema(D, tiempo=120)
    clave = "%s a0=%d %s" % (tag, min(D["a0"], 2), est)
    st[clave] += 1
    if est == "existe":
        ok, msg = control_sistema(D, *sis)
        if ok:
            pisos = pila_P(D, sis[0], sis[1], rng)
            ok, msg = verificar_pve(pisos, vector_h(pts, Ls, w), D["n"])
        st["%s pila del Teorema P %s" % (tag, "ok" if ok else "MAL " + msg)] += 1
    elif len(notas) < 20:
        notas.append(dict(tag=tag, est=est, u0=D["u0"], a0=D["a0"], x=D["x"], n=D["n"],
                          q=Q[0], pts=pts, U=sorted(p for p in pts if w[p] == 1), L0=sorted(L0)))
    return est

modo = sys.argv[1]
if modo == "catalogo":
    for m, gi, Ls in catalogo(4, 9):
        pts = list(range(m))
        for bits in range(1 << m):
            w = {p: 1 + ((bits >> p) & 1) for p in pts}
            U = {p for p in pts if w[p] == 1}
            K = max(sum(w[p] for p in L) for L in Ls)
            C = [L for L in Ls if sum(w[p] for p in L) == K and U <= L]
            if not C:
                continue
            res = [probar("cat", pts, Ls, w, L0) for L0 in C[:1]]
else:
    N = int(sys.argv[2]); c0 = 0
    while c0 < N:
        q = rng.choice([5, 7, 11]); P, lines = pg(q); Q[0] = q
        L = sorted(lines[rng.randrange(len(lines))]); rng.shuffle(L)
        a0 = rng.choice([0, 1, 1, 2, 2]); u0 = rng.randint(3, min(9, len(L) - a0))
        L0p = L[:a0 + u0]; U = L0p[:u0]
        fuera = [i for i in range(len(P)) if i not in set(L)]
        X = rng.sample(fuera, rng.randint(3, min(14, len(fuera))))
        pts = L0p + X; Ls = restringir(pts, lines)
        cand = [M for M in Ls if set(L0p) <= M]
        if len(L0p) < 2 or not cand:
            continue
        w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
        K = sum(w[p] for p in cand[0])
        if max(sum(w[p] for p in M) for M in Ls) > K:
            continue
        r = probar("azar", pts, Ls, w, cand[0])
        if r is not None:
            c0 += 1
print(json.dumps(st, sort_keys=True))
for n_ in notas:
    print(json.dumps(n_))
