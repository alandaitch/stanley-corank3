# Cubrimiento exacto con z3 solo con pilas de 1 eje, con eleccion voraz entre candidatos.
# Familias (todas pilas anidadas de 1 eje; region = Lema 4 exacto, con union exacta sobre las elecciones de la regla de L):
#   OM  recta fija (sigma, omega).
#   LF  primero una lista P de puntos de L, despues recta fija de N - P.
#   IR  recta fija intercalada: puntos de L metidos entre los de R; un orden omega global de lugares.
#   G1  ultimo recurso: buscador exhaustivo de otra IA sobre ordenes de borrado candidatos, con tope de tiempo.
# En cada punto de z3 se juntan candidatos y se elige el que cubre mas puntos de una nube alrededor del punto.
# Version 2 (6 de diciembre): geometria general (tipos con ternas colineales), restriccion por indice (segundo, tercero, cuarto),
# imagenes de cada candidato por los automorfismos de la configuracion, reanudacion desde la salida parcial,
# y modo EXTENSIBLE=1: solo construcciones que se extienden a puntos libres (OM, P1, LF e IR que empiezan en L).
# Las LF se guardan en forma IR (orden de borrado completo + omega de todos los lugares).
# Uso: python3 cubrir_ir.py CI ORDEN TOPE_SEG SALIDA.json.gz [RES] [PRESUPUESTO_SEG] [SEMILLA] [TIPO]
import sys, os, time, random, json, gzip, itertools, math, signal
import uneje_lib as U
from uneje_lib import z3
import cubrir_uneje as CU
from cubrir_voraz import nube

REGLA = CU.REGLA
EMPATES = float(os.environ.get("EMPATES", "0"))   # 0 = sin ordenes casi decrecientes extra
EXTENSIBLE = os.environ.get("EXTENSIBLE", "0") == "1"
SIMETRIA = os.environ.get("SIMETRIA", "1") == "1"
_AUT = {}

class Tope(Exception): pass
def _alarma(s, f): raise Tope()

def con_tope(f, seg):
    """Corre f() con tope de seg segundos. Respeta un alarm externo: lo vuelve a armar al salir."""
    t = time.time(); prev_h = signal.signal(signal.SIGALRM, _alarma); prev = signal.alarm(seg)
    try:
        c = f()
    except Tope:
        c = None
    finally:
        signal.alarm(0); signal.signal(signal.SIGALRM, prev_h)
        if prev: signal.alarm(max(1, int(prev - (time.time() - t))))
    return c

def g1_con_tope(g, a, rng, seg):
    return con_tope(lambda: CU.hallar(g, a, rng, ("G1",)), seg)

def p1_con_tope(g, a, seg):
    """Pila (P1) libre: borra solo R, ordenes de clases libres. Buscador exacto de otra IA sobre todos los ordenes de R."""
    from gp5_4_ag_buscar import search
    def f():
        rr = search(g, a)
        return {"familia": "P1", "orden": list(rr[0][0]), "filas": [list(pi) for _, pi in rr[0][1]]} if rr else None
    return con_tope(f, seg)

def candidatos(g, a, rng, presupuesto):
    t0 = time.time(); out = []
    dec = sorted(g.R, key=lambda r: (-a[r], r)); sig_dec = [[r1] + [r for r in dec if r != r1] for r1 in dec]
    todas = sig_dec + [list(s) for s in itertools.permutations(g.R) if list(s) not in sig_dec]
    if EMPATES:
        # ordenes casi decrecientes: cada inversion es entre pesos con cociente > EMPATES (pesos casi empatados)
        def casi(s): return all(a[s[i]] >= EMPATES * a[s[j]] for i in range(5) for j in range(i + 1, 5))
        ce = [s for s in todas if casi(s) and s not in sig_dec]
        sig_dec = sig_dec + ce; todas = sig_dec + [s for s in todas if s not in sig_dec]
    for s in sig_dec:
        h = U.RF.buscar_omega(g, a, iteraciones=800, rng=rng, sigmas=[s])
        if h: out.append({"familia": "OM", "sigma": h[0], "omega": h[1]})
    heavy = sorted(g.L, key=lambda u: (-a[u], u))
    def caro(): return time.time() - t0 > presupuesto and out
    # LF con P = los p mas pesados, sigma decrecientes primero
    for p in range(1, len(g.L) + 1):
        if caro(): break
        n = 0
        for s in todas[:30]:
            if caro(): break
            h = U.buscar_LFr(g, a, heavy[:p], [s], rng, REGLA, 250)
            if h:
                out.append(U.lf_a_ir(g, a, h, REGLA)); n += 1
                if n >= 2: break
    # IR: p = 1..3 mas pesados, intercalados en sigma decrecientes
    for p in (1, 2, 3):
        for pos in itertools.combinations_with_replacement(range(0, 4), p):
            if caro() or pos[0] == 0 and all(x == 0 for x in pos): continue
            if EXTENSIBLE and pos[0] != 0: continue
            for s in (sig_dec[:3] + sig_dec[5:9]):
                if caro(): break
                h = U.buscar_IR(g, a, U.intercalar(heavy[:p], s, pos), rng, REGLA, 250)
                if h: h["familia"] = "IR"; out.append(h); break
    if not out:
        h = U.RF.buscar_omega(g, a, iteraciones=800, rng=rng, sigmas=todas[5:])
        if h: out.append({"familia": "OM", "sigma": h[0], "omega": h[1]})
    if not out:
        for p in range(1, len(g.L) + 1):
            h = U.buscar_LFr(g, a, heavy[:p], todas, rng, REGLA, 300)
            if h: out.append(U.lf_a_ir(g, a, h, REGLA)); break
    if not out:
        c = p1_con_tope(g, a, int(os.environ.get("P1SEG", "60")))
        if c: out.append(c)
    if not out:
        c = g1_con_tope(g, a, rng, int(os.environ.get("P1SEG", "60")))
        if c and (not EXTENSIBLE or extensible(c)): out.append(c)
    if SIMETRIA and out:
        out = out + imagenes(g, a, out)
    return out

def imagenes(g, a, cands):
    """Imagenes de los candidatos por los automorfismos de la configuracion que siguen valiendo en a."""
    if not hasattr(g, "_aut"): g._aut = U.automorfismos(g)      # se guarda en la geometria (no por id: los id se reusan)
    _AUT = {0: g._aut}; key = 0
    vistos = set(); nuevos = []
    for c in cands:
        for phi in _AUT[key][1:]:
            d = U.imagen(c, phi)
            k = json.dumps({x: (sorted(map(str, v)) if False else [str(y) for y in v]) for x, v in d.items() if x != "filas"}, sort_keys=True)
            if k in vistos: continue
            vistos.add(k)
            if "orden_completo" in d:
                r = U.concretar_IR(g, a, d["orden_completo"], d["omega"], REGLA)
                if r is None: continue
                d["orden"], d["filas"] = r
            elif d["familia"] == "OM":
                if not U.valida_num(a, d["sigma"], U.filas_om(g, d["sigma"], d["omega"])): continue
            else:
                if not U.valida_num(a, d["orden"], d["filas"]): continue
            nuevos.append(d)
    return nuevos

def pre(g, c, a):
    if "orden_completo" in c: return U.pre_IR(g, c, REGLA, a)
    if c["familia"] == "LF": return U.pre_LF(g, c, REGLA, a)
    return U.pre_OM(g, c)

def vale(g, c, pr, b):
    if "orden_completo" in c: return U.vale_IR(pr, b)
    return U.vale(g, c, pr, b)

def formula(g, c, V, a):
    if "orden_completo" in c: return U.formula_IR(g, c, REGLA, V, a)
    return CU.formula(g, c, V, a)

def etapas(g, c):
    if c["familia"] == "OM": return c["sigma"], U.filas_om(g, c["sigma"], c["omega"])
    return c["orden"], c["filas"]

def extensible(c):
    """OM y P1 (Lema de puntos libres de CUB), o pila que empieza por un punto de L (Lema F)."""
    if c["familia"] in ("OM", "P1"): return True
    o = c.get("orden_completo") or c.get("P") or c.get("orden")
    if o[0].startswith("r"): return False
    if c["familia"] == "G1":                     # Lema F pide la clase de L primera o ultima en la primera etapa
        f0 = c["filas"][0]; esL = lambda cl: any(not x.startswith("r") for x in cl)
        return esL(f0[0]) or esL(f0[-1])
    return True

def serial(c, a, sc, nc):
    c2 = {"familia": c["familia"], "muestra": a, "nube": sc, "candidatos": nc}
    if "orden_completo" in c:
        c2.update({"orden_completo": c["orden_completo"], "orden": c["orden"], "omega": [str(x) for x in c["omega"]]})
    elif c["familia"] in ("OM", "LF"):
        c2.update({"sigma": c["sigma"], "omega": [str(x) for x in c["omega"]]})
        if c["familia"] == "LF": c2["P"] = c["P"]; c2["orden"] = c["orden"]
    if c["familia"] in ("G1", "P1"): c2.update({"orden": c["orden"]})
    if c["familia"] != "OM": c2["filas_en_muestra"] = [[sorted(cl) for cl in f] for f in c["filas"]]
    return c2

TIPO = ["gp5"]
def guardar(salida, ci, orden, res, est, punto, cons):
    tmp = salida + ".tmp"
    with gzip.open(tmp, "wt") as fh:
        json.dump({"tipo": TIPO[0], "ci": ci, "orden": orden, "restriccion": res, "estado": est, "punto": punto, "regla": REGLA,
                   "extensible": EXTENSIBLE, "construcciones": cons}, fh, default=str)
    os.replace(tmp, salida)

def cubrir(ci, orden, tope, res, presupuesto, salida, log=print, semilla=None, tipo="gp5"):
    TIPO[0] = tipo
    g, pos, nfree = U.geo(ci, tipo); rng = random.Random(1)
    if semilla is None and os.path.exists(salida):            # reanudar
        prev = json.load(gzip.open(salida, "rt"))
        if prev.get("construcciones"): semilla = salida
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in orden]
    for i in range(len(o) - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    anf = [u for u in g.L if u.startswith("u")]
    if res: sol.add(z3.Or([V[u] >= V[o[U.RES_IDX[res]]] for u in anf]))
    # El tope se mide en tiempo de CPU del proceso (incluye z3): una pausa de la cola no lo consume.
    reloj = time.process_time
    cons = []; cuenta = {"OM": 0, "LF": 0, "IR": 0, "P1": 0, "G1": 0}; t0 = reloj(); tz = 0.0
    if semilla:
        import medir
        for c0 in json.load(gzip.open(semilla, "rt"))["construcciones"]:
            c = medir.reconstruir(g, c0); a = c["muestra"]
            ok, msg = U.chequear(g, a, *etapas(g, c)); assert ok, msg
            if EXTENSIBLE and not extensible(c): continue
            sol.add(z3.Not(formula(g, c, V, a))); cons.append(c0); cuenta[c["familia"]] += 1
        log("semilla: %d construcciones %s" % (len(cons), cuenta))
    while True:
        if reloj() - t0 > tope:
            log("conf %d orden %s: CORTADO por tope; %d construcciones %s; %.0f s (z3 %.0f s)" % (ci, orden, len(cons), cuenta, reloj() - t0, tz))
            guardar(salida, ci, orden, res, "tope", None, cons); return "tope", cons, None
        t1 = reloj(); fresco = z3.Solver(); fresco.set("timeout", int(1000 * max(1, min(900, tope - (reloj() - t0)))))
        fresco.add(sol.assertions()); r = fresco.check(); tz += reloj() - t1
        if r == z3.unknown:
            log("conf %d orden %s: z3 sin respuesta en el tope (%s); %d construcciones %s" % (ci, orden, fresco.reason_unknown(), len(cons), cuenta))
            guardar(salida, ci, orden, res, "tope", None, cons); return "tope", cons, None
        sol_modelo = fresco
        if r != z3.sat:
            est = "unsat" if r == z3.unsat else "unknown"
            log("conf %d orden %s: CUBIERTO en 1 eje (%s); %d construcciones %s; %.0f s (z3 %.0f s)" % (ci, orden, est, len(cons), cuenta, reloj() - t0, tz))
            guardar(salida, ci, orden, res, est, None, cons); return est, cons, None
        a = CU.entero(sol_modelo.model(), V, g.points)
        cands = candidatos(g, a, rng, presupuesto)
        if not cands:
            log("conf %d orden %s: SIN PILA HALLADA en %s (%d construcciones %s)" % (ci, orden, a, len(cons), cuenta))
            guardar(salida, ci, orden, res, "sin", a, cons); return "sin", cons, a
        nb = nube(g, o, a, res, rng); mejor = None
        if EXTENSIBLE: cands = [c for c in cands if extensible(c)] or cands
        for c in cands:
            pr = pre(g, c, a); sc = sum(1 for b in nb if vale(g, c, pr, b))
            if mejor is None or sc > mejor[0]: mejor = (sc, c)
        c = mejor[1]
        ordn, filas = etapas(g, c); ok, msg = U.chequear(g, a, ordn, filas); assert ok, msg
        F = formula(g, c, V, a)
        chk = z3.Solver(); chk.add(F)
        for p in g.points: chk.add(V[p] == a[p])
        assert chk.check() == z3.sat, "la region no contiene a la muestra"
        sol.add(z3.Not(F))
        cons.append(serial(c, a, mejor[0], len(cands))); cuenta[c["familia"]] += 1
        if len(cons) % 10 == 0: guardar(salida, ci, orden, res, "parcial", None, cons)
        if len(cons) % 25 == 0:
            log("   ... %d construcciones %s, %.0f s (z3 %.0f s)" % (len(cons), cuenta, reloj() - t0, tz))

if __name__ == "__main__":
    ci, orden, tope, salida = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
    res = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != "-" else None
    pres = float(sys.argv[6]) if len(sys.argv) > 6 else 4.0
    sem = sys.argv[7] if len(sys.argv) > 7 and sys.argv[7] != "-" else None
    tipo = sys.argv[8] if len(sys.argv) > 8 else "gp5"
    cubrir(ci, orden, tope, res, pres, salida, log=lambda s: print(s, flush=True), semilla=sem, tipo=tipo)
