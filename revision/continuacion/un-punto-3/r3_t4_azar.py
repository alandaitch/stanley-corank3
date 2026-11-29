"""Ataque a TX, TX', TP, TL: certificados al azar que cumplen las hipotesis del texto (sin programa entero).
Del certificado sale el histograma de anchos; de ahi el perfil (exteriores). Se verifica:
teselado, regla de apoyo, y el ideal del lema 0 contra h(N(a)^*) para a=1,2.
Uso: python3 r3_t4_azar.py semilla iteraciones [solo_geom]"""
import random, sys
sys.path.insert(0, '.')
from r3_base import geometria, construir, apoyo, histo, hvec_perfil, verificar_ideal
from r3_tl import regiones_tl

def particion(u, rng):
    out = []
    while u > 0:
        x = rng.randint(1, u); out.append(x); u -= x
    return tuple(sorted(out, reverse=True))

def reparte(total, partes, rng, minimo=0):
    xs = [minimo] * partes; total -= minimo * partes
    for _ in range(total): xs[rng.randrange(partes)] += 1
    return xs

def azar(rng):
    t = rng.randint(3, 7) if not LARGO else rng.randint(4, 8)
    orden = [rng.randint(1, 6) for _ in range(t)]
    if rng.random() < 0.5 or LARGO: orden.sort(reverse=True)
    t_, g, h, L = geometria(orden)
    sol = {}
    libre = {j: [0, g[j]] for j in range(2, t + 1)}  # [cedido izq, cedido der]
    cruzado = set()
    for _ in range(rng.randint(0, 3)):
        J = rng.randint(3, t) if t >= 3 else None
        if J is None: break
        s = rng.randint(1, J - 2) if not LARGO else rng.randint(min(2, J - 2), J - 2)
        bordes = set(range(J - s, J))
        if bordes & cruzado: continue
        a = rng.randint(1, g[J]); c = rng.randint(1, g[J - s])
        # anchos disponibles
        if libre[J][1] - libre[J][0] < a: continue
        if libre[J - s][1] - libre[J - s][0] < c: continue
        if any(libre[j] != [0, g[j]] for j in range(J - s + 1, J)): continue
        ok = all(g[i + 1] <= g[i] for i in range(J - s, J - 1))
        if not ok: continue
        x0 = L[J - 1] - a
        d = {i: L[i] - x0 for i in range(J - s, J)}
        u0 = d[J - s] + c
        off = (1 if c >= 2 else 0)
        P = (J, s, a, c)
        poner_k0 = False
        if rng.random() < 0.5:
            off = rng.choice([0, 1])
            if L[J - s] + off - x0 > u0 - 1: off = 0
            poner_k0 = True
        k0 = L[J - s] + off - x0
        H0 = h[J - s]
        nst = u0 - k0
        if nst > H0: continue
        filas = rng.randint(nst, H0)
        reps = reparte(filas, nst + 1, rng)
        reps = [reps[0]] + [r + 1 for r in reps[1:]]
        if sum(reps) > H0:
            continue
        sol[("z", P)] = 1
        if poner_k0: sol[("k0", P)] = off
        if reps[0]: sol[("Yp", P, "f0")] = reps[0]
        for idx, k in enumerate(range(u0 - 1, k0 - 1, -1)):
            sol[("r", P, "f0", k)] = reps[idx + 1]
        for i in range(J - s, J - 1):
            nst = d[i] - 1 - d[i + 1]
            reps = reparte(g[i], nst + 1, rng, minimo=1)
            sol[("Yp", P, "b%d" % i)] = reps[0]
            for idx, k in enumerate(range(d[i] - 1, d[i + 1], -1)):
                sol[("r", P, "b%d" % i, k)] = reps[idx + 1]
        cruzado |= bordes
        libre[J][1] -= a; libre[J - s][0] += c
        for j in range(J - s + 1, J): libre[j] = [g[j], g[j]]
    for j in range(2, t + 1):
        w = libre[j][1] - libre[j][0]
        H = h[j]
        while w >= 2 and rng.random() < 0.7:
            u = rng.randint(2, w)
            n = 1
            if rng.random() < 0.5:
                kap = particion(u, rng)
                key = ("n", j, kap)
                if key in sol: break
                if 2 * u <= w and rng.random() < 0.5: n = 2
                X = rng.randint(0, H * n); Y = rng.randint(0, H * n - X)
                sol[key] = n
                if X: sol[("X", j, kap)] = X
                if Y: sol[("Y", j, kap)] = Y
            else:
                k0 = rng.randint(1, u - 1); k1 = rng.randint(1, k0)
                ty = ("d", u, k0, k1)
                key = ("n", j, ty)
                if key in sol or H < k0 - k1 + 1: break
                if 2 * u <= w and rng.random() < 0.5: n = 2
                tot = rng.randint(0, n * (H - (k0 - k1 + 1)))
                reps = reparte(tot, k0 - k1 + 2, rng)
                sol[key] = n
                if reps[0]: sol[("Y", j, ty)] = reps[0]
                for idx, k in enumerate(range(k0, k1 - 1, -1)):
                    sol[("Z", j, ty, k)] = reps[idx + 1] + n
                if sum(reps) + n * (k0 - k1 + 1) > n * H:
                    exc = sum(reps) + n * (k0 - k1 + 1) - n * H
                    sol[("Y", j, ty)] = sol.get(("Y", j, ty), 0) - exc
                    if sol[("Y", j, ty)] < 0:
                        return None
                    if sol[("Y", j, ty)] == 0: del sol[("Y", j, ty)]
            w -= u * n
    return orden, sol

sem, it = int(sys.argv[1]), int(sys.argv[2])
LARGO = len(sys.argv) > 3 and sys.argv[3] == "largo"
rng = random.Random(sem)
stats = dict(ok_puente=0, ok_largo=0, ok_k0=0, ok_desl=0, gen=0, puentes=0, largos=0, no_mono=0, ok=0, mal=0, apoyo=0, tesela=0)
for _ in range(it):
    r = azar(rng)
    if r is None: continue
    orden, sol = r
    stats["gen"] += 1
    P = [k[1] for k in sol if k[0] == "z"]
    stats["puentes"] += bool(P); stats["largos"] += any(p[1] >= 2 for p in P)
    try:
        regs = regiones_tl(orden, sol)
    except AssertionError as e:
        stats["mal"] += 1; print("ASSERT", orden, sol, e); continue
    marcas, err = construir(orden, regs)
    if err:
        stats["tesela"] += 1; print("TESELA", orden, sol, err[:2]); continue
    ok, donde = apoyo(marcas)
    if not ok:
        stats["apoyo"] += 1; print("APOYO", orden, sol, donde); continue
    hs = histo(orden, marcas, regs)
    mx = max(hs)
    cnt = [hs.get(w, 0) for w in range(1, mx + 1)]
    if any(cnt[i] < cnt[i + 1] for i in range(len(cnt) - 1)):
        stats["no_mono"] += 1; continue
    ext3 = []
    for w in range(2, mx + 1):
        ext3 += [w + 1] * (cnt[w - 1] - (cnt[w] if w < mx else 0))
    rayos = list(orden)
    try:
        bad = None
        for a in (1, 2):
            hv = hvec_perfil(rayos, ext3, a)
            c, p, hi, det = verificar_ideal(orden, marcas, a, hv)
            if not (c and p and hi): bad = (a, det); break
    except AssertionError as e:
        bad = ("perfil", str(e))
    if bad:
        stats["mal"] += 1; print("MAL", orden, sol, bad)
    else:
        stats["ok"] += 1
        stats["ok_puente"] += bool(P); stats["ok_largo"] += any(p[1] >= 2 for p in P)
        stats["ok_k0"] += any(k[0] == "k0" for k in sol)
        stats["ok_desl"] += any(k[0] == "n" and k[2][0] == "d" for k in sol)
print(stats)
