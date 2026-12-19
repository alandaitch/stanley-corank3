# Mide el tiempo de z3 sobre un certificado parcial con distintas configuraciones. Solo para elegir la configuracion.
# Uso: python3 bench_z3.py CERT.json.gz TOPE_SEG
import sys, gzip, json, time
import uneje_lib as U, cubrir_ir as CI, medir as M
import verificar as VF
from uneje_lib import z3
cert = json.load(gzip.open(sys.argv[1], "rt")); tope = int(sys.argv[2])
g, _, _ = U.geo(cert["ci"]); V = {p: z3.Real(p) for p in g.points}; o = [g.R[int(c)] for c in cert["orden"]]
base = [V[p] > 0 for p in g.points] + [V[o[i]] >= V[o[i + 1]] for i in range(4)] + [z3.Or([V[u] >= V[o[2]] for u in g.L])]
cons = [M.reconstruir(g, c) for c in cert["construcciones"]]
Fs = [CI.formula(g, c, V, c["muestra"]) for c in cons]
gv = VF.Geo(5, U.geo(cert["ci"])[1], 0); Vv = {p: z3.Real(p) for p in gv.points}
plano = [VF.region(p, V) for c in cert["construcciones"] for p in VF.expandir(gv, c)]
def prueba(nombre, sol, fs):
    sol.set("timeout", tope * 1000)
    for f in base: sol.add(f)
    for f in fs: sol.add(z3.Not(f))
    t = time.time(); r = sol.check(); print("%-22s %s %.1f s" % (nombre, r, time.time() - t), flush=True)
prueba("union, Solver()", z3.Solver(), Fs)
prueba("union, QF_LRA", z3.SolverFor("QF_LRA"), Fs)
prueba("pilas planas, Solver()", z3.Solver(), plano)
prueba("pilas planas, QF_LRA", z3.SolverFor("QF_LRA"), plano)
