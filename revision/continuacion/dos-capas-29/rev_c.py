# Control del Teorema C: sistemas de ladrillos al azar con (S1), (S2); armado como en la prueba;
# ventanas, dos partes y la identidad de conteo que lleva (S3) a (7.1).
import random, sys
from rev_base import check_pve

def b_(B, s):
    beta, labs = B
    return 1 + sum(1 for l in labs if l >= s)

def vivo(B, s):
    return B[0] <= s <= B[1][0]

def disponer(taus, W1, bricks, rnd):
    k = len(taus)
    # piso 1: orden al azar de ladrillos, celdas libres intercaladas al azar
    items = []  # cada item: ['L', idx] ladrillo nacido, ['R', idx] corrida reservada (como celdas), ['F'] celda libre
    order = list(range(len(bricks))); rnd.shuffle(order)
    used = 0
    grupos = []
    for i in order:
        B = bricks[i]
        if B[0] == 1:
            grupos.append([['L', i, b_(B, 1)]]); used += b_(B, 1)
        else:
            grupos.append([['R', i, 1] for _ in range(b_(B, B[0]))])
            used += b_(B, B[0])
    free = W1 - used
    if free < 0: return None
    for _ in range(free):
        grupos.insert(rnd.randint(0, len(grupos)), [['F', -1, 1]])
    items = [it for gr in grupos for it in gr]
    pisos = [(taus[0], [it[2] for it in items])]
    for s in range(1, k):  # de s a s+1
        t = taus[s]
        new = []
        for it in items:
            if it[0] == 'L':
                B = bricks[it[1]]
                nb = b_(B, s + 1) if B[1][0] >= s + 1 else 1
                d = it[2] - nb
                assert 0 <= d <= t, (d, t)
                if B[1][0] >= s + 1:
                    new.append(['L', it[1], nb])
                else:
                    new.append(['F', -1, 1])
                for _ in range(d): new.append(['F', -1, 1])
            else:
                new.append(list(it))
        # borrar t celdas libres de más a la derecha
        idx = [i for i, it in enumerate(new) if it[0] == 'F']
        if len(idx) < t: return None
        borrar = set(idx[-t:])
        new = [it for i, it in enumerate(new) if i not in borrar]
        # nacimientos en s+1
        out = []
        i = 0
        while i < len(new):
            it = new[i]
            if it[0] == 'R' and bricks[it[1]][0] == s + 1:
                j = i
                while j < len(new) and new[j][0] == 'R' and new[j][1] == it[1]: j += 1
                assert j - i == b_(bricks[it[1]], s + 1)
                out.append(['L', it[1], j - i]); i = j
            else:
                out.append(it); i += 1
        items = out
        pisos.append((t, [it[2] for it in items]))
    return pisos

def gen(rnd):
    k = rnd.randint(1, 7)
    taus = [rnd.choice([1, 2]) for _ in range(k)]
    K = rnd.randint(2, 6)
    n = K + sum(taus)
    W = []
    c = 0
    for t in taus:
        c += t; W.append(n - c)
    bricks = []
    for _ in range(rnd.randint(0, 5)):
        beta = rnd.randint(1, k)
        r = rnd.randint(1, 4)
        labs = []
        cnt = {}
        for _ in range(r):
            l = rnd.randint(beta, k)
            if l < k and cnt.get(l, 0) >= taus[l]: continue  # tau_{s+1} con índice 0
            cnt[l] = cnt.get(l, 0) + 1; labs.append(l)
        if not labs: continue
        labs.sort(reverse=True)
        bricks.append((beta, labs))
    # (S1) y (S2)
    for s in range(1, k + 1):
        tot = sum(b_(B, s) for B in bricks if B[1][0] >= s)
        if tot > W[s - 1]: return None
        if sum(b_(B, s) - 1 for B in bricks if vivo(B, s)) > W[s - 1] - 2: return None
    return taus, n, K, W, bricks

def main(N, seed):
    rnd = random.Random(seed)
    tot = 0; fallas = 0; nac = 0
    for _ in range(N):
        g = gen(rnd)
        if g is None: continue
        taus, n, K, W, bricks = g
        pisos = disponer(taus, W[0], bricks, rnd)
        if pisos is None:
            print('NO ARMA', g); fallas += 1; continue
        e = check_pve(n, pisos, K)
        k = len(taus)
        Tc = [0] * (k + 1)
        for s in range(1, k + 1): Tc[s] = Tc[s - 1] + (1 if taus[s - 1] == 2 else 0)
        # identidad de conteo
        for i in range(1, 8):
            lhs = 0
            for (beta, labs) in bricks:
                if len(labs) >= i: lhs += labs[i - 1] - beta + 1
                if i >= 2 and len(labs) >= i - 1: lhs += Tc[labs[i - 2]] - Tc[beta - 1]
            if i == 1:
                for s in range(1, k + 1):
                    if taus[s - 1] == 2:
                        lhs += W[s - 1] - sum(b_(B, s) - 1 for B in bricks if vivo(B, s))
            c = i + 1
            rhs = 0
            for (t, comp) in pisos:
                rhs += sum(1 for w in comp if w >= c)
                if t == 2: rhs += sum(1 for w in comp if w >= c - 1)
            if lhs != rhs: e.append('conteo i=%d %d %d' % (i, lhs, rhs))
        tot += 1
        if any(B[0] > 1 for B in bricks): nac += 1
        if e:
            fallas += 1
            if fallas < 5: print('FALLA', e, g, pisos)
    print('Teorema C (armado y conteo): %d sistemas, %d con nacimientos, %d fallas' % (tot, nac, fallas))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
