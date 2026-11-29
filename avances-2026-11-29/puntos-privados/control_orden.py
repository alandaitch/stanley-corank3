# Control del ataque al orden de exponentes. No prueba la existencia general.
# Sí certifica, con aritmética exacta del modelo formal, el sistema de 13 puntos.
import itertools, sys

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

def dos_libres():
    """El único calendario con dos libres y alguna cabeza es una sola terna."""
    vistos = []
    def rec(steps, cub, nf, nh):
        if nf == 2 and nh >= 1:
            vistos.append(list(steps))
        if nh >= 3:
            return
        idx = len(steps)
        if nf < 2:
            steps.append(('L',))
            rec(steps, cub, nf + 1, nh)
            steps.pop()
        if nh < 3 and nf >= 2:
            for a in range(idx):
                for b in range(a + 1, idx):
                    if (a, b) in cub:
                        continue
                    extra = [(a, b), (a, idx), (b, idx)]
                    for p in extra:
                        cub.add(p)
                    steps.append(('C', a, b))
                    rec(steps, cub, nf, nh + 1)
                    steps.pop()
                    for p in extra:
                        cub.remove(p)
    rec([], set(), 0, 0)
    bien = 0
    for steps in vistos:
        frees = [i for i, st in enumerate(steps) if st[0] == 'L']
        for perm in itertools.permutations(range(2)):
            exp = {f: e for f, e in zip(frees, perm)}
            built = build(steps, exp)
            if built is not None and pg_formal(*built) and not tau_malo(*built, steps):
                bien += 1
    ok = len(vistos) == 1 and bien == 2
    print(f"{'ok' if ok else 'FALLO'} dos libres: calendarios {len(vistos)}, "
          f"órdenes con Lema 8 {bien}", flush=True)
    return ok

def lema8_hasta(maxh, esperados):
    """Todo calendario de 3 libres y a lo sumo maxh cabezas cumple el Lema 8."""
    perms = list(itertools.permutations(range(3)))
    sistemas = 0
    sin = 0
    def rec(steps, cub, nf, nh):
        nonlocal sistemas, sin
        if nf == 3 and nh >= 1:
            sistemas += 1
            frees = [i for i, st in enumerate(steps) if st[0] == 'L']
            sirve = False
            for perm in perms:
                exp = {f: e for f, e in zip(frees, perm)}
                built = build(steps, exp)
                if built is None or not pg_formal(*built):
                    continue
                if not tau_malo(*built, steps):
                    sirve = True
                    break
            if not sirve:
                sin += 1
        if nf == 3 and nh == maxh:
            return
        idx = nf + nh
        if nf < 3:
            steps.append(('L',))
            rec(steps, cub, nf + 1, nh)
            steps.pop()
        if nh < maxh and nf >= 2:
            for a in range(idx):
                for b in range(a + 1, idx):
                    if (a, b) in cub:
                        continue
                    extra = [(a, b), (min(a, idx), max(a, idx)), (min(b, idx), max(b, idx))]
                    for p in extra:
                        cub.add(p)
                    steps.append(('C', a, b))
                    rec(steps, cub, nf, nh + 1)
                    steps.pop()
                    for p in extra:
                        cub.remove(p)
    rec([], set(), 0, 0)
    ok = sistemas == esperados and sin == 0
    print(f"{'ok' if ok else 'FALLO'} 3 libres, ≤{maxh} cabezas: "
          f"calendarios {sistemas} (esperado {esperados}), sin orden del Lema 8 {sin}",
          flush=True)
    return ok

PASOS5 = [
    ('L',), ('L',), ('L',),
    ('C', 0, 1), ('C', 0, 2), ('C', 2, 3), ('C', 3, 4),
    ('C', 0, 6), ('C', 4, 7), ('C', 1, 8), ('C', 5, 7),
]

def ejemplo_cinco():
    """Un calendario de 8 cabezas con exactamente un orden vivo, y ese orden pasa τ."""
    perms = list(itertools.permutations(range(3)))
    vivos = []
    for perm in perms:
        exp = {0: perm[0], 1: perm[1], 2: perm[2]}
        built = build(PASOS5, exp)
        if built is not None and pg_formal(*built) and not tau_malo(*built, PASOS5):
            vivos.append(perm)
    from control_cc import colocar, chequea
    from fractions import Fraction as F
    perm = vivos[0] if vivos else (1, 2, 0)
    Ts = {}
    k = 0
    for i, st in enumerate(PASOS5):
        if st[0] == 'C':
            Ts[i] = F(1, 20 ** (k + 1))
            k += 1
    ap = colocar(PASOS5, {0: perm[0], 1: perm[1], 2: perm[2]}, Ts, base=5)
    geo = False
    if ap is not None:
        geo = chequea(ap, PASOS5, 'cinco malos', pesos=False)
    ok = vivos == [(1, 2, 0)] and geo
    print(f"{'ok' if ok else 'FALLO'} ejemplo de 5 órdenes malos, vivo {vivos}", flush=True)
    return ok

PASOS_CONTRA = [
    ('L',), ('L',), ('L',),
    ('C', 0, 1), ('C', 2, 3), ('C', 0, 2), ('C', 4, 5),
    ('C', 1, 6), ('C', 2, 7), ('C', 3, 8), ('C', 7, 9), ('C', 4, 10),
]

def contraejemplo():
    """3 libres y 9 cabezas: la última cabeza mata los 6 órdenes a la vez."""
    cub = set()
    legal = True
    for i, st in enumerate(PASOS_CONTRA):
        if st[0] != 'C':
            continue
        a, b = st[1], st[2]
        pares = [tuple(sorted(p)) for p in ((a, b), (a, i), (b, i))]
        if any(p in cub for p in pares):
            legal = False
        cub.update(pares)
    vivos_pref = []
    vivos_fin = []
    for perm in itertools.permutations(range(3)):
        exp = {0: perm[0], 1: perm[1], 2: perm[2]}
        pref = PASOS_CONTRA[:11]
        bp = build(pref, exp)
        if bp is not None and pg_formal(*bp) and not tau_malo(*bp, pref):
            vivos_pref.append(perm)
        bf = build(PASOS_CONTRA, exp)
        if bf is not None and pg_formal(*bf):
            vivos_fin.append(perm)
    ok = legal and len(vivos_pref) == 6 and vivos_fin == []
    print(f"{'ok' if ok else 'FALLO'} contraejemplo 9 cabezas: "
          f"legal {legal} órdenes vivos en el prefijo {len(vivos_pref)} "
          f"vivos al final {vivos_fin}", flush=True)
    return ok

def main():
    fallas = 0
    fallas += not clasificar_13()
    fallas += not dos_libres()
    fallas += not lema8_hasta(6, 36640)
    fallas += not ejemplo_cinco()
    fallas += not contraejemplo()
    print(f"fallas {fallas}")
    return fallas

if __name__ == '__main__':
    sys.exit(main())
