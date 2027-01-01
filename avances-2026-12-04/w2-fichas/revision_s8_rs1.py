# Control de RS1. Uso: python3 revision_s8_rs1.py semilla n modo   (modo: pos | negC | negH)
from revision_s8_lib import *
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); modo = sys.argv[3]
c = f = gam = gamf = 0; info = {'h': 0, 'fus3': 0, 'fant': 0, 'empates': 0}; sinfant = 0
while c < n:
    k, pos, Lpts, lines, a, sig, h = inst_rs1(rng)
    if modo == 'negC':                                   # violar (C) dejando (H)
        u = datos(k, pos, sig); st = etapas(lines, R_(k) + Lpts, sig); hecho = False
        for s in rng.sample(range(k - 2), k - 2) if k > 2 else []:
            Ds1 = clase_D(st[s + 1], sig, s + 1)
            if u[s] is not None and not (h and h in clase_D(st[s], sig, s)) and not (h and h in Ds1):
                b = dict(a); b[u[s]] = sum(a[y] for y in Ds1) + 1
                Hok, Cok, fa = cumple(k, pos, Lpts, lines, b, sig, h)
                if Hok and not Cok: a = b; hecho = True; break
                if not Hok and u[s + 1] is not None: pass
        if not hecho: continue
        if datos(k, pos, sig)[s + 1] is not None: sinfant += 1
    if modo == 'negH':                                   # violar (H) en 1 o mas
        top = topes(k, pos, Lpts, lines, a, sig, h); cand = [x for x, t in top.items() if t < 10**9]
        if not cand: continue
        x = rng.choice(cand); a[x] = top[x] + rng.randint(1, 3)
    ords = ordenes_rs1(k, pos, Lpts, lines, a, sig, h, rng)
    N = R_(k) + Lpts; r = chequear_pila(lines, N, a, sig, ords); c += 1; f += r is not None
    info['h'] += h is not None; info['fant'] += any(v is None for v in pos.values())
    info['fus3'] += any(sum(1 for v in pos.values() if v == w) >= 3 for w in set(pos.values()) if w)
    info['empates'] += len(set(a[x] for x in sig[1:])) < k - 1
    if sum(a[x] for x in N) <= 45:
        G = gamma_pila_y(ords, a, sig, sum(a[x] for x in N))
        res = chequear_gamma(G, sum(a[x] for x in N) - 3, Mat(lines, a).H3(frozenset(N)))
        gam += 1; gamf += res is not None
print(modo, ": instancias", c, " fallas del Lema 4", f, " Gamma completos", gam, " Gamma incorrectos", gamf, info)
if modo == 'negC': print("  (C) violada con (H) valiendo y r_{s+1} r_{s+2} NO fantasma:", sinfant)
