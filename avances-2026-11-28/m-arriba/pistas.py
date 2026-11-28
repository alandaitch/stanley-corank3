# Variantes de la construcción con pistas (exploración, sin prueba de terminación).
# Una pista es una cadena anclada en la fila completa de una unidad de L0.
# Sólo importa la suma por nivel de las etiquetas de las pistas: debe valer R^U_c.
# Variante A: cadenas de haz (haz.py). Variante B: pistas voraces antes de D'. Variante C: D' antes, pistas voraces después.
import sys
from bisect import bisect_left
sys.path.insert(0, "../pesos-uno-y-dos")
from haz import dprima_filas, etiquetas_haz, pisos_finos, anidan, pila_haz, verificar


def pistas_voraces(k, RU, free, u0):
    """Paga R^U_c con a lo sumo u0 etiquetas por nivel. Usa las filas libres más largas.
    Devuelve u0 cadenas o None. Modifica free."""
    niveles = []
    for need in RU:
        labs = []
        while need > 0:
            if len(labs) == u0 or not free: return None
            r = free[-1]
            if r <= need:
                free.pop(); labs.append(r); need -= r
            else:
                pos = bisect_left(free, need); del free[pos]; labs.append(need); need = 0
        niveles.append(sorted(labs, reverse=True))
    pistas = [[] for _ in range(u0)]
    for labs in niveles:
        for i, l in enumerate(labs):
            ch = pistas[i]
            if ch and not (ch[-1] > l or ch[-1] == l == k): return None
            if len(ch) != niveles.index(labs) and False: return None
            ch.append(l)
    # cada pista debe tener etiquetas en niveles consecutivos desde el primero
    for i, ch in enumerate(pistas):
        for c, labs in enumerate(niveles):
            if (i < len(labs)) != (c < len(ch)): return None
    return pistas


def pila_pistas(G, L0, variante):
    U = [p for p in L0 if G.w[p] == 1]
    X = [p for p in G.pts if p not in L0]
    k = len(X); KS = len(L0); nS = len(G.pts); u0 = len(U)
    haces = [[len(L) - 1 for L in G.lines if u in L and L != L0] for u in U]
    J = max([m for h in haces for m in h] + [1]) - 1
    RU = [sum(max(0, m - c) for h in haces for m in h) for c in range(1, J + 1)]
    ms = [len(L) - 1 for L in G.lines if L != L0 and not any(G.w[p] == 1 for p in L)]
    free = list(range(1, k)) + [k] * (KS - u0)
    if variante == "B":
        esp = pistas_voraces(k, RU, free, u0)
        if esp is None: return None, "pistas"
        normales, why = dprima_filas(k, ms, free)
        if normales is None: return None, "D': " + why
    else:
        normales, why = dprima_filas(k, ms, free)
        if normales is None: return None, "D': " + why
        esp = pistas_voraces(k, RU, free, u0)
        if esp is None: return None, "pistas"
    pf, why = pisos_finos(nS, k, normales, esp)
    if pf is None: return None, why
    pisos = [(2, [2*w - (1 if t == 'e' else 0) for w, t, i in piso]) for piso in pf]
    for a, b in zip(pisos, pisos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    if any(len(c) < 2 for _, c in pisos): return None, "piso de una parte"
    return pisos, "ok"


def pila_mejor(G, L0):
    """Prueba A, B y C. Devuelve (pisos, variante) o (None, motivos)."""
    motivos = []
    for v in "ABC":
        pisos, why = pila_haz(G, L0) if v == "A" else pila_pistas(G, L0, v)
        if pisos is not None and verificar(G, pisos)[0]:
            return pisos, v
        motivos.append(v + ":" + why)
    return None, " ".join(motivos)
