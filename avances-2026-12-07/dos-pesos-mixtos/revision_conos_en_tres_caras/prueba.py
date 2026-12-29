"""Control de las reducciones del lema del triángulo, independiente del autor."""
import itertools
import z3 as z

I = range(3)
n, R, M = z.Ints('n R M')


def seq(name):
    return [z.Int(name + str(i)) for i in I]


Z, t, r, P, T = map(seq, ('Z', 't', 'r', 'P', 'T'))
F = [n - Z[i] - sum(t[v] for v in I if v != i) for i in I]
e = [z.If(z.And(F[i] > 0, 2 * P[i] == F[i]), 1, 0) for i in I]


def pos(x):
    return z.If(x > 0, x, 0)


def maximum(x, y):
    return z.If(x < y, y, x)


S = sum(pos(x - 1) for x in t)


def require(s, *claims):
    s.push()
    s.add(z.Not(z.And(*claims)))
    outcome = s.check()
    assert outcome == z.unsat, (outcome, s.model() if outcome == z.sat else s.reason_unknown())
    s.pop()


def check_margins(active):
    # Tomamos A=2, el de mayor q en el caso de tres activos.
    s = z.SolverFor('QF_LIA')
    s.add(n >= 3, R >= M, M >= 0, (R == 0) == (M == 0))
    for i in I:
        s.add(t[i] >= 0, F[i] >= P[i] * 2, P[i] >= 0)
        if i < active:
            s.add(r[i] > 0, T[i] >= r[i]-1, Z[i] >= r[i]+2)
        else:
            s.add(Z[i] == r[i], r[i] == T[i], T[i] == 0, R > 0)
    s.add(sum(Z + T + P) + 2*(S + R) <= 2*n - 1)
    # Segunda versión del texto, orden de los Y.
    s.push()
    L = n - S - R - sum(r)
    Y = [Z[i] - r[i] + P[i] for i in I]
    s.add(*(Y[i] <= Y[i+1] for i in range(active-1)))
    assert s.check() == z.sat
    require(s, 2*L >= sum(Y[:active])-active+1, L >= Y[active-2])
    if active == 3:
        require(s, F[0]-e[0] >= R+pos(r[1]-t[2])+pos(r[2]-t[1]),
                F[1]-e[1] >= pos(r[2]-t[0]))
    else:
        require(s, F[0]-e[0] >= pos(r[1]-t[2]),
                R+2+maximum(t[0]-2,r[1])+maximum(t[1]-2,r[0]) <= n)
    s.pop()
    print('Elección por Y correcta con', active, 'activos')
    if active == 3:
        q = [F[i] - e[i] for i in I]
        require(s, sum(q) >= 3*R)
        s.add(q[2] >= q[0], q[2] >= q[1])
    assert s.check() == z.sat
    d = [r[0], r[1], z.If(R > 0, maximum(maximum(M, 2), r[2]), r[2])]
    a = [Z[i] + (e[i] if i < active else 0) + (R if i == 2 else 0) for i in I]

    def margin(i, v):
        return t[v] if i < active else pos(t[v] - 2)

    c = [n - a[i] - sum(margin(i, v) for v in I if i != v) for i in I]
    require(s, sum(a+d) + 2*S <= 2*n + 2, sum(d) <= n - 1,
            *(d[i] >= 1 for i in I), *(a[i] + d[i] >= 3 for i in I),
            *(c[i] >= 0 for i in I))
    for i, j, k in itertools.permutations(I):
        x = pos(d[j] - margin(i, k))
        y = pos(d[k] - margin(i, j))
        require(s, z.Implies(x > c[i], a[i]+d[j]+t[j] >= n+1),
                z.Implies(z.And(x <= c[i], y <= c[i], x+y > c[i]),
                          a[i]+d[j]+d[k] >= n+1))
        for b, f in itertools.product((0,1), repeat=2):
            if i < active:
                D = b*pos(d[j]-t[k])+f*pos(d[k]-t[j])+(R if i == 2 else 0)
                works = F[i] >= D + z.If(D > 0, e[i], 0)
            else:
                works = R+2+maximum(pos(t[k]-2), b*d[j])+maximum(pos(t[j]-2), f*d[k]) <= n
            require(s, works == (b*x + f*y <= c[i]))
    print('Márgenes, cotas y fallos locales correctos con', active, 'activos')


def triangle():
    # Cada vértice tiene un estado en 0..4. El bit cero autoriza la
    # arista siguiente, el primero la anterior, y el estado 4 acepta ambas.
    a, d = seq('a'), seq('d')
    s = z.SolverFor('QF_LIA')
    s.add(sum(a+d) + 2*S <= 2*n+2, sum(d) <= n-1)
    for i in I:
        s.add(d[i] >= 1, a[i]+d[i] >= 3, t[i] >= 0)
    reject = lambda i,j: a[i]+d[j]+t[j] >= n+1
    pair = lambda i: a[i]+sum(d)-d[i] >= n+1
    require(s, z.Not(z.And(reject(0,1), reject(1,0))),
            z.Not(z.And(reject(1,0), reject(2,0), pair(0))),
            z.Not(z.And(reject(0,1), pair(1), pair(2))))
    print('Las tres obstrucciones están excluidas por las cotas agregadas')
    counts = [0, 0, 0, 0]
    for h in itertools.product(range(5), repeat=3):
        def accepts(i, j):
            bit = 1 if (j-i) % 3 == 1 else 2
            return h[i] == 4 or bool(h[i] & bit)

        def oriented(mask):
            for i in I:
                if mask[i] and not accepts(i, (i+1)%3):
                    return False
                if not mask[i-1] and not accepts(i, (i+2)%3):
                    return False
                if mask[i] and not mask[i-1] and h[i] != 4:
                    return False
            return True

        if any(oriented(m) for m in itertools.product(range(2), repeat=3)):
            counts[0] += 1
            continue
        for i, j, k in itertools.permutations(I):
            if not accepts(i,j) and not accepts(j,i):
                counts[1] += 1
                break
            if h[i] == 3 and not accepts(j,i) and not accepts(k,i):
                counts[2] += 1
                break
            if not accepts(i,j) and h[j] == h[k] == 3:
                counts[3] += 1
                break
        else:
            raise AssertionError(h)
    print('Estados locales, orientables o explicados por alguno de los tres fallos', counts)


if __name__ == '__main__':
    print('Z3', z.get_version_string())
    check_margins(2)
    check_margins(3)
    triangle()
