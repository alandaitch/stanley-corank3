"""E1: la franja 2m + 1 <= n <= 2m + 3 y los movimientos universales.

X: vectores que descarta el Lema 6 de INDUCCION.md (carga nm, V = 0, H3 > m o(n)).
Franja de m: los v de R_m(n) fuera de X, con 2m + 1 <= n <= 2m + 3.

Un v de la franja de m, con n columnas, queda cubierto si un movimiento lo lleva a
  - v' en R_m'(n') fuera de X, con 2 <= m' < m y n' >= 2m' + 1; o
  - v' en R_m(n') fuera de X, con 2m + 1 <= n' < n.

Movimientos, en orden (todos universales, CONO.md, Lema B1):
  1  fila nula:       v' = (n, m - 1, H3, C, H, V).
  2  franja de h >= 2 filas: v' = (n, m - h, H3, C, H, V - t), 0 <= t <= min(V, n floor(h/2)).
  3  bloque genérico de ancho k <= 4 y alto m a la izquierda: v' = v - contenido, n' = n - k.
  4  fila nula y bloque: v' en R_{m-1}(n - k); v = v' + fila nula arriba + bloque de alto m.
  5  franja y bloque: v' = (n - k, m - h, ...) con la franja de h filas y t celdas a
     sobre las n - k columnas de v'.
Contenidos de bloque: bloques.Familia(bloques.GEN, m, 0, k, False).conteos.
Un conteo (#2w, #(w+a), #a, #w) da (dH3, dC, dH, dV) = (#2w, #(w+a), #w - #2w - #(w+a), #a - #(w+a)).

La región se calcula con numpy sobre la caja (H3, C, H, V). El modo control la compara
con induccion.region y repite los movimientos con un programa lento, sin numpy.

Uso:
  python3 teorema_f.py corre m [m ...]        tabla, residuo y diagnóstico eje1
  python3 teorema_f.py control_region m [m ...]          región numpy contra induccion.region y X contra lema6
  python3 teorema_f.py control_h3 MUESTRA n,m [n,m ...]  h3tabla contra induccion.h3max (MUESTRA 0: todos los (C, V))
  python3 teorema_f.py control_mov MAXRES m [m ...]      control lento de la muestra y del residuo (MAXRES 0: todo)
"""
import os
import sys
import time
import json

sys.dont_write_bytecode = True   # no escribir __pycache__ en el repositorio
SEG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos')
sys.path.insert(0, SEG)

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- región

def o_de(n):
    """El mayor entero <= n/3 con la paridad de n (Lema 6)."""
    return max(x for x in range(n // 3 + 1) if x % 2 == n % 2)


_h3 = {}


def h3tabla(n, m):
    """Tabla [C, V] -> h3max(n, m, C, V) de INDUCCION.md, §1; -1 si no está definido.
    Misma programación dinámica que induccion.h3max, para todos los (C, V) a la vez."""
    if (n, m) in _h3:
        return _h3[(n, m)]
    K = m * (m - 1) // 2
    L = 2 * K + 1
    NEG = -(10 ** 6)
    best = np.full((L, L), NEG, dtype=np.int64)
    best[0, 0] = 0
    items = [(c, v, (n - 2 * c - v) // 3) for c in range(m) for v in range(m - c) if n - 2 * c - v >= 0]
    for _ in range(m):
        new = np.full((L, L), NEG, dtype=np.int64)
        for c, v, val in items:
            if c >= L or v >= L:
                continue
            np.maximum(new[c:, v:], best[:L - c, :L - v] + val, out=new[c:, v:])
        best = new
    tab = best[::2, ::2]
    tab = np.where(tab >= 0, tab, -1)
    _h3[(n, m)] = tab
    return tab


def region_mask(n, m):
    """Máscaras R y X sobre la caja [H3, C, H, V] de (n, m). R: cotas (a) a (f). X: Lema 6."""
    K = m * (m - 1) // 2
    if n < 4 or m < 2:
        z = np.zeros((1, 1, 1, 1), bool)
        return z, z.copy()
    H3M, HM = n * m // 3, n * m // 2
    H3 = np.arange(H3M + 1, dtype=np.int32).reshape(-1, 1, 1, 1)
    C = np.arange(K + 1, dtype=np.int32).reshape(1, -1, 1, 1)
    H = np.arange(HM + 1, dtype=np.int32).reshape(1, 1, -1, 1)
    V = np.arange(K + 1, dtype=np.int32).reshape(1, 1, 1, -1)
    carga = 3 * H3 + 4 * C + 2 * H + 2 * V
    R = carga <= n * m                                            # (e)
    R &= (3 * H3 + C + H) <= n * (n - 1) // 2                     # (d)
    R &= (H3 >= 1) & (C >= 1)                                     # (a)
    R &= (C + V) <= K                                             # (b)
    R &= (2 * C + V) <= n * (m // 2)                              # (c)
    R &= H3 <= h3tabla(n, m).reshape(1, K + 1, 1, K + 1)          # (f)
    X = R & (carga == n * m) & (V == 0) & (H3 > m * o_de(n))
    return R, X


_rnox = {}


def rnox(n, m):
    """R_m(n) fuera de X."""
    if (n, m) not in _rnox:
        R, X = region_mask(n, m)
        _rnox[(n, m)] = R & ~X
    return _rnox[(n, m)]


class Blanco:
    """Consulta de una máscara 4D con índices fuera de la caja = False."""

    def __init__(self, mask):
        self.mask = mask
        self.shape = np.array(mask.shape, dtype=np.int64)
        self.flat = mask.ravel()
        self.st = np.array([int(np.prod(mask.shape[i + 1:])) for i in range(4)], dtype=np.int64)

    def get(self, idx):
        ok = np.all((idx >= 0) & (idx < self.shape), axis=1)
        out = np.zeros(len(idx), bool)
        if ok.any():
            out[ok] = self.flat[idx[ok] @ self.st]
        return out


def ventana(mask, T, Vext):
    """B[H3, C, H, x] = existe t en [0, min(x, T)] con mask[H3, C, H, x - t]; x en [0, Vext]."""
    a, b, c, kp = mask.shape
    cs = np.cumsum(mask, axis=3, dtype=np.int32)
    x = np.arange(Vext + 1)
    hi = np.minimum(x, kp - 1)
    lo = x - T - 1
    alto = np.take(cs, hi, axis=3)
    bajo = np.take(cs, np.clip(lo, 0, kp - 1), axis=3)
    bajo[..., lo < 0] = 0
    return (alto - bajo) > 0


# ---------------------------------------------------------------- contenidos

def contenidos(m):
    """k -> arreglo (N, 4) de contenidos (dH3, dC, dH, dV) de bloques genéricos de ancho k y alto m."""
    import bloques as bq
    out = {}
    for k in range(1, 5):
        cs = sorted(bq.Familia(bq.GEN, m, 0, k, False).conteos)
        out[k] = np.array([(D, W, w - D - W, a - W) for (D, W, a, w) in cs], dtype=np.int64).reshape(-1, 4)
    return out


def cubre(idx, estado, deltas, blanco, codigo):
    """Marca con codigo los v vivos (estado 0) con blanco[v - delta] para algún delta."""
    vivos = np.flatnonzero(estado == 0)
    if len(vivos) == 0 or len(deltas) == 0:
        return
    cur = idx[vivos]
    for j, d in enumerate(deltas):
        hit = blanco.get(cur - d)
        if hit.any():
            estado[vivos[hit]] = codigo
            vivos, cur = vivos[~hit], cur[~hit]
            if len(vivos) == 0:
                return


# ---------------------------------------------------------------- holguras

def holguras(v):
    n, m, H3, C, H, V = v
    K = m * (m - 1) // 2
    carga = 3 * H3 + 4 * C + 2 * H + 2 * V
    return {'b': K - C - V, 'c': n * (m // 2) - 2 * C - V, 'd': n * (n - 1) // 2 - 3 * H3 - C - H,
            'e': n * m - carga, 'f': int(h3tabla(n, m)[C, V]) - H3, 'h3max': int(h3tabla(n, m)[C, V])}


def eje1_no_llena(v):
    """eje1 con una fila 2 no llena: (n, m - 1, H3 - k, C, H - l, V) con 2k + l <= n - 2, (k, l) != (0, 0)."""
    n, m, H3, C, H, V = v
    B = Blanco(rnox(n, m - 1))
    for k in range(0, (n - 2) // 2 + 1):
        for l in range(0, n - 1 - 2 * k):
            if (k, l) == (0, 0):
                continue
            w = np.array([[H3 - k, C, H - l, V]])
            if B.get(w)[0]:
                return (k, l)
    return None


# ---------------------------------------------------------------- corrida

def corre(m, salida):
    t0 = time.time()
    K = m * (m - 1) // 2
    cont = contenidos(m)
    print(f'm={m}: contenidos de bloques por ancho {[len(cont[k]) for k in range(1, 5)]} '
          f'({time.time() - t0:.0f} s)', flush=True)
    filas = []
    residuo = []
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        R, X = region_mask(n, m)
        F = R & ~X
        idx = np.argwhere(F).astype(np.int64)           # columnas H3, C, H, V
        N = len(idx)
        nX = int(X.sum())
        estado = np.zeros(N, np.int8)
        # 1: fila nula
        if m - 1 >= 2:
            estado[Blanco(rnox(n, m - 1)).get(idx)] = 1
        # 2: franja de h filas
        for h in range(2, m - 1):
            vivos = np.flatnonzero(estado == 0)
            if len(vivos) == 0:
                break
            B = Blanco(ventana(rnox(n, m - h), n * (h // 2), K))
            hit = B.get(idx[vivos])
            estado[vivos[hit]] = 2
        # 3: bloque, mismo m, 2m + 1 <= n - k
        for k in range(1, 5):
            if n - k >= 2 * m + 1:
                cubre(idx, estado, cont[k], Blanco(rnox(n - k, m)), 3)
        # 4: fila nula y bloque, n - k >= 2(m - 1) + 1
        if m - 1 >= 2:
            for k in range(1, 5):
                if n - k >= 2 * (m - 1) + 1:
                    cubre(idx, estado, cont[k], Blanco(rnox(n - k, m - 1)), 4)
        # 5: franja y bloque, n - k >= 2(m - h) + 1
        for h in range(2, m - 1):
            for k in range(1, 5):
                if n - k < 2 * (m - h) + 1 or not (estado == 0).any():
                    continue
                vext = K - int(cont[k][:, 3].min()) if len(cont[k]) else K
                B = Blanco(ventana(rnox(n - k, m - h), (n - k) * (h // 2), max(vext, K)))
                cubre(idx, estado, cont[k], B, 5)
        cuenta = [int((estado == j).sum()) for j in range(6)]
        quedan, acum = [], N
        for j in range(1, 6):
            acum -= cuenta[j]
            quedan.append(acum)
        res = [(n, m) + tuple(int(x) for x in r) for r in idx[estado == 0]]
        residuo += res
        rng = np.random.default_rng(1000 * m + n)
        muestra = {}
        for j in range(1, 6):
            cand = np.flatnonzero(estado == j)
            if len(cand):
                sel = rng.choice(cand, size=min(15, len(cand)), replace=False)
                muestra[j] = [[n, m] + [int(x) for x in idx[s]] for s in sel]
        fila = {'m': m, 'n': n, 'R': int(R.sum()), 'X': nX, 'franja': N,
                'baja': cuenta[1:], 'quedan': quedan, 'residuo': len(res), 'muestra': muestra}
        filas.append(fila)
        print(f'm={m} n={n}: R={fila["R"]} X={nX} franja={N}; baja por movimiento {cuenta[1:]}; '
              f'quedan tras 1..5 {quedan} ({time.time() - t0:.0f} s)', flush=True)
        _rnox.clear()
    # residuo: holguras y eje1 con fila 2 no llena
    detalle = []
    for v in residuo:
        e1 = eje1_no_llena(v)
        detalle.append({'v': list(v), **holguras(v), 'eje1': None if e1 is None else list(e1)})
        _rnox.clear() if len(_rnox) > 8 else None
    n_e1 = sum(1 for d in detalle if d['eje1'] is not None)
    print(f'm={m}: residuo {len(residuo)}; eje1 con fila 2 no llena baja {n_e1} '
          f'({time.time() - t0:.0f} s)', flush=True)
    for d in detalle[:400]:
        print('  res', tuple(d['v']), {x: d[x] for x in ('b', 'c', 'd', 'e', 'f', 'h3max', 'eje1')}, flush=True)
    with open(salida, 'w') as f:
        json.dump({'m': m, 'filas': filas, 'residuo': detalle}, f)


# ---------------------------------------------------------------- control

def control_region(m, mmin=2):
    """region_mask contra induccion.region y X contra no_realizables.lema6,
    en las (n', m') que usa la corrida de m. Compara también h3tabla con induccion.h3max."""
    import induccion as ind
    import no_realizables as nr
    t0 = time.time()
    pares = [(n, mp) for mp in range(mmin, m + 1) for n in range(2 * m - 3, 2 * m + 4) if n >= 4]
    for (n, mp) in pares:
        R, X = region_mask(n, mp)
        mine = {(n, mp) + tuple(int(x) for x in r) for r in np.argwhere(R)}
        mineX = {(n, mp) + tuple(int(x) for x in r) for r in np.argwhere(X)}
        ref = set(ind.region(n, mp))
        refX = {v for v in ref if nr.lema6(v)}
        assert mine == ref, ('región distinta', n, mp, len(mine), len(ref))
        assert mineX == refX, ('X distinto', n, mp)
        print(f'control región n={n} m={mp}: {len(ref)} vectores iguales, X {len(refX)} igual '
              f'({time.time() - t0:.0f} s)', flush=True)


def control_h3(pares, muestra=None, semilla=7):
    import induccion as ind
    rng = np.random.default_rng(semilla)
    for (n, m) in pares:
        K = m * (m - 1) // 2
        tab = h3tabla(n, m)
        cv = [(C, V) for C in range(K + 1) for V in range(K + 1)]
        if muestra and len(cv) > muestra:
            cv = [cv[i] for i in rng.choice(len(cv), size=muestra, replace=False)]
        for C, V in cv:
            r = ind.h3max(n, m, C, V)
            assert (r if r is not None else -1) == tab[C, V], (n, m, C, V, r, tab[C, V])
        print(f'control h3max n={n} m={m}: {len(cv)} pares (C, V) iguales', flush=True)


_cont_py = {}


def cubierto_lento(v):
    """El primer movimiento que cubre v, o 0. Sin numpy: induccion.en_region y no_realizables.lema6."""
    import induccion as ind
    import no_realizables as nr
    import bloques as bq
    n, m, H3, C, H, V = v
    if m not in _cont_py:
        _cont_py[m] = {k: sorted(bq.Familia(bq.GEN, m, 0, k, False).conteos) for k in range(1, 5)}
    cont = _cont_py[m]

    def ok(w):
        return w[1] >= 2 and ind.en_region(w) and not nr.lema6(w)
    if ok((n, m - 1, H3, C, H, V)):
        return 1
    for h in range(2, m - 1):
        for t in range(0, min(V, n * (h // 2)) + 1):
            if ok((n, m - h, H3, C, H, V - t)):
                return 2
    for k in range(1, 5):
        if n - k >= 2 * m + 1:
            for (D, W, a, w) in cont[k]:
                if ok((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W))):
                    return 3
    for k in range(1, 5):
        if n - k >= 2 * (m - 1) + 1:
            for (D, W, a, w) in cont[k]:
                if ok((n - k, m - 1, H3 - D, C - W, H - (w - D - W), V - (a - W))):
                    return 4
    for h in range(2, m - 1):
        for k in range(1, 5):
            if n - k < 2 * (m - h) + 1:
                continue
            for (D, W, a, w) in cont[k]:
                x = V - (a - W)
                for t in range(0, min(x, (n - k) * (h // 2)) + 1):
                    if ok((n - k, m - h, H3 - D, C - W, H - (w - D - W), x - t)):
                        return 5
    return 0


def control_movimientos(m, max_residuo=None, semilla=3):
    """Repite con cubierto_lento la muestra de cubiertos y el residuo (o una muestra) de la corrida."""
    t0 = time.time()
    dat = json.load(open(os.path.join(AQUI, f'residuo_m{m}.json')))
    malos = 0
    nm = 0
    for fila in dat['filas']:
        for j, vs in fila['muestra'].items():
            for v in vs:
                r = cubierto_lento(tuple(v))
                nm += 1
                if r != int(j):
                    malos += 1
                    print('  DISTINTO cubierto', v, 'numpy', j, 'lento', r, flush=True)
    print(f'control lento m={m}: {nm} cubiertos de muestra, {malos} distintos ({time.time() - t0:.0f} s)', flush=True)
    res = [tuple(d['v']) for d in dat['residuo']]
    if max_residuo is not None and len(res) > max_residuo:
        rng = np.random.default_rng(semilla)
        res = [res[i] for i in sorted(rng.choice(len(res), size=max_residuo, replace=False))]
    malos_r = 0
    for v in res:
        r = cubierto_lento(v)
        if r != 0:
            malos_r += 1
            print('  DISTINTO residuo', v, 'lento', r, flush=True)
    print(f'control lento m={m}: {len(res)} vectores del residuo, {malos_r} cubiertos según el lento '
          f'({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'corre':
        for a in sys.argv[2:]:
            m = int(a)
            corre(m, os.path.join(AQUI, f'residuo_m{m}.json'))
    elif modo == 'control_region':
        for a in sys.argv[2:]:
            control_region(int(a))
    elif modo == 'control_h3':
        pares = [tuple(int(x) for x in a.split(',')) for a in sys.argv[3:]]
        control_h3(pares, muestra=int(sys.argv[2]) or None)
    elif modo == 'control_mov':
        mx = int(sys.argv[2])
        for a in sys.argv[3:]:
            control_movimientos(int(a), max_residuo=mx or None)
    else:
        print(__doc__)
