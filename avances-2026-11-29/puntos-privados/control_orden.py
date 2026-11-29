# Control del ataque al orden de exponentes. No prueba la existencia general.
# Sí certifica, con aritmética exacta del modelo formal, el sistema de 13 puntos.
import itertools, random, sys

def E(c=None, t=None):
    return (dict(c or {}), dict(t or {}))

def add(a, b, s=1):
    c = dict(a[0]); tt = dict(a[1])
    for k, v in b[0].items():
        c[k] = c.get(k, 0) + s * v
    for k, v in b[1].items():
        tt[k] = tt.get(k, 0) + s * v
    return ({k: v for k, v in c.items() if v}, {k: v for k, v in tt.items() if v})

def smul(a, s):
    return ({k: s * v for k, v in a[0].items() if s * v},
            {k: v * s for k, v in a[1].items() if s * v})

def lead_sign(a):
    if a[0]:
        k = max(a[0])
        return 1 if a[0][k] > 0 else -1
    if a[1]:
        k = min(a[1])
        return 1 if a[1][k] > 0 else -1
    return 0

def nz(a):
    return bool(a[0] or a[1])

D = [(-1, 0), (0, -1), (1, 1)]

def build(steps, exp):
    """Devuelve (X, Y) o None si el par de rayos no es único."""
    X = []; Y = []
    for i, st in enumerate(steps):
        if st[0] == 'L':
            e = exp[i]
            X.append(E({e: 1})); Y.append(E({e: -1}))
        else:
            _, p, q = st
            chosen = None
            for j in range(3):
                for k in range(3):
                    if j == k:
                        continue
                    dj, dk = D[j], D[k]
                    det = dj[0] * (-dk[1]) - (-dk[0]) * dj[1]
                    bx = add(X[q], X[p], -1); by = add(Y[q], Y[p], -1)
                    num = add(smul(bx, -dk[1]), smul(by, dk[0]))
                    snum = add(smul(by, dj[0]), smul(bx, -dj[1]))
                    if det < 0:
                        num = smul(num, -1); snum = smul(snum, -1)
                    if lead_sign(num) > 0 and lead_sign(snum) > 0:
                        if chosen is not None:
                            return None
                        chosen = (j, k, add(X[p], smul(num, dj[0])), add(Y[p], smul(num, dj[1])))
            if chosen is None:
                return None
            j, k, vx, vy = chosen
            beta = ({0, 1, 2} - {j, k}).pop()
            eb = (-D[beta][0], -D[beta][1])
            X.append(add(vx, smul(E(t={i: 1}), eb[0])))
            Y.append(add(vy, smul(E(t={i: 1}), eb[1])))
    return X, Y

def pg_formal(X, Y):
    m = len(X)
    for a in range(m):
        for b in range(a + 1, m):
            if (not nz(add(X[a], X[b], -1)) or not nz(add(Y[a], Y[b], -1))
                    or not nz(add(add(X[a], Y[a], -1), add(X[b], Y[b], -1), -1))):
                return False
    return True

def tau_malo(X, Y, steps):
    """True si alguna terna no prevista tiene un rol con los tres τ de signo dominante positivo."""
    want = {frozenset((s[1], s[2], i)) for i, s in enumerate(steps) if s[0] == 'C'}
    m = len(steps)
    for comb in itertools.combinations(range(m), 3):
        if frozenset(comb) in want:
            continue
        for A, B, C in itertools.permutations(comb):
            t1 = add(X[A], X[B], -1)
            t2 = add(Y[B], Y[A], -1)
            t3 = add(Y[A], Y[C], -1)
            if add(X[C], add(X[B], t3, -1), -1) != E():
                continue
            if add(Y[C], add(Y[A], t3, -1), -1) != E():
                continue
            if lead_sign(t1) > 0 and lead_sign(t2) > 0 and lead_sign(t3) > 0:
                return True
    return False

PASOS13 = [
    ('L',), ('L',), ('L',),
    ('C', 1, 2), ('C', 0, 2), ('C', 0, 3), ('C', 1, 5),
    ('C', 0, 6), ('C', 5, 7), ('C', 2, 6),
    ('L',), ('C', 6, 8), ('C', 4, 6),
]
LIBRES13 = [0, 1, 2, 10]

def clasificar_13():
    malos = []
    buenos = 0
    tau = 0
    for perm in itertools.permutations(range(4)):
        exp = {f: e for f, e in zip(LIBRES13, perm)}
        built = build(PASOS13, exp)
        if built is None or not pg_formal(*built):
            # condicion: exponentes de los libres 0,1,2 en ese orden creciente
            e0, e1, e2 = perm[0], perm[1], perm[2]
            malos.append((perm, e0 < e1 < e2))
        else:
            buenos += 1
            if tau_malo(*built, PASOS13):
                tau += 1
    solo_cadena = all(flag for _, flag in malos) and len(malos) == 4
    print(f"{'ok' if solo_cadena and buenos == 20 and tau == 0 else 'FALLO'} "
          f"13 puntos: malos {len(malos)} buenos {buenos} tau+ {tau} "
          f"malos=e0<e1<e2 {solo_cadena}", flush=True)
    return solo_cadena and buenos == 20 and tau == 0

def sistemas(nfree, maxh, tope):
    out = []
    def rec(steps, trip, nf, nh):
        if len(out) >= tope or nf > nfree or nh > maxh:
            return
        if nf == nfree and nh >= 1:
            out.append(list(steps))
        if len(steps) >= nfree + maxh:
            return
        e = len(steps)
        if nf < nfree:
            steps.append(('L',))
            rec(steps, trip, nf + 1, nh)
            steps.pop()
        if nh < maxh and nf >= 2 and len(out) < tope:
            pares = [(i, j) for i in range(e) for j in range(i + 1, e)
                     if not any(i in t and j in t for t in trip)]
            for a, b in pares:
                steps.append(('C', a, b))
                trip.append(frozenset((a, b, e)))
                rec(steps, trip, nf, nh + 1)
                steps.pop(); trip.pop()
                if len(out) >= tope:
                    return
    rec([], [], 0, 0)
    return out

def barrido_3():
    S = sistemas(3, 4, 20000)
    todos = 0
    alguno = 0
    for s in S:
        frees = [i for i, st in enumerate(s) if st[0] == 'L']
        if len(frees) != 3:
            continue
        goods = 0
        for perm in itertools.permutations(range(3)):
            exp = {f: e for f, e in zip(frees, perm)}
            built = build(s, exp)
            if built is not None and pg_formal(*built):
                goods += 1
        if goods == 0:
            todos += 1
        else:
            alguno += 1
    print(f"{'ok' if todos == 0 and alguno > 0 else 'FALLO'} "
          f"3 libres, ≤4 cabezas: sistemas {alguno + todos}, todos los órdenes malos {todos}",
          flush=True)
    return todos == 0 and alguno > 0

def muestra_muchos(nf, nh, ncasos, semilla):
    rng = random.Random(semilla)
    vistos = 0
    sin_orden = 0
    for _ in range(ncasos * 3):
        if vistos >= ncasos:
            break
        steps = []; trip = []; nfl = nf; nhl = nh
        while nfl or nhl:
            e = len(steps)
            pares = [(i, j) for i in range(e) for j in range(i + 1, e)
                     if not any(i in t and j in t for t in trip)]
            if nfl and (not pares or not nhl or rng.random() < 0.4):
                steps.append(('L',)); nfl -= 1
            elif nhl and pares:
                a, b = rng.choice(pares)
                steps.append(('C', a, b)); trip.append(frozenset((a, b, e))); nhl -= 1
            elif nfl:
                steps.append(('L',)); nfl -= 1
            else:
                break
        frees = [i for i, st in enumerate(steps) if st[0] == 'L']
        if len(frees) != nf or not any(st[0] == 'C' for st in steps):
            continue
        vistos += 1
        good = False
        # identidad, reverso y 40 al azar; si no, no se declara fallo universal
        ensayos = [tuple(range(nf)), tuple(range(nf - 1, -1, -1))]
        for _k in range(40):
            ensayos.append(tuple(rng.sample(range(nf), nf)))
        for perm in ensayos:
            exp = {f: e for f, e in zip(frees, perm)}
            built = build(steps, exp)
            if built is not None and pg_formal(*built):
                good = True
                break
        if not good:
            sin_orden += 1
    print(f"{'ok' if sin_orden == 0 else 'FALLO'} muestra {nf} libres: "
          f"{vistos} sistemas, sin orden hallado en 42 ensayos {sin_orden}", flush=True)
    return sin_orden == 0

def main():
    fallas = 0
    fallas += not clasificar_13()
    fallas += not barrido_3()
    fallas += not muestra_muchos(7, 8, 20, 7)
    fallas += not muestra_muchos(8, 9, 12, 8)
    print(f"fallas {fallas}")
    return fallas

if __name__ == '__main__':
    sys.exit(main())
