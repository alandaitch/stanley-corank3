"""Censo de posición general formal: 3 libres, a lo sumo MAXH cabezas, los 6 órdenes.

No entra en el Lema 8 (no mira los τ). El registro control_censo3.log es la corrida
con MAXH=8: 15199840 calendarios, ninguno con los 6 órdenes malos.
Regenerarla tarda unos quince minutos.
"""
import time, sys
NF = 3
MAXH = int(sys.argv[1]) if len(sys.argv) > 1 else 5
W = NF + MAXH
D = ((-1, 0), (0, -1), (1, 1))
PERMS = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]

def lead(s, t):
    for i in range(NF - 1, -1, -1):
        v = s[i]
        if v:
            return 1 if v > 0 else -1
    for v in t:
        if v:
            return 1 if v > 0 else -1
    return 0

def same(a, b):
    return a == b

def dxy_same(x1, y1, x2, y2):
    s1, t1 = x1
    u1, v1 = y1
    s2, t2 = x2
    u2, v2 = y2
    for i in range(NF):
        if s1[i] - u1[i] != s2[i] - u2[i]:
            return False
    for i in range(W):
        if t1[i] - v1[i] != t2[i] - v2[i]:
            return False
    return True

def choca(pt, pts):
    x, y = pt
    for ox, oy in pts:
        if x == ox or y == oy or dxy_same(x, y, ox, oy):
            return True
    return False

def _T(idx, c):
    t = [0] * W
    t[idx] = c
    return t

def _add(a, b):
    return tuple(x + y for x, y in zip(a, b))

def _sub(a, b):
    return tuple(x - y for x, y in zip(a, b))

def coloca(p, q, pts, idx):
    (sx1, tx1), (sy1, ty1) = pts[p]
    (sx2, tx2), (sy2, ty2) = pts[q]
    dxs, dxt = _sub(sx2, sx1), _sub(tx2, tx1)
    dys, dyt = _sub(sy2, sy1), _sub(ty2, ty1)
    sx = lead(dxs, dxt)
    sy = lead(dys, dyt)
    sd = lead(_sub(dxs, dys), _sub(dxt, dyt))
    if sx == 0 or sy == 0 or sd == 0:
        return None
    if sx > 0 > sy:
        return (sx1, tuple(_add(tx1, _T(idx, -1)))), (sy2, tuple(_add(ty2, _T(idx, -1))))
    if sy > 0 > sx:
        return (sx2, tuple(_add(tx2, _T(idx, -1)))), (sy1, tuple(_add(ty1, _T(idx, -1))))
    if sy > 0 and sx > 0 and sd < 0:
        return (sx2, tuple(_add(tx2, _T(idx, 1)))), (_add(sy1, dxs), _add(_add(ty1, dxt), (0,) * W))
    if sx > 0 and sy > 0 and sd > 0:
        return (_add(_sub(sx1, sy1), sy2), _add(_sub(tx1, ty1), ty2)), (sy2, tuple(_add(ty2, _T(idx, 1))))
    if sx < 0 and sd > 0:
        return (sx1, tuple(_add(tx1, _T(idx, 1)))), (_add(sy2, _sub(sx1, sx2)), _add(ty2, _sub(tx1, tx2)))
    if sy < 0 and sd < 0:
        return (_add(_sub(sx2, sy2), sy1), _add(_sub(tx2, ty2), ty1)), (sy1, tuple(_add(ty1, _T(idx, 1))))
    return None

hist = [0] * 7
ejemplos = {}
# pares de órdenes en los que un libre es la mediana de los tres exponentes
PARES_MEDIANA = ((0, 5), (2, 3), (1, 4))  # libre 1, libre 0, libre 2 en PERMS
sin_par = 0
vistos = 0
t0 = time.time()

def rec(nf, nh, cubiertos, estados, pasos):
    global vistos
    if nf == NF and nh >= 1:
        malos = sum(s is None for s in estados)
        hist[malos] += 1
        vistos += 1
        if malos not in ejemplos:
            muertos = tuple(i for i, s in enumerate(estados) if s is None)
            ejemplos[malos] = (list(pasos), muertos)
        vivo = [s is not None for s in estados]
        if not any(vivo[i] and vivo[j] for i, j in PARES_MEDIANA):
            global sin_par
            sin_par += 1
        if vistos % 500000 == 0:
            print(f"  {vistos} sistemas, hist {hist}, {time.time()-t0:.1f}s", flush=True)
    if nf == NF and nh == MAXH:
        return
    idx = nf + nh
    if nf < NF:
        nuevos = []
        for pi, perm in enumerate(PERMS):
            st = estados[pi]
            if st is None:
                nuevos.append(None)
                continue
            e = perm[nf]
            sx = [0] * NF; sx[e] = 1
            sy = [0] * NF; sy[e] = -1
            tx = [0] * W; ty = [0] * W
            pt = ((tuple(sx), tuple(tx)), (tuple(sy), tuple(ty)))
            if choca(pt, st):
                nuevos.append(None)
            else:
                nuevos.append(st + [pt])
        pasos.append(('L',))
        rec(nf + 1, nh, cubiertos, nuevos, pasos)
        pasos.pop()
    if nh < MAXH and nf >= 2:
        for a in range(idx):
            for b in range(a + 1, idx):
                if (a, b) in cubiertos:
                    continue
                nuevos = []
                for pi in range(6):
                    st = estados[pi]
                    if st is None:
                        nuevos.append(None)
                        continue
                    pt = coloca(a, b, st, idx)
                    if pt is None or choca(pt, st):
                        nuevos.append(None)
                    else:
                        nuevos.append(st + [pt])
                nuevos_pares = [(a, b), (a, idx) if a < idx else (idx, a), (b, idx) if b < idx else (idx, b)]
                for p in nuevos_pares:
                    cubiertos.add(p)
                pasos.append(('C', a, b))
                rec(nf, nh + 1, cubiertos, nuevos, pasos)
                pasos.pop()
                for p in nuevos_pares:
                    cubiertos.remove(p)

rec(0, 0, set(), [[] for _ in range(6)], [])
print(f"MAXH {MAXH}: sistemas {vistos} hist {hist} sin par mediana {sin_par} t {time.time()-t0:.1f}s")
for k in sorted(ejemplos):
    pasos, muertos = ejemplos[k]
    print(f" ejemplo {k} malos perms {muertos}")
    print(f"  pasos {pasos}")
