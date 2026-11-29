"""Sin PG, concurrencia no lineal: busca alguna matroide simple de rango 3 (catalogo, todas las
etiquetas) cuya h dual con pesos a sea la funcion de Hilbert de Gamma_A. m <= 6."""
import pickle, random, itertools, time, sys
from fractions import Fraction as Fr
from trop import analyze, is_PG, h_dual, on_line
cat = pickle.load(open(sys.argv[1], 'rb'))
random.seed(21); t0 = time.time(); st = {}; ej = []
while time.time() - t0 < 70:
    m = random.randint(4, 6); K = random.choice([1, 2])
    ap = list(set((random.randint(-K, K), random.randint(-K, K)) for _ in range(m))); m = len(ap)
    if m < 4 or is_PG(ap): continue
    a = [random.randint(1, 3) for _ in range(m)]
    R = analyze(ap, a)
    verts = R['crossings'] | set((Fr(c[0]), Fr(c[1])) for c in ap)
    conc = set(frozenset(p for p in range(m) if on_line(v, ap[p]) or (Fr(ap[p][0]), Fr(ap[p][1])) == v) for v in verts)
    maxl = [B for B in conc if len(B) >= 2 and not any(B < C for C in conc)]
    if any(len(B) == m for B in maxl): continue
    lin = all(sum(1 for B in maxl if p in B and q in B) == 1 for p, q in itertools.combinations(range(m), 2))
    if lin: continue
    hil = R['hilb']
    k = 'puro' if R['pure'] else 'NO_puro'
    hits = []
    for g in cat[m]:
        for perm in itertools.permutations(range(m)):
            bl = [frozenset(perm[x] for x in L) for L in g]
            h, r = h_dual(bl, a)
            if r == 3 and hil[:len(h)] == h and sum(hil[len(h):]) == 0:
                hits.append(sorted(sorted(B) for B in bl)); break
    key = (k, 'con_matroide' if hits else 'sin_matroide')
    st[key] = st.get(key, 0) + 1
    if len(ej) < 4: ej.append((ap, a, [sorted(B) for B in maxl], hits[:2], hil[:sum(a) - 2]))
print(st, round(time.time() - t0, 1))
for e in ej: print(e)
