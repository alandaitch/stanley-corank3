"""Vectores que ninguna configuración tiene (INDUCCION.md, Lemas 5, 6 y 7).

motivo(v) da el lema que descarta el vector v = (n, m, H3, C, H, V), o None.

- Lema 5: v5 = (10, 9, 7, 17, 0, 0). La prueba es a mano.
- Lema 6: carga nm y V = 0. Entonces H3 <= m·o, con o el mayor entero <= n/3
  con la paridad de n. El lema descarta v si H3 > m·o.
- Lema 7: la cota (g), del lado de Q. Cada q de Q tiene d_q rectas (2,2), e_q (3,1),
  h_q (2,1) y v_q (1,2). Son disjuntas fuera de q. Así:
      2d_q + e_q + h_q + 2v_q <= m      (en T)
      d_q + 2e_q + h_q <= n - 1         (en Q)
  Además sum d_q = 2C, sum e_q = 3H3, sum h_q = 2H y sum v_q = V.
  El lema descarta v si no hay tales enteros. cumple_g los busca por programación dinámica.
"""
from functools import lru_cache

V5 = (10, 9, 7, 17, 0, 0)


def lema6(v):
    """True si el Lema 6 descarta v."""
    n, m, H3, C, H, V = v
    if 3 * H3 + 4 * C + 2 * H + 2 * V != n * m or V != 0:
        return False
    o = max(x for x in range(n // 3 + 1) if x % 2 == n % 2)
    return H3 > m * o


def cumple_g(v):
    """True si hay enteros d_q, e_q, h_q, v_q que cumplen la cota (g)."""
    n, m, H3, C, H, V = v
    tipos = [(d, e, h, w)
             for d in range(m // 2 + 1) for e in range(m + 1) for h in range(m + 1) for w in range(m // 2 + 1)
             if 2 * d + e + h + 2 * w <= m and d + 2 * e + h <= n - 1]
    dmax = max(t[0] for t in tipos)
    emax = max(t[1] for t in tipos)
    hmax = max(t[2] for t in tipos)
    wmax = max(t[3] for t in tipos)

    @lru_cache(None)
    def f(k, D, E, Hh, W):
        """¿k puntos de Q reparten D, E, Hh y W?"""
        if k == 0:
            return (D, E, Hh, W) == (0, 0, 0, 0)
        if D > k * dmax or E > k * emax or Hh > k * hmax or W > k * wmax:
            return False
        return any(d <= D and e <= E and h <= Hh and w <= W and f(k - 1, D - d, E - e, Hh - h, W - w)
                   for d, e, h, w in tipos)

    return f(n, 2 * C, 3 * H3, 2 * H, V)


def motivo(v):
    """El lema que descarta v, o None."""
    if v == V5:
        return 'Lema 5'
    if lema6(v):
        return 'Lema 6'
    if not cumple_g(v):
        return 'Lema 7'
    return None
