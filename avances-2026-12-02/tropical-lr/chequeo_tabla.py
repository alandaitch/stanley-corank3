# Chequeo directo de tabla_realizaciones.json con el Lema CR, sin z3 ni arreglo.py.
# Por fila: (1) apices en posicion general; (2) altura de cada recta de R por la formula de CR, y concurrencia de las ternas;
# (3) alturas iguales <=> misma fusion; (4) cruces de rectas distintas en puntos distintos; (5) condicion (W) para todo S.
import json, itertools
T = json.load(open("tabla_realizaciones.json"))
mal = 0
for e in T:
    ap = [tuple(c) for c in e["apices"]]; k = e["k"]
    a = [c[0] for c in ap]; b = [c[1] for c in ap]; be = [b[i] - a[i] for i in range(k)]
    pg = len(set(a)) == k and len(set(b)) == k and len(set(be)) == k
    def cruce(p, q):
        return (max(b[p], b[q]) - max(be[p], be[q]), max(a[p], a[q]) + min(be[p], be[q]))
    pts = []; ok_alt = True; ok_conc = True
    for l, h in zip(e["rectas_R"], e["alturas"]):
        cs = {cruce(p, q) for p, q in itertools.combinations(l, 2)}
        if len(cs) != 1: ok_conc = False
        v = next(iter(cs)); pts.append(v)
        if v[1] != h: ok_alt = False
    ok_dist = len(set(pts)) == len(pts)
    grupos = {}
    for l, h in zip(e["rectas_R"], e["alturas"]): grupos.setdefault(h, []).append(sorted(l))
    fus = sorted(sorted(g) for g in grupos.values() if len(g) > 1)
    ok_fus = fus == sorted(sorted(sorted(l) for l in g) for g in e["fusiones"])
    # (W): cruces sobre el rayo oeste abierto de r: altura b_r y abscisa < a_r
    w = max(sum(1 for (l, v) in zip(e["rectas_R"], pts) if r in l and v[1] == b[r] and v[0] < a[r]) for r in range(k))
    ok = pg and ok_alt and ok_conc and ok_dist and ok_fus and w <= 1
    mal += not ok
    print("%-4s clase %d: PG %s, alturas %s, ternas concurrentes %s, cruces distintos %s, fusiones %s, max cruces en un rayo oeste %d -> %s" % (e["tipo"], e["clase"], pg, ok_alt, ok_conc, ok_dist, ok_fus, w, "OK" if ok else "FALLA"))
print("TOTAL filas %d fallas %d" % (len(T), mal))
