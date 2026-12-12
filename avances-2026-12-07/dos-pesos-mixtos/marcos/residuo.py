"""Residuo de (B): vectores de la franja sin movimiento universal a un v' cubierto del blanco.

Movimientos (CONO.md, §3.5), con ancho de bloque k <= KMAX:
  1  fila nula: (n, m - 1).
  2  franja de h filas, 2 <= h <= m - 2: (n, m - h), V - t, t <= min(V, n floor(h/2)).
  3  bloque: (n - k, m), v - delta, con n - k >= 2m + 1.
  4  fila nula y bloque: (n - k, m - 1), v - delta, con n - k >= 2(m - 1) + 1.
  5  franja y bloque: (n - k, m - h), v - delta - (0, 0, 0, t), t <= (n - k) floor(h/2),
     n - k >= 2(m - h) + 1.
Cubierto: m' < m con n' >= 2m' + 1, o m' = m con 2m + 1 <= n' < n. Siempre m' >= 2.
El blanco es una función (n', m') -> (máscara 4D booleana, desplazamiento): v está si máscara[v + desplazamiento]."""
import numpy as np
import bloques2


class Blanco:
    def __init__(self, mask, off=(0, 0, 0, 0)):
        self.off = np.array(off, dtype=np.int64)
        self.mask = mask
        self.shape = np.array(mask.shape, dtype=np.int64)
        self.flat = mask.ravel()
        self.st = np.array([int(np.prod(mask.shape[i + 1:])) for i in range(4)], dtype=np.int64)

    def get(self, idx):
        idx = idx + self.off
        ok = np.all((idx >= 0) & (idx < self.shape), axis=1)
        out = np.zeros(len(idx), bool)
        if ok.any():
            out[ok] = self.flat[idx[ok] @ self.st]
        return out


def ventana(mask, T):
    """W[H3, C, H, x] = existe t en [0, min(x, T)] con mask[H3, C, H, x - t].
    La última dimensión crece en T: x llega hasta V_max + T."""
    a, b, c, kp = mask.shape
    ext = np.zeros((a, b, c, kp + T), bool)
    ext[..., :kp] = mask
    cs = np.cumsum(ext, axis=3, dtype=np.int32)
    x = np.arange(kp + T)
    lo = x - T - 1
    bajo = np.take(cs, np.clip(lo, 0, kp + T - 1), axis=3)
    bajo[..., lo < 0] = 0
    return (cs - bajo) > 0


def cubre(idx, estado, deltas, B, codigo):
    vivos = np.flatnonzero(estado == 0)
    if len(vivos) == 0 or len(deltas) == 0:
        return
    cur = idx[vivos]
    for d in deltas:
        hit = B.get(cur - d)
        if hit.any():
            estado[vivos[hit]] = codigo
            vivos, cur = vivos[~hit], cur[~hit]
            if len(vivos) == 0:
                return


def corre(m, n, inicio, blanco, kmax=4, movs=(1, 2, 3, 4, 5), cont=None):
    """inicio: arreglo (N, 4) de (H3, C, H, V). blanco(n', m') -> máscara 4D.
    Devuelve estado: 0 = residuo, j = primer movimiento que cubre."""
    idx = np.asarray(inicio, dtype=np.int64).reshape(-1, 4)
    estado = np.zeros(len(idx), np.int8)
    if cont is None:
        cont = bloques2.contenidos(m, kmax)
    cont = {k: cont[k].astype(np.int64) for k in range(1, kmax + 1)}
    if 1 in movs and m - 1 >= 2:
        v = np.flatnonzero(estado == 0)
        estado[v[Blanco(*blanco(n, m - 1)).get(idx[v])]] = 1
    if 2 in movs:
        for h in range(2, m - 1):
            v = np.flatnonzero(estado == 0)
            if len(v) == 0:
                break
            mk, of = blanco(n, m - h)
            B = Blanco(ventana(mk, n * (h // 2)), of)
            estado[v[B.get(idx[v])]] = 2
    if 3 in movs:
        for k in range(1, kmax + 1):
            if n - k >= 2 * m + 1:
                cubre(idx, estado, cont[k], Blanco(*blanco(n - k, m)), 3)
    if 4 in movs and m - 1 >= 2:
        for k in range(1, kmax + 1):
            if n - k >= 2 * (m - 1) + 1:
                cubre(idx, estado, cont[k], Blanco(*blanco(n - k, m - 1)), 4)
    if 5 in movs:
        for h in range(2, m - 1):
            for k in range(1, kmax + 1):
                if n - k < 2 * (m - h) + 1 or not (estado == 0).any():
                    continue
                mk, of = blanco(n - k, m - h)
                B = Blanco(ventana(mk, (n - k) * (h // 2)), of)
                cubre(idx, estado, cont[k], B, 5)
    return estado
