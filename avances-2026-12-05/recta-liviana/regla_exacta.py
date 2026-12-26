# Prueba exacta de una regla con k <= 5 (R en posicion general): para cada camara (configuracion, orden de pesos de R),
# z3 busca pesos reales con la hipotesis (anfitriones <= el punto mas liviano de R) fuera de las regiones de TODAS las
# construcciones (sigma, omega) que da la regla. 'unsat' = la regla alcanza en toda la camara.
# sigma = (r_1; resto en el orden de la camara), para cada r_1 de la lista. omega = regla(sigma).
# Uso: python3 regla_exacta.py REGLAS K TRABAJADOR CANTIDAD SALIDA.jsonl [R1] [TOPE_SEG_POR_CAMARA]
#   REGLAS: nombres separados por coma (ver regla_reglas.py). R1: "todos" (default) o "primero" (r_1 = el mas pesado)
#   o un numero m (los m mas pesados como r_1).
import sys, os, json, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
import z3
from cubrir_exacto import GeoGen, formula_pila, filas_om
import barrer_liviano as BL
import regla_lib as RL, regla_reglas as RR

def om_geo(om):
    out = []
    for u in om:
        if u.startswith("v"): out.append(("v", "r%s" % u[1], "r%s" % u[2]))
        else: out.append(u)
    return out

def camara(K, pos, nfree, orden, reglas, r1modo, tope):
    g = GeoGen(K, pos, nfree); I = RL.Inst(K, [[tuple(p) for p in gr] for gr in pos], nfree)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver(); sol.set("timeout", tope * 1000)
    for p in g.points: sol.add(V[p] > 0)
    o = [int(ch) for ch in orden]
    for i in range(K - 1): sol.add(V["r%d" % o[i]] >= V["r%d" % o[i + 1]])
    for u in g.L:
        if u.startswith("u"): sol.add(V[u] <= V["r%d" % o[-1]])
    r1s = o if r1modo == "todos" else o[:1] if r1modo == "primero" else o[:int(r1modo)]
    sigmas = [[r1] + [x for x in o if x != r1] for r1 in r1s]
    cons = RR.construcciones(I, sigmas, reglas)
    for sg, om, _ in cons:
        F = formula_pila(filas_om(g, ["r%d" % x for x in sg], om_geo(om)), ["r%d" % x for x in sg], V)
        sol.add(z3.Not(F))
    r = sol.check()
    if r == z3.sat:
        md = sol.model(); pt = {p: str(md.eval(V[p], model_completion=True)) for p in g.points}
        return "sat", len(cons), pt
    return str(r), len(cons), None

if __name__ == "__main__":
    reglas = sys.argv[1].split(","); K, w, nw = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); sal = sys.argv[5]
    r1modo = sys.argv[6] if len(sys.argv) > 6 else "todos"; tope = int(sys.argv[7]) if len(sys.argv) > 7 else 120
    confs = BL.configuraciones(K); t0 = time.time(); cuenta = {}; n = 0
    with open(sal, "w") as fh:
        for ci, conf in enumerate(confs):
            if ci % nw != w: continue
            M, S = conf; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
            reps, _ = BL.camaras(K, conf)
            for oo in reps:
                orden = "".join(map(str, oo)); est, nc, pt = camara(K, pos, nfree, orden, reglas, r1modo, tope)
                cuenta[est] = cuenta.get(est, 0) + 1; n += 1
                fh.write(json.dumps({"ci": ci, "orden": orden, "estado": est, "n": nc, "punto": pt, "conf": conf}) + "\n")
    print("reglas %s, K = %d, r1 %s, trabajador %d de %d: camaras %d; %s (%.0f s)" % (",".join(reglas), K, r1modo, w, nw, n, cuenta, time.time() - t0), flush=True)
