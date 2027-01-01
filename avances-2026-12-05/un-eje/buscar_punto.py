# Busqueda exhaustiva de pilas de 1 eje en un punto de pesos, con el buscador de otra IA (ordenes de clases libres y exactos).
# Recorre ordenes de borrado por formas: (1) R solo; (2) una lista ordenada de puntos de L y despues R;
# (3) hasta MAXI puntos de L intercalados en un orden de R. Para cada forma prueba todos los ordenes. Corta en la primera pila.
# "No hallada" en una forma es exacto para esa forma (el buscador es exacto para cada orden de borrado).
# Uso: python3 buscar_punto.py CI 'PESOS_JSON' [MAXI] [TOPE_SEG]
import sys, os, json, itertools, time
import uneje_lib as U
from gp5_4_ag_buscar import search_sigma
from gp5_4_ag_lib import check_1axis, full_check_1axis

def truncar(g, orden):
    Q = set(g.points); out = []
    for p in orden:
        if not g.rank3(Q): break
        out.append(p); Q.discard(p)
    return tuple(out) if not g.rank3(Q) else None

if __name__ == "__main__":
    ci = int(sys.argv[1]); a = json.loads(sys.argv[2]); maxi = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    tope = float(sys.argv[4]) if len(sys.argv) > 4 else 1800
    g, _, _ = U.geo(ci); t0 = time.time(); fail = set(); vistos = set(); n = 0
    def probar(orden, forma):
        global n
        t = truncar(g, orden)
        if t is None or t in vistos: return False
        vistos.add(t); n += 1
        st = search_sigma(g, a, list(t), fail)
        if st is None: return False
        ok, msg = check_1axis(g, a, st); assert ok, msg
        if sum(a.values()) <= 110: ok, msg = full_check_1axis(g, a, st); assert ok, msg
        print("PILA HALLADA (forma %s): orden %s" % (forma, list(t)), flush=True)
        for q, pi in st: print("   ", q, [sorted(c) for c in pi], flush=True)
        return True
    L = list(g.L); R = list(g.R); hall = False
    for forma in ("R", "LR", "intercalada"):
        cnt0 = n
        if forma == "R":
            for s in itertools.permutations(R):
                if probar(list(s), forma): hall = True; break
        elif forma == "LR":
            for p in range(1, len(L) + 1):
                for P in itertools.permutations(L, p):
                    for s in itertools.permutations(R):
                        if probar(list(P) + list(s), forma): hall = True; break
                        if time.time() - t0 > tope: break
                    if hall or time.time() - t0 > tope: break
                if hall or time.time() - t0 > tope: break
        else:
            for p in range(1, maxi + 1):
                for P in itertools.permutations(L, p):
                    for s in itertools.permutations(R):
                        for pos in itertools.combinations_with_replacement(range(1, len(R)), p):
                            if probar(U.intercalar(list(P), list(s), list(pos)), forma): hall = True; break
                        if hall or time.time() - t0 > tope: break
                    if hall or time.time() - t0 > tope: break
                if hall or time.time() - t0 > tope: break
        print("forma %s: %d ordenes probados%s; %.0f s" % (forma, n - cnt0, " (CORTADO por tope)" if time.time() - t0 > tope else "", time.time() - t0), flush=True)
        if hall or time.time() - t0 > tope: break
    if not hall: print("NO HALLADA en las formas recorridas", flush=True)
