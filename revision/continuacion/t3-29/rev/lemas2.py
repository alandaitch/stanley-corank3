"""Pruebas propias: Lema 2b (abstracto), Proposicion 4 (STS), Lema 5 (pilas de lider).

Uso: python3 lemas2.py semilla
"""
import random
import sys
import rgeo
import lemas


def lema2b(rng, N):
    falla = 0
    for _ in range(N):
        n = rng.randint(3, 12)
        pts = list(range(n))
        qpos = rng.randrange(n)
        q = pts[qpos]
        # bloques inferiores: intervalos de 1 o 2
        def intervalos(seq):
            out, i = [], 0
            while i < len(seq):
                L = rng.choice([1, 2]) if i + 1 < len(seq) else 1
                out.append(tuple(seq[i:i + L]))
                i += L
            return out
        inf = intervalos(pts)
        sup = intervalos([x for x in pts if x != q])
        if len(inf) < 2 or len(sup) < 2:
            continue
        tau = rng.randint(1, 30)
        a = {x: rng.randint(1, tau) for x in pts}
        a[q] = tau
        if not rgeo.anida(inf, sup, tau, a):
            falla += 1
    return falla


def prop4(rng, N):
    res = dict(casos=0, discrep=0, mayB=0, mayB_ok=0, mayD=0, mayD_ok=0)
    for _ in range(N):
        g = rng.choice([rgeo.sts13(), rgeo.sts15()])
        m = g.m
        p, q, x0 = rng.choice(g.rectas)
        perm = [p, q, x0]
        rng.shuffle(perm)
        p, q, x0 = perm
        a = lemas.pesos(m, rng, rng.choice(["ci", "lex"]))
        w0 = min(a)
        e = lambda S: sum(a[x] - w0 for x in S)
        N0 = set(range(m))
        Bb = [B for B in g.bloques(p, N0) if set(B) != {q, x0}]
        Cc = [B for B in g.bloques(q, N0 - {p}) if B != (x0,)]
        Dd = g.bloques(x0, N0 - {p, q})
        rng.shuffle(Bb); rng.shuffle(Cc); rng.shuffle(Dd)
        o1 = [tuple(sorted((q, x0)))] + Bb
        o2 = [(x0,)] + Cc
        o3 = Dd
        an = rgeo.anida(o1, o2, a[q], a) and rgeo.anida(o2, o3, a[x0], a)
        cond = True
        for j in range(1, len(Bb) + 1):
            sb = e([x for B in Bb[:j] for x in B])
            sc = e([x for B in Cc[:j] for x in B])
            sd = e([x for B in Dd[:j] for x in B])
            if not (sb <= sc <= sd):
                cond = False
        res["casos"] += 1
        res["discrep"] += (an != cond)
        # mayorizacion
        mb = sorted(e(B) for B in Bb)
        mc = sorted(e(B) for B in Cc)
        md = sorted(e(B) for B in Dd)
        pre = lambda v, j: sum(v[:j])
        if all(pre(mb, j) <= pre(mc, j) for j in range(len(mb) + 1)):
            res["mayB"] += 1
            Bi = sorted(Bb, key=e); Ci = sorted(Cc, key=e); Dd2 = sorted(Dd, key=lambda B: -e(B))
            res["mayB_ok"] += rgeo.anida([o1[0]] + Bi, [(x0,)] + Ci, a[q], a) and rgeo.anida([(x0,)] + Ci, Dd2, a[x0], a)
        if all(pre(md, j) <= pre(mc, j) for j in range(len(md) + 1)):
            res["mayD"] += 1
            Bi = sorted(Bb, key=e); Cd = sorted(Cc, key=lambda B: -e(B)); Dd2 = sorted(Dd, key=lambda B: -e(B))
            res["mayD_ok"] += rgeo.anida([o1[0]] + Bi, [(x0,)] + Cd, a[q], a) and rgeo.anida([(x0,)] + Cd, Dd2, a[x0], a)
    return res


def lema5(rng, N):
    res = dict(trans=0, discrep=0, suf=0, suf_falla=0)
    geos = [rgeo.fano(), rgeo.ag23()] + rgeo.catalogo(9)
    for _ in range(N):
        g = rng.choice(geos)
        m = g.m
        a = lemas.pesos(m, rng, rng.choice(["u", "ci"]))
        z = list(range(m))
        rng.shuffle(z)
        pos = {x: i for i, x in enumerate(z)}
        Q = set(range(m))
        cen, ords = [], []
        s = 0
        while g.rango3(Q):
            c = z[s]
            bl = g.bloques(c, Q)
            bl.sort(key=lambda B: min(pos[x] for x in B))
            cen.append(c); ords.append(bl)
            Q = Q - {c}
            s += 1
        for s in range(len(cen) - 1):
            tau = a[z[s + 1]]
            direct = rgeo.anida(ords[s], ords[s + 1], tau, a)
            def rho(ss, t):
                # prefijo del piso ss leido hasta t (indices 0-based de z)
                pref = set(z[ss + 1:t + 1])
                O = set()
                for b in range(t + 1, m):
                    for aa in range(ss + 1, t + 1):
                        if g.tercero.get((z[ss], z[aa])) == z[b]:
                            O.add(z[b])
                return sum(a[x] for x in pref | O), pref | O, sum(a[x] for x in O)
            Qs1 = set(z[s + 1:])
            Qs2 = set(z[s + 2:])
            crit = True
            suf = True
            for t in range(s + 2, m):
                ru, Su, Ou = rho(s + 1, t)
                if Su == Qs2:
                    continue
                okt = False
                for tp in range(s + 1, m):
                    rl, Sl, Ol = rho(s, tp)
                    if Sl == Qs1:
                        continue
                    if 0 <= rl - ru <= tau:
                        okt = True
                        break
                if not okt:
                    crit = False
                rl, Sl, Ol = rho(s, t)
                if not (Ol <= Ou <= Ol + tau):
                    suf = False
            res["trans"] += 1
            res["discrep"] += (crit != direct)
            if suf:
                res["suf"] += 1
                res["suf_falla"] += (not direct)
    return res


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]))
    print("Lema 2b fallas:", lema2b(rng, 50000), "de 50000")
    print("Prop 4:", prop4(rng, 4000))
    print("Lema 5:", lema5(rng, 3000))
