# Validacion propia de un certificado de cubrir_exacto.py (no es el verificador independiente).
#  (1) Solidez: en puntos enteros al azar, la formula z3 de cada construccion coincide con el predicado numerico directo,
#      y todo punto dentro de la region pasa el verificador de otra IA (Lema 4 para pilas; ideal completo en 3 ejes para D con masa chica).
#  (2) Cubrimiento por muestreo: todo punto entero al azar de la camara cae en la region de alguna construccion.
# Uso: python3 validar_cubrimiento.py CONFIG ORDEN [PUNTOS_POR_CONSTRUCCION] [PUNTOS_DE_CUBRIMIENTO]
import z3, sys, os, json, ast, random, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import cubrir_exacto as CE
from cubrir_exacto import GeoGen, SubL, filas_om, formula_pila, formula_D, etapas_D
from gp5_4_ag_lib import lema4, check_1axis, full_check_1axis, full_check_3axis

def lugar(x): return ast.literal_eval(x) if isinstance(x, str) and x.startswith("(") else x

def pila_valida(filas, sigma, a):
    W = [[sum(a[p] for p in cl) for cl in f] for f in filas]
    return all(lema4(W[s], W[s + 1], a[sigma[s + 1]])[0] for s in range(len(W) - 1))

def D_valida(g, c, a):
    g2 = SubL(g, set(c["P"])); sigma = c["sigma"]; k = len(sigma); filas = filas_om(g2, sigma, c["om2"])
    if not pila_valida(filas, sigma, a): return False
    C = list(itertools.accumulate(a[q] for q in sigma))
    f = [sum(a[x] for x in fila[0]) for fila in filas]; u = [sum(a[x] for x in fila[-1]) for fila in filas]
    PS = lambda ro: list(itertools.accumulate(sum(a[x] for x in ray) for ray in ro))
    for cad, rayos, fin in ((c["Z"], c["rayos_Z"], u), (c["X"], c["rayos_X"], f)):
        for i in range(len(cad) - 1):
            pu, pv = PS(rayos[i]), PS(rayos[i + 1])
            if not all(any(lp <= l <= lp + a[cad[i + 1]] for l in pu) for lp in pv): return False
        if cad:
            pin = PS(rayos[-1])
            if not all(any(C[s] <= M <= C[s] + fin[s] for M in pin) for s in range(k)): return False
    return True

if __name__ == "__main__":
    nombre, orden = sys.argv[1], sys.argv[2]; npc = int(sys.argv[3]) if len(sys.argv) > 3 else 40; ncub = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
    k, pos = CE.CONFIGS[nombre]; g = GeoGen(k, pos, 0); rng = random.Random(7); t0 = time.time()
    cons = json.load(open(os.path.join(AQUI, "cert_%s_%s.json" % (nombre, orden))))
    V = {p: z3.Real(p) for p in g.points}; pred = []; desac = dentro = pilas_ok = ideales = malos = 0
    for c in cons:
        if c["familia"] == "OM":
            sigma = c["sigma"]; om = [lugar(x) for x in c["omega"]]; filas = filas_om(g, sigma, om)
            F = formula_pila(filas, sigma, V); P = (lambda a, filas=filas, sigma=sigma: pila_valida(filas, sigma, a)); tipo = "pila"; et = lambda a, filas=filas, sigma=sigma: list(zip(sigma, filas))
        elif c["familia"] == "P1":
            sigma = c["sigma"]; filas = [[frozenset(cl) for cl in f] for f in c["filas"]]
            F = formula_pila(filas, sigma, V); P = (lambda a, filas=filas, sigma=sigma: pila_valida(filas, sigma, a)); tipo = "pila"; et = lambda a, filas=filas, sigma=sigma: list(zip(sigma, filas))
        else:
            c2 = dict(c); c2["om2"] = [lugar(x) for x in c["om2"]]
            c2["rayos_Z"] = [[frozenset(r) for r in ro] for ro in c["rayos_Z"]]; c2["rayos_X"] = [[frozenset(r) for r in ro] for ro in c["rayos_X"]]
            F = formula_D(g, c2, V); P = (lambda a, c2=c2: D_valida(g, c2, a)); tipo = "D"; et = lambda a, c2=c2: etapas_D(g, c2)
        pred.append(P)
        base = {p: int(v) for p, v in c["muestra"].items()}; mx = max(base.values())
        for i in range(npc):
            if i % 2 == 0: a = {p: rng.randint(1, 9) for p in g.points}
            else:
                esc = max(1, mx // 6); a = {p: max(1, base[p] // esc + rng.randint(-1, 1)) for p in g.points}
            num = P(a); s = z3.Solver(); s.add(F)
            for p in g.points: s.add(V[p] == a[p])
            zf = s.check() == z3.sat
            if zf != num: desac += 1; print("DESACUERDO formula/predicado", c["familia"], a)
            if num:
                dentro += 1
                if tipo == "pila":
                    ok, msg = check_1axis(g, a, et(a)); pilas_ok += ok
                    if not ok: malos += 1; print("PILA MALA", a, msg)
                elif sum(a.values()) <= 85:
                    ok, msg = full_check_3axis(g, a, et(a)); ideales += 1
                    if not ok: malos += 1; print("IDEAL MALO", a, msg)
    o = [g.R[int(ch)] for ch in orden] if orden != "libre" else None; sincub = 0; ej = []
    for _ in range(ncub):
        tope = rng.choice([3, 6, 12, 40, 200])
        a = {p: rng.randint(1, tope) for p in g.points}
        if o:
            ws = sorted((a[r] for r in g.R), reverse=True)
            for r, w in zip(o, ws): a[r] = w
        if not any(P(a) for P in pred):
            sincub += 1
            if len(ej) < 5: ej.append(a)
    print("validacion %s orden %s: %d construcciones; puntos probados %d; desacuerdos formula/predicado %d; puntos dentro de regiones %d (pilas correctas %d, ideales 3 ejes completos %d, malos %d); cubrimiento por muestreo: %d puntos, sin cubrir %d  (%.0f s)" % (nombre, orden, len(cons), len(cons) * npc, desac, dentro, pilas_ok, ideales, malos, ncub, sincub, time.time() - t0))
    for e in ej: print("   SIN CUBRIR:", e)
