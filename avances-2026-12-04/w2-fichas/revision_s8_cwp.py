# Control de CW' con base RS1 (no H2). Uso: python3 revision_s8_cwp.py semilla n
from revision_s8_lib import *
def pesos_rs1(rng, k, pos, Lpts, lines, a, sig, h):
    for x in Lpts:
        if x != h: a[x] = 1
    top = topes(k, pos, Lpts, lines, a, sig, h)
    for x, t in top.items(): a[x] = rng.randint(1, 12) if t >= 10**9 else (t if rng.random() < 0.7 else rng.randint(1, t))
    for _ in range(50):
        if cumple(k, pos, Lpts, lines, a, sig, h)[1]: break
        u = datos(k, pos, sig); st = etapas(lines, R_(k) + Lpts, sig)
        for s in range(k - 2):
            Ds1 = clase_D(st[s + 1], sig, s + 1)
            if u[s] is not None and u[s] != h and not (h and h in Ds1): a[u[s]] = min(a[u[s]], sum(a[y] for y in Ds1))
    Hok, Cok, _ = cumple(k, pos, Lpts, lines, a, sig, h); return Hok and Cok
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2])
ok = bad = intentos = 0; neg = [0, 0]; noH2 = 0
while ok + bad < n:
    k = rng.randint(3, 6)
    pares, pos, grupos, Lpts = config(k, rng, pfus=rng.random(), pfant=rng.random() * 0.4, nfree=rng.randint(0, 2))
    if len(Lpts) < 4: continue
    W = rng.sample(Lpts, rng.randint(1, min(3, len(Lpts) - 2)))
    Lpp = [u for u in Lpts if u not in W]
    pospp = {p: (None if u in W else u) for p, u in pos.items()}
    lines = rectas(k, pos, Lpts); linespp = rectas(k, pospp, Lpp); R = R_(k)
    base = rng.randint(1, 3); a = {x: base + rng.choice([0, 0, 1, 2]) for x in R}
    r1 = rng.choice(R); resto = [x for x in R if x != r1]; rng.shuffle(resto); resto.sort(key=lambda x: -a[x]); sig = [r1] + resto
    h = rng.choice(Lpp) if rng.random() < 0.6 else None
    if h: a[h] = rng.randint(1, 12)
    if not pesos_rs1(rng, k, pospp, Lpp, linespp, a, sig, h): continue
    for w in W: a[w] = rng.randint(1, 8)
    if sum(a.values()) > 60: continue
    intentos += 1
    noH2 += sum(1 for x in Lpp if a[x] != 1) > 2
    ords = ordenes_rs1(k, pospp, Lpp, linespp, a, sig, h, rng)
    if chequear_pila(linespp, R + Lpp, a, sig, ords) is not None: print("base RS1 falla"); continue
    c = rng.randint(0, len(W)); Z, X = W[:c], W[c:]
    rord = {}
    for w in W: rs = rayos(lines, R, w); rng.shuffle(rs); rord[w] = rs
    fs = [sum(a[y] for y in o[0]) for o in ords]; us = [sum(a[y] for y in o[-1]) for o in ords]
    Cs = list(itertools.accumulate(a[x] for x in sig)); ps = {w: PS(rord[w], a) for w in W}
    c1 = all(lema4(ps[ch[t+1]], ps[ch[t]], a[ch[t+1]]) for ch in (Z, X) for t in range(len(ch) - 1))
    c2 = (not X) or all(any(Cs[s] <= M <= Cs[s] + fs[s] for M in ps[X[-1]]) for s in range(k))
    c3 = (not Z) or all(any(Cs[s] <= M <= Cs[s] + us[s] for M in ps[Z[-1]]) for s in range(k))
    mpp = sum(a[x] for x in R + Lpp); G = gamma_pila_y(ords, a, sig, mpp); m = mpp
    for t in range(len(X) - 1, -1, -1): G = add_x(G, ps[X[t]], m, a[X[t]]); m += a[X[t]]
    for t in range(len(Z) - 1, -1, -1): G = add_z(G, ps[Z[t]], m, a[Z[t]]); m += a[Z[t]]
    N = R + Lpts; res = chequear_gamma(G, sum(a[x] for x in N) - 3, Mat(lines, a).H3(frozenset(N)))
    if c1 and c2 and c3:
        if res is None: ok += 1
        else: bad += 1
    else: neg[0] += 1; neg[1] += res is not None
print("CW' con base RS1: certificados con C1-C3", ok + bad, " Gamma correcto", ok, " fallas", bad,
      "| base con 3 o mas puntos de L'' de peso distinto de 1:", noH2, "de", intentos)
print("  sin alguna condicion:", neg[0], "casos,", neg[1], "Gamma incorrectos")
