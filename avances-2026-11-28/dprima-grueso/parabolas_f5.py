# Ejemplos grandes del Teorema F5: la parábola y = x^2 en AG(2,q) como arco.
# Unidades: direcciones secantes (pendientes finitas). Dobles: la parábola y, si se pide, la dirección vertical.
import sys, time
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from f5 import hipotesis_F5, pila_F5
from perfiles import bprima
for q in [5, 7, 11, 13]:
    P, lines = pg_lines(q); idx = {p: i for i, p in enumerate(P)}
    X = [idx[(1, a, (a*a) % q)] for a in range(q)]
    pend = [idx[(0, 1, b)] for b in range(q)]       # dirección (1, b): pendiente b
    vert = idx[(0, 0, 1)]
    for conT in (False, True):
        pts = X + pend + ([vert] if conT else [])
        w = {p: 2 for p in X}; w.update({p: 1 for p in pend})
        if conT: w[vert] = 2
        G = Geo(pts, restrict(pts, lines), w)
        L0 = hipotesis_F5(G); t = time.time()
        ok = check_ideal(stack_ideal(pila_F5(G, L0)), target_h(G))
        ws = sorted((G.wl(L) for L in G.lines), reverse=True)
        print("q=%d vertical_doble=%s n=%d K=%d b'=%d resultado=%s (%.1fs)" %
              (q, conT, G.n, G.wl(L0), bprima(G.n, ws[0], [x for x in ws[1:] if x >= 3]), ok, time.time()-t), flush=True)
