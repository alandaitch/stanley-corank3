# Variante V1: D' sobre las rectas de S con floor(K/2)+extra filas completas, marcas libres y arena.
import sys
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from haz import dprima_filas, anidan
from arena import marcar, pila_arena, datos_arena

def pila_v1(G, L0, extra=0):
    d = datos_arena(G, L0); x = d["x"]; F = d["K"] // 2 + extra
    free = list(range(1, x)) + [x] * F
    ch, why = dprima_filas(x, d["ms"], free)
    if ch is None: return None, "D': " + why
    m = marcar(ch, d["gamma"], x)
    if m is None: return None, "marcas"
    pisos, why = pila_arena(d["n"], d["K"], x, ch, m, d["bO"], d["bE"])
    if pisos is None: return None, why
    for a, b in zip(pisos, pisos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    return pisos, "ok"

def mejor_v1(G, L0, verificar=True):
    motivos = []
    for extra in range(0, 4):
        pisos, why = pila_v1(G, L0, extra)
        if pisos is not None:
            if not verificar or check_ideal(stack_ideal(pisos), target_h(G))[0]: return pisos, extra
            why = "verificador"
        motivos.append("%d:%s" % (extra, why))
    return None, " ".join(motivos)

if __name__ == "__main__":
    # los dos contraejemplos a los sistemas de pistas
    q = 7; P, lines = pg_lines(q)
    pts = [0, 47, 51, 9, 29, 18, 27, 38, 53, 35, 3, 48, 22, 56, 41]; U = [0, 9, 18, 27, 29, 47, 51]
    L0p = [0, 9, 18, 27, 29, 38, 47, 51]
    w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
    G = Geo(pts, restrict(pts, lines), w); L0 = [L for L in G.lines if set(L0p) <= L][0]
    print("PG(2,7) n=23:", [(e, pila_v1(G, L0, e)[1]) for e in range(3)])
    r = mejor_v1(G, L0); print("  ", r[1], r[0])
