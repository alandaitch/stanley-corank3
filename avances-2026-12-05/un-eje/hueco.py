# Da puntos de la camara restringida fuera de todas las regiones de un certificado parcial (z3),
# y en cada uno busca una pila de 1 eje: primero con las familias del cubrimiento, despues con el buscador exhaustivo por formas.
# Uso: python3 hueco.py CERT.json.gz CUANTOS TOPE_Z3_SEG
import sys, gzip, json, random, itertools, time
import uneje_lib as U, cubrir_ir as CI, cubrir_uneje as CU, medir as M
from uneje_lib import z3
cert = json.load(gzip.open(sys.argv[1], "rt")); n = int(sys.argv[2]); tz = int(sys.argv[3])
g, _, _ = U.geo(cert["ci"]); V = {p: z3.Real(p) for p in g.points}; o = [g.R[int(c)] for c in cert["orden"]]
sol = z3.Solver(); sol.set("timeout", tz * 1000)
for p in g.points: sol.add(V[p] > 0)
for i in range(4): sol.add(V[o[i]] >= V[o[i + 1]])
sol.add(z3.Or([V[u] >= V[o[2]] for u in g.L]))
for c0 in cert["construcciones"]:
    c = M.reconstruir(g, c0); sol.add(z3.Not(CI.formula(g, c, V, c["muestra"])))
rng = random.Random(3)
for k in range(n):
    t = time.time(); r = sol.check()
    if r != z3.sat: print("z3:", r, "%.0f s" % (time.time() - t), flush=True); break
    a = CU.entero(sol.model(), V, g.points); m = max(a[x] for x in g.R)
    print("hueco %d (%.0f s): %s" % (k, time.time() - t, json.dumps(a)), flush=True)
    print("   normalizado:", " ".join("%s=%.3f" % (x, a[x] / m) for x in g.points), flush=True)
    cs = CI.candidatos(g, a, rng, 6.0)
    print("   candidatos de las familias: %s" % ([c["familia"] for c in cs]), flush=True)
    for c in cs[:1]:
        ordn, filas = CI.etapas(g, c); print("   ejemplo:", c["familia"], ordn, [[sorted(cl) for cl in f] for f in filas][:3], flush=True)
    if cs:
        c = cs[0]; sol.add(z3.Not(CI.formula(g, c, V, a)))
    else:
        break
