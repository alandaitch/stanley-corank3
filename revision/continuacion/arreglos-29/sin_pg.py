"""Arreglos sin PG (apices enteros en caja chica, rayos superpuestos permitidos).
Mide: Gamma_A finito, puro; Hilbert = h de N_{A'} para alguna perturbacion A' en PG;
Hilbert = h del espacio 'de concurrencia' (rectas por un vertice comun), si es espacio lineal."""
import random, sys, time, itertools
from fractions import Fraction as Fr
from collections import defaultdict
from trop import analyze, is_PG, h_dual, on_line

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
TL = float(sys.argv[2]) if len(sys.argv) > 2 else 120
st = defaultdict(int)
ejemplos = []
t0 = time.time()
while time.time() - t0 < TL:
    m = random.randint(3, 7)
    K = random.choice([1, 2, 3])
    ap = list(set((random.randint(-K, K), random.randint(-K, K)) for _ in range(m)))
    m = len(ap)
    if m < 3 or is_PG(ap):
        continue
    a = [random.randint(1, 4) for _ in range(m)]
    n = sum(a)
    R = analyze(ap, a)
    st['tot'] += 1
    if R['overlap']:
        st['overlap'] += 1
    # concurrencia: rectas por cada vertice
    verts = R['crossings'] | set((Fr(c[0]), Fr(c[1])) for c in ap)
    conc = set(frozenset(p for p in range(m) if on_line(v, ap[p]) or (Fr(ap[p][0]), Fr(ap[p][1])) == v) for v in verts)
    conc = [B for B in conc if len(B) >= 2]
    maxl = [B for B in conc if not any(B < C for C in conc)]
    lin = all(sum(1 for B in maxl if p in B and q in B) == 1 for p, q in itertools.combinations(range(m), 2))
    allc = any(len(B) == m for B in maxl)
    if allc:
        st['todas_concurrentes'] += 1
        continue
    if not R['finite']:
        st['infinito'] += 1
        ejemplos.append(('infinito', ap, a)); continue
    if not R['pure']:
        st['no_puro'] += 1
        ejemplos.append(('no_puro', ap, a, sorted(set(sum(e) for e in R['maxi'])), n))
    hil = R['hilb']
    if lin:
        st['concurrencia_lineal'] += 1
        h, r = h_dual(maxl, a)
        if r == 3 and hil[:len(h)] == h and sum(hil[len(h):]) == 0:
            st['H=concurrencia'] += 1
        else:
            ejemplos.append(('H!=conc', ap, a, hil, h))
    # perturbaciones
    hit = False
    for _ in range(25):
        ap2 = [(Fr(c[0]) + Fr(random.randint(-9, 9), 1000), Fr(c[1]) + Fr(random.randint(-9, 9), 1000)) for c in ap]
        if not is_PG(ap2):
            continue
        # bloques del perturbado por cruces
        R2 = analyze(ap2, a)
        h, r = h_dual(R2['blocks'], a)
        if r == 3 and hil[:len(h)] == h and sum(hil[len(h):]) == 0:
            hit = True; break
    if hit:
        st['H=alguna_perturbacion'] += 1
    if not lin:
        st['conc_no_lineal'] += 1
        if hit:
            st['no_lineal_y_H=perturbacion'] += 1
        elif len(ejemplos) < 50:
            ejemplos.append(('no_lineal_sin_perturbacion', ap, a, hil[:n-2], [sorted(B) for B in maxl]))
print(dict(st), round(time.time() - t0, 1))
seenk = defaultdict(int)
for e in ejemplos:
    if seenk[e[0]] < 3:
        print(e); seenk[e[0]] += 1
