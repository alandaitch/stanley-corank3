# Experimento 5: prueba de la construcción candidata (R1 / R2), chequeo simbólico en la cámara.
import random, sys, time
from collections import Counter
from disjuntas_ag_lib import config, check_sym, check
from disjuntas_ag_cons import build

def weights(rng, pts, fam):
    if fam == 0: a = {x: rng.random() for x in pts}
    elif fam == 1: a = {x: rng.randint(1, 3) for x in pts}
    elif fam == 2: a = {x: 2 ** rng.randint(0, 5) for x in pts}
    else: a = {x: rng.choice([1, 1, 2, 10, 100]) for x in pts}
    return a

def main(T, seed, mmax=5, kmax=3):
    rng = random.Random(seed)
    tot = Counter(); bad = Counter(); recc = Counter(); first_bad = None
    t0 = time.time()
    for it in range(T):
        m = rng.randint(1, mmax); k = rng.randint(0, kmax)
        pts, pos = config(m, k)
        fam = rng.randint(0, 3)
        a0 = weights(rng, pts, fam)
        a = {x: a0[x] + 1e-9 * rng.random() for x in pts}  # orden estricto que refina
        order = list(range(1, m)); rng.shuffle(order)
        pf = rng.random() < 0.5
        sig, om, recs = build(m, k, a, pos, order, pf)
        for r in recs: recc[r] += 1
        res = check_sym(sig, om, pos)
        num = check(sig, om, pos, a0)  # chequeo numérico con los pesos originales (con empates)
        tot[m] += 1
        if res is not None or num is not None:
            bad[m] += 1
            if first_bad is None: first_bad = (m, k, a0, order, pf, sig, om, res, num)
    print('instancias por m', dict(sorted(tot.items())), 'fallas', dict(bad))
    print('recetas usadas', dict(recc))
    print('tiempo %.1f s' % (time.time() - t0))
    if first_bad: print('primera falla', first_bad)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
