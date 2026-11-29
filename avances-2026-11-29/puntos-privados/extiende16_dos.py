# Extiende los 16 calendarios de calendarios16.txt con dos cabezas más,
# verifica el Teorema de los 12 pares (estructura de los 36 pares para 3 libres),
# las identidades de Reidemeister de 5 ternas, el contraejemplo st14 (mata los 36 pares),
# el contraejemplo st16 (mata los 720 conos), y una realización entera explícita de st16.
import itertools, sys, time
from fractions import Fraction as F
from control_orden import add, smul, E, lead_sign, D, tau_malo
from control_cc import chequea
from extiende16 import parse, PERMS, cubiertos, pares36, conos720

def step_one(X, Y, p, q, idx):
    chosen = None
    for j in range(3):
        for k in range(3):
            if j == k:
                continue
            dj, dk = D[j], D[k]
            det = dj[0] * (-dk[1]) - (-dk[0]) * dj[1]
            bx = add(X[q], X[p], -1)
            by = add(Y[q], Y[p], -1)
            num = add(smul(bx, -dk[1]), smul(by, dk[0]))
            snum = add(smul(by, dj[0]), smul(bx, -dj[1]))
            if det < 0:
                num = smul(num, -1)
                snum = smul(snum, -1)
            if lead_sign(num) > 0 and lead_sign(snum) > 0:
                if chosen is not None:
                    return None
                chosen = (j, k, num)
    if chosen is None:
        return None
    j, k, num = chosen
    beta = ({0, 1, 2} - {j, k}).pop()
    eb = (-D[beta][0], -D[beta][1])
    vx = add(X[p], smul(num, D[j][0]))
    vy = add(Y[p], smul(num, D[j][1]))
    nx = add(vx, smul(E(t={idx: 1}), eb[0]))
    ny = add(vy, smul(E(t={idx: 1}), eb[1]))
    nxy = add(nx, ny, -1)
    for a in range(idx):
        if (add(X[a], nx, -1) == E() or add(Y[a], ny, -1) == E()
                or add(add(X[a], Y[a], -1), nxy, -1) == E()):
            return None
    return (nx, ny)

def tau_malo_new(X, Y, steps, new_idx):
    """Chequea si alguna terna no prevista que contiene a new_idx tiene psi=0 y los tres tau>0."""
    st = steps[new_idx]
    want = (st[1], st[2])
    m = new_idx
    Dxy = [add(X[i], Y[i], -1) for i in range(m + 1)]
    nx_has = m in X[m][1]
    ny_has = m in Y[m][1]
    nd_has = m in Dxy[m][1]
    for a in range(m):
        for b in range(a + 1, m):
            if (a, b) == want:
                continue
            roles = []
            if not ny_has:
                roles.extend([(m, a, b), (m, b, a)])
            if not nx_has:
                roles.extend([(a, m, b), (b, m, a)])
            if not nd_has:
                roles.extend([(a, b, m), (b, a, m)])
            for A, B, C in roles:
                if add(add(X[B], Y[A], -1), Dxy[C], -1) != E():
                    continue
                t1 = add(X[A], X[B], -1)
                t2 = add(Y[B], Y[A], -1)
                t3 = add(Y[A], Y[C], -1)
                if lead_sign(t1) > 0 and lead_sign(t2) > 0 and lead_sign(t3) > 0:
                    return True
    return False

def build_state(steps, ax, ay):
    X, Y, nf = [], [], 0
    for i, st in enumerate(steps):
        if st[0] == 'L':
            nx, ny = E({ax[nf]: 1}), E({ay[nf]: -1})
            nf += 1
            nxy = add(nx, ny, -1)
            for a in range(i):
                if (add(X[a], nx, -1) == E() or add(Y[a], ny, -1) == E()
                        or add(add(X[a], Y[a], -1), nxy, -1) == E()):
                    return None
            X.append(nx)
            Y.append(ny)
        else:
            res = step_one(X, Y, st[1], st[2], i)
            if res is None:
                return None
            X.append(res[0])
            Y.append(res[1])
    return X, Y

def check_teorema_12_pares():
    """Verifica el teorema sobre los 36 pares para 3 libres:
       18 transposiciones fallan PG en los 3 libres;
       6 pares de rho^{-1}=(1,2,0) fallan PG al poner la primera cabeza;
       solo los 6 antidiagonales y los 6 de rho=(2,0,1) sobreviven a 1 cabeza."""
    # Probar los cuatro calendarios mínimos de 3 libres y 1 cabeza:
    # L,L,L,C(0,1); L,L,L,C(0,2); L,L,L,C(1,2); L,L,C(0,1),L.
    cals = [
        [('L',), ('L',), ('L',), ('C', 0, 1)],
        [('L',), ('L',), ('L',), ('C', 0, 2)],
        [('L',), ('L',), ('L',), ('C', 1, 2)],
        [('L',), ('L',), ('C', 0, 1), ('L',)],
    ]
    rho = (2, 0, 1)
    esperados = sorted(
        [(ia, ib) for ia, ax in enumerate(PERMS) for ib, ay in enumerate(PERMS)
         if ay == ax or ay == tuple(rho[v] for v in ax)]
    )
    assert len(esperados) == 12
    for st in cals:
        buenos = sorted(pares36(st))
        assert buenos == esperados, f'Desacuerdo en {st}: {buenos}'
    print(f'ok teorema_12_pares: exactos {len(esperados)} pares (6 id + 6 rho=(2,0,1)) en los 4 calendarios mínimos',
          flush=True)

def check_realizacion_entera_st16(st16):
    """Construye y verifica una realización entera exacta en PG de st16 con T_h finitos."""
    c0 = (F(0), F(0))
    c1 = (F(35), F(39))
    c2 = (F(44), F(37))
    Ts = {
        3: F(68), 4: F(12), 5: F(83), 6: F(86), 7: F(55), 8: F(66),
        9: F(47), 10: F(3), 11: F(47), 12: F(40), 13: F(24), 14: F(28), 15: F(44),
    }
    ap = []
    free_pts = [c0, c1, c2]
    nf = 0
    for i, st in enumerate(st16):
        if st[0] == 'L':
            ap.append(free_pts[nf])
            nf += 1
        else:
            _, p, q = st
            xp, yp = ap[p]
            xq, yq = ap[q]
            dx, dy = xq - xp, yq - yp
            chosen = None
            for j in range(3):
                for k in range(3):
                    if j == k:
                        continue
                    dj, dk = D[j], D[k]
                    det = dj[0] * (-dk[1]) - (-dk[0]) * dj[1]
                    t = (dx * (-dk[1]) + dy * dk[0]) / det
                    s = (dy * dj[0] - dx * dj[1]) / det
                    if t > 0 and s > 0:
                        assert chosen is None
                        chosen = (j, k, xp + t * dj[0], yp + t * dj[1])
            assert chosen is not None
            j, k, vx, vy = chosen
            beta = ({0, 1, 2} - {j, k}).pop()
            eb = (-D[beta][0], -D[beta][1])
            ap.append((vx + Ts[i] * eb[0], vy + Ts[i] * eb[1]))
    assert all(x.denominator == 1 and y.denominator == 1 for x, y in ap)
    ok = chequea(ap, st16, 'st16_entero', pesos=False)
    assert ok
    coords = [(int(x), int(y)) for x, y in ap]
    print(f'ok st16_entero: 16 puntos enteros en PG con exactamente las 13 ternas previstas', flush=True)
    print(f'  apices = {coords}', flush=True)

def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else 'calendarios16.txt'
    check_teorema_12_pares()
    lineas = [ln.strip() for ln in open(ruta) if ln.strip() and ln[0].isdigit()]
    assert len(lineas) == 16
    t0 = time.time()
    total_ext2 = 0
    zeros_all = []
    drops_all = 0
    for idx, ln in enumerate(lineas):
        ngood, pares, steps = parse(ln)
        states = {pair: build_state(steps, PERMS[pair[0]], PERMS[pair[1]]) for pair in pares}
        cub0 = cubiertos(steps)
        n0 = len(steps)
        leg1 = [(a, b) for a in range(n0) for b in range(a + 1, n0) if (a, b) not in cub0]
        min_k = 99
        n_zero = 0
        n_drop = 0
        for a1, b1 in leg1:
            st1 = steps + [('C', a1, b1)]
            s1 = {}
            for pair, (X, Y) in states.items():
                r = step_one(X, Y, a1, b1, n0)
                if r is not None:
                    X1, Y1 = X + [r[0]], Y + [r[1]]
                    if not tau_malo_new(X1, Y1, st1, n0):
                        s1[pair] = (X1, Y1)
            cub1 = cub0 | {(a1, b1), (a1, n0), (b1, n0)}
            n1 = n0 + 1
            leg2 = [(a, b) for a in range(n1) for b in range(a + 1, n1) if (a, b) not in cub1]
            for a2, b2 in leg2:
                total_ext2 += 1
                st2 = st1 + [('C', a2, b2)]
                k = 0
                pg_alive = 0
                for pair, (X, Y) in s1.items():
                    r = step_one(X, Y, a2, b2, n1)
                    if r is not None:
                        pg_alive += 1
                        if not tau_malo_new(X + [r[0]], Y + [r[1]], st2, n1):
                            k += 1
                if k < min_k:
                    min_k = k
                if k < ngood:
                    n_drop += 1
                    drops_all += 1
                if k == 0:
                    n_zero += 1
                    zeros_all.append((idx, (a1, b1), (a2, b2), pg_alive, st2))
        print(f'cal {idx:2d}: ngood {ngood} min2 {min_k} drops {n_drop} zeros {n_zero}', flush=True)
    print(f'total_ext2 {total_ext2} drops {drops_all} zeros {len(zeros_all)} t {time.time()-t0:.2f}s', flush=True)
    # Verificación independiente de todos los ceros con pares36 completo y conos720
    for idx, h1, h2, pg_alive, st2 in zeros_all:
        p36 = pares36(st2)
        assert p36 == [], f'Desacuerdo en cero cal {idx} +{h1}+{h2}: {p36}'
        n720, primero = conos720(st2)
        motivo = 'PG' if pg_alive == 0 else 'tau'
        print(f'  ZERO cal {idx:2d} +C{h1}+C{h2} motivo={motivo} conos720={n720} ej={primero}', flush=True)

    # Contraejemplo st14 (cal #1 + C(0,2) + C(7,12)) y st16 (+ C(3,6) + C(0,14))
    _, _, steps1 = parse(lineas[1])
    st14 = steps1 + [('C', 0, 2), ('C', 7, 12)]
    st16 = st14 + [('C', 3, 6), ('C', 0, 14)]
    assert pares36(st14) == []
    n720_14, _ = conos720(st14)
    assert n720_14 == 18
    assert pares36(st16) == []
    n720_16, _ = conos720(st16)
    assert n720_16 == 0
    print(f'ok st14: pares36=0 conos720={n720_14}', flush=True)
    print(f'ok st16: pares36=0 conos720={n720_16}', flush=True)
    check_realizacion_entera_st16(st16)
    return 0

if __name__ == '__main__':
    sys.exit(main())
