# Experimento 6: (a) todos los órdenes de pesos para m = 2 sin privados (8! órdenes),
# y m = 1 con 3 privados (7!), con chequeo simbólico; (b) controles negativos.
import itertools, random, sys, time
import disjuntas_ag_cons as C
from disjuntas_ag_lib import config, check_sym

def exhaustive(m, k):
    pts, pos = config(m, k)
    n = len(pts); bad = 0; cnt = 0
    for perm in itertools.permutations(pts):
        a = {x: n - i for i, x in enumerate(perm)}
        sig, om, _ = C.build(m, k, a, pos)
        cnt += 1
        if check_sym(sig, om, pos) is not None:
            bad += 1
    return cnt, bad

def control(variant, T=400, seed=3):
    rng = random.Random(seed)
    orig = C.insert_quad
    bad = 0; tot = 0
    for _ in range(T):
        m = rng.randint(2, 4); k = rng.randint(0, 2)
        pts, pos = config(m, k)
        a = {x: rng.random() for x in pts}
        sig, om, recs = variant(m, k, a, pos)
        tot += 1
        bad += check_sym(sig, om, pos) is not None
    return tot, bad

if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'exh':
        print('m=1 k=3', exhaustive(1, 3), '%.1fs' % (time.time() - t0))
        print('m=2 k=0', exhaustive(2, 0), '%.1fs' % (time.time() - t0))
    else:
        # Control 1: usar siempre R1 (también en el caso adyacente)
        src = open(C.__file__).read().replace("if ty == 1 or not adj:", "if True:")
        ns = {}; exec(compile(src, 'c1', 'exec'), ns)
        print('control R1 siempre:', control(lambda m, k, a, pos: ns['build'](m, k, a, pos)))
        # Control 2: R2 con el bloque de de al frente de todo (INS plano, A queda)
        src2 = open(C.__file__).read().replace("        if u == anchor:\n            new.extend(block)\n", "").replace("    new = []\n    for u in om:\n        if u in before:", "    new = [x for x in block if x != A]\n    for u in om:\n        if u in before:")
        ns2 = {}; exec(compile(src2, 'c2', 'exec'), ns2)
        print('control R2 con bloque al frente:', control(lambda m, k, a, pos: ns2['build'](m, k, a, pos)))
        # Control 3: R2 tipo 2 con el orden early + late (en vez de late + early)
        src3 = open(C.__file__).read().replace("anchor, block = A, late + early + [pos(de, al)]", "anchor, block = A, early + late + [pos(de, al)]")
        ns3 = {}; exec(compile(src3, 'c3', 'exec'), ns3)
        print('control R2 tipo 2 con early+late:', control(lambda m, k, a, pos: ns3['build'](m, k, a, pos)))
        # Control 4: R1 con orden de inserción r, pe, ql (en vez de pe, r, ql)
        src4 = open(C.__file__).read().replace("for e in (pe, r, ql):", "for e in (r, pe, ql):")
        ns4 = {}; exec(compile(src4, 'c4', 'exec'), ns4)
        print('control R1 con orden r, pe, ql:', control(lambda m, k, a, pos: ns4['build'](m, k, a, pos)))
