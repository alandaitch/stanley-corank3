# Teorema 10.1: ¿es ajustada la cota q1+3? Casos con dos o más rectas largas por x.
import random, sys
from collections import Counter
from r2_nucleo import *
from r2_insercion import insertar
from r2_sec10 import ag, q1_de

def intento(pts, lines, x, a, b, rng, ordenes=20):
    Sp = [p for p in pts if p != x]
    Gs = Geo(Sp, lines, {p: 1 for p in Sp})
    if not Gs.rank3(): return None
    q1, Kp, kp = q1_de(Gs)
    Gf = Geo(pts, lines, {p: 1 for p in pts})
    tam = sorted((len(L) for L in Gf.thru(x)), reverse=True)
    exceso = tam[1] - (q1 + 3)
    Gm = gamma_simple(Gs)
    I0 = {(m[1], m[0], m[2]) for m in dilatar(Gm, b)}
    w = {p: b for p in Sp}; w[x] = a
    G = Geo(pts, lines, w)
    h = hvec(G)
    algun = False
    for _ in range(ordenes):
        I, mot, reg = insertar(G, I0, Sp, [x], rng)
        if I is not None and verificar(I, h)[0]:
            algun = True; break
    return exceso, algun, q1, tam[:3]

if __name__ == '__main__':
    rng = random.Random(11)
    st = Counter(); ej = {}
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 1500):
        q = rng.choice((5, 7)); P, Ls = pg(q) if rng.random() < .6 else ag(q)
        x = rng.choice(P)
        Lx = [L for L in Ls if x in L]
        rng.shuffle(Lx)
        sub = {x}
        nlarg = rng.randint(2, 4)
        for L in Lx[:nlarg]:
            sub |= set(rng.sample(sorted(L - {x}), rng.randint(2, len(L) - 1)))
        resto = [p for p in P if p not in sub]
        sub |= set(rng.sample(resto, rng.randint(1, 6)))
        sub = sorted(sub)
        a = rng.choice([1, 2, 3]); b = rng.choice([1, 2])
        r = intento(sub, Ls, x, a, b, rng)
        if r is None: continue
        exceso, algun, q1, tam = r
        e = max(min(exceso, 3), -1)
        st[(e, algun)] += 1
        if e >= 1 and algun: ej.setdefault(("funciona", e), (q, sorted(sub), x, a, b, q1, tam))
        if e >= 1 and not algun: ej.setdefault(("falla", e), (q, sorted(sub), x, a, b, q1, tam))
        if e <= 0 and not algun: ej.setdefault(("FALLA DENTRO", e), (q, sorted(sub), x, a, b, q1, tam))
    for k in sorted(st): print("exceso %s (<=0 cumple la hipótesis), alguna orden funciona=%s: %d" % (k[0], k[1], st[k]))
    for k, v in ej.items(): print(k, v)
