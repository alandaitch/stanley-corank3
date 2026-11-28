"""Catalogo de matroides simples de rango 3: (cantidad de puntos, lineas con >= 3 puntos)."""
MATROIDS = {
    "U34": (4, []),
    "U35": (5, []),
    "U36": (6, []),
    "K4": (6, [(0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5)]),
    "W3": (6, [(0, 1, 3), (1, 2, 4), (0, 2, 5)]),            # whirl de rango 3
    "FANO": (7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]),
    "NONFANO": (7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6)]),
    "P7": (7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), ]),
    "FANO-PT": (6, [(0, 3, 4), (0, 5, 6), (3, 5, 1), (4, 6, 1)]),
    "AG23": (9, [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (1, 5, 6), (2, 3, 7), (0, 5, 7), (1, 3, 8), (2, 4, 6)]),
}
# FANO-PT usa etiquetas no consecutivas; se renumera
def _renum(m, lines):
    pts = sorted({p for L in lines for p in L})
    mp = {p: i for i, p in enumerate(pts)}
    return (len(pts), [tuple(mp[p] for p in L) for L in lines])
MATROIDS["FANO-PT"] = _renum(*MATROIDS["FANO-PT"])
