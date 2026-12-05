# Control del Teorema CW, HX' (borde) y R unitario. Uso: python3 revision_s7_cw.py semilla n modo
# modo: libre | hxp | unitario
from revision_s7_lib import *
from revision_s6_lib import instancia, ordenar_decr
def inst(rng, modo):
    while True:
        k, pos, Lpts, lines = instancia(rng, 3, 6)
        nh = rng.randint(3, 6)
        while len(Lpts) < nh: Lpts = Lpts + [('L', len(Lpts))]
        lines = rectas(k, pos, Lpts); R = R_(k)
        a = {x: (1 if modo == 'unitario' else rng.randint(1, 3)) for x in R}
        for u in Lpts: a[u] = 1
        pes = rng.sample(Lpts, nh)
        rho = max(max(sum(a[x] for x in r) for r in rayos(lines, R, u)) for u in Lpts)  # rho corregido
        for u in pes:
            if modo == 'hxp': a[u] = max(2, rho - 1) if rng.random() < 0.7 else rng.randint(2, 8)
            else: a[u] = rng.randint(2, 8)
        if sum(a.values()) <= 60: return k, pos, Lpts, lines, a, pes, rho
def certificado(rng, k, Lpts, lines, a, pes, rho, modo):
    R = R_(k)
    if modo == 'libre':
        h1, h2 = rng.sample(pes, 2); resto = [u for u in pes if u not in (h1, h2)]; rng.shuffle(resto)
        c = rng.randint(0, len(resto)); Z, X = resto[:c], resto[c:]
    else:
        V = [u for u in pes if a[u] >= max(2, rho - 1)]; P = [u for u in pes if u not in V]
        if len(P) > 2 or len(V) + len(P) <= 2: return None
        rng.shuffle(V); rng.shuffle(P)
        if len(V) == 1: h1, h2, Z, X = V[0], P[0], [], [P[1]]
        else:
            h1, h2 = V[0], V[1]; Z = P[:1] + V[2:]; X = P[1:2]
    rord = {}
    for u in Z + X:
        rs = rayos(lines, R, u); rng.shuffle(rs); rord[u] = rs
    sig = ordenar_decr(rng, R, a)
    return h1, h2, Z, X, sig, rord
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); modo = sys.argv[3]
est = {}; pos_ok = pos_fail = 0; negs = {'C1': [0, 0], 'C2': [0, 0], 'C3': [0, 0]}; conds_fail_hx = 0; ej = []
while pos_ok + pos_fail < n:
    k, pos, Lpts, lines, a, pes, rho = inst(rng, modo)
    c = certificado(rng, k, Lpts, lines, a, pes, rho, modo)
    if c is None: continue
    h1, h2, Z, X, sig, rord = c
    (c1, c2, c3), res = armar(k, pos, Lpts, lines, a, h1, h2, Z, X, sig, rord, rng)
    if c1 and c2 and c3:
        if res is None: pos_ok += 1
        else: pos_fail += 1; ej.append((res, a, Z, X))
    else:
        if modo != 'libre': conds_fail_hx += 1
        for nm, cc in (('C1', c1), ('C2', c2), ('C3', c3)):
            if not cc and all(v for m2, v in (('C1', c1), ('C2', c2), ('C3', c3)) if m2 != nm):
                negs[nm][0] += 1; negs[nm][1] += res is not None
print(modo, ": certificados con C1-C3:", pos_ok + pos_fail, " Gamma correcto:", pos_ok, " fallas:", pos_fail)
if modo != 'libre': print("  certificados de la prueba con alguna condicion falsa:", conds_fail_hx)
for nm, (t, f) in negs.items(): print("  negativo, solo", nm, "falsa:", t, "casos,", f, "Gamma incorrectos")
for e in ej[:3]: print("  ejemplo de falla:", e)
