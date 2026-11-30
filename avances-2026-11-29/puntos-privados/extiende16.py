# Extiende los calendarios que matan la antidiagonal con una cabeza más
# y cuenta cuántos de los 36 pares (α, β) cumplen el Lema 8'.
# Si alguno queda en cero, prueba los 720 órdenes de seis exponentes distintos.
import itertools, sys
from control_orden import add, smul, E, lead_sign, tau_malo, D

PERMS = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]

def build_xy(steps, ax, ay):
    X = []; Y = []; nf = 0
    for i, st in enumerate(steps):
        if st[0] == 'L':
            X.append(E({ax[nf]: 1})); Y.append(E({ay[nf]: -1})); nf += 1
            continue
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
                    chosen = (j, k, num)
        if chosen is None:
            return None
        j, k, num = chosen
        beta = ({0, 1, 2} - {j, k}).pop()
        eb = (-D[beta][0], -D[beta][1])
        vx = add(X[p], smul(num, D[j][0]))
        vy = add(Y[p], smul(num, D[j][1]))
        X.append(add(vx, smul(E(t={i: 1}), eb[0])))
        Y.append(add(vy, smul(E(t={i: 1}), eb[1])))
    m = len(X)
    for a in range(m):
        for b in range(a + 1, m):
            if (add(X[a], X[b], -1) == E() or add(Y[a], Y[b], -1) == E()
                    or add(add(X[a], Y[a], -1), add(X[b], Y[b], -1), -1) == E()):
                return None
    if tau_malo(X, Y, steps):
        return None
    return True

def pares36(steps):
    buenos = []
    for ia, ax in enumerate(PERMS):
        for ib, ay in enumerate(PERMS):
            if build_xy(steps, ax, ay):
                buenos.append((ia, ib))
    return buenos

def cubiertos(steps):
    cub = set()
    for i, st in enumerate(steps):
        if st[0] != 'C':
            continue
        a, b = st[1], st[2]
        for u, v in ((a, b), (a, i), (b, i)):
            cub.add((u, v) if u < v else (v, u))
    return cub

def legales(steps):
    cub = cubiertos(steps)
    n = len(steps)
    return [(a, b) for a in range(n) for b in range(a + 1, n) if (a, b) not in cub]

def parse(line):
    parts = line.split()
    ngood = int(parts[0])
    pares = []
    steps = []
    for tok in parts[1:]:
        if tok == 'L':
            steps.append(('L',))
        elif tok.startswith('C'):
            a, b = tok[1:].split(',')
            steps.append(('C', int(a), int(b)))
        else:
            ia, ib = tok.split(',')
            pares.append((int(ia), int(ib)))
    return ngood, pares, steps

def conos720(steps):
    """Asigna a (x0,x1,x2,y0,y1,y2) una permutación de 0..5. Devuelve cuántos sirven."""
    n = 0
    for perm in itertools.permutations(range(6)):
        ax, ay = perm[:3], perm[3:]
        if build_xy(steps, ax, ay):
            n += 1
            if n == 1:
                primero = perm
    return n, (primero if n else None)

def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else '/tmp/los16.txt'
    lineas = [ln for ln in open(ruta) if ln.strip() and ln[0].isdigit()]
    print(f'calendarios {len(lineas)}', flush=True)
    peor = 99
    ceros = []
    for idx, ln in enumerate(lineas):
        ngood, pares, steps = parse(ln)
        recomputo = pares36(steps)
        if len(recomputo) != ngood or sorted(recomputo) != sorted(pares):
            print(f'  DESACUERDO {idx}: archivo {ngood} {pares} python {recomputo}', flush=True)
        ext_min = 99
        ext_cero = None
        for a, b in legales(steps):
            st = steps + [('C', a, b)]
            buenos = pares36(st)
            if len(buenos) < ext_min:
                ext_min = len(buenos)
            if len(buenos) == 0 and ext_cero is None:
                ext_cero = (a, b, st)
        print(f'{idx} puntos {len(steps)} pares {ngood} peor extensión {ext_min} '
              f'cabezas legales {len(legales(steps))}', flush=True)
        if ext_min < peor:
            peor = ext_min
        if ext_cero is not None:
            ceros.append((idx, ext_cero))
    print(f'peor extensión entre los 36 pares: {peor}', flush=True)
    if not ceros:
        print('ninguna extensión de una cabeza mata los 36 pares', flush=True)
        return 0
    print(f'extensiones con 0 pares: {len(ceros)}', flush=True)
    for idx, (a, b, st) in ceros:
        n, primero = conos720(st)
        print(f'  calendario {idx} cabeza C({a},{b}): conos de 6 exponentes distintos {n}'
              + (f' ejemplo {primero}' if primero else ''), flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main())
