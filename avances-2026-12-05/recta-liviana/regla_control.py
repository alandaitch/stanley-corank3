# Controles de la prueba exacta de reglas.
# C1: en cada punto 'sat' de una corrida (pesos fuera de todas las regiones), ninguna construccion de la regla pasa el Lema 4
#     con el chequeo propio (regla_lib.fallas). Detecta errores de traduccion entre la regla y la formula de z3.
# C2: en puntos enteros al azar de camaras al azar, con la hipotesis, alguna construccion de la regla pasa check_1axis
#     (verificador de otra IA) y, con masa total <= 110, full_check_1axis (ideal completo).
# Uso: python3 regla_control.py C1 CORRIDA.jsonl REGLAS R1
#      python3 regla_control.py C2 REGLAS R1 CANT SEMILLA
import sys, os, json, random
from fractions import Fraction
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
from cubrir_exacto import RF, GeoGen, check_1axis
from gp5_4_ag_lib import full_check_1axis
import barrer_liviano as BL, regla_lib as RL, regla_reglas as RR
def om_geo(om): return [("v", "r%s" % u[1], "r%s" % u[2]) if u.startswith("v") else u for u in om]
def sigmas(o, r1modo):
    r1s = o if r1modo == "todos" else o[:1] if r1modo == "primero" else o[:int(r1modo)]
    return [[r1] + [x for x in o if x != r1] for r1 in r1s]
if __name__ == "__main__":
    if sys.argv[1] == "C1":
        reglas = sys.argv[3].split(","); r1modo = sys.argv[4]; n = malos = 0
        for l in open(sys.argv[2]):
            d = json.loads(l)
            if d["estado"] != "sat": continue
            M, S = d["conf"]; pos = [[tuple(e[0]), tuple(e[1])] for e in M] + [[tuple(x)] for x in S]; nfree = max(0, 2 - len(pos))
            K = 5; I = RL.Inst(K, pos, nfree); pt = {p: Fraction(v) for p, v in d["punto"].items()}
            wR = [pt["r%d" % i] for i in range(K)]; wL = {u: pt.get(u, Fraction(0)) for u in I.nombres}
            o = [int(ch) for ch in d["orden"]]
            ok = any(RL.fallas(I, sg, om, wR, wL, True) == 0 for sg, om, _ in RR.construcciones(I, sigmas(o, r1modo), reglas))
            n += 1; malos += ok
        print("C1 %s, reglas %s: puntos sat %d; puntos donde la regla igual da pila (error de traduccion) %d" % (os.path.basename(sys.argv[2]), ",".join(reglas), n, malos))
    else:
        reglas = sys.argv[2].split(","); r1modo = sys.argv[3]; cant, seed = int(sys.argv[4]), int(sys.argv[5])
        rng = random.Random(seed); confs = BL.configuraciones(5); n = sin = full = 0
        for it in range(cant):
            ci = rng.randrange(len(confs)); M, S = confs[ci]; pos = [[tuple(e[0]), tuple(e[1])] for e in M] + [[tuple(x)] for x in S]; nfree = max(0, 2 - len(pos))
            I = RL.Inst(5, pos, nfree); g = GeoGen(5, [list(p) for p in pos], nfree)
            top = rng.choice([4, 9, 20, 40]); wR = [rng.randint(1, top) for _ in range(5)]
            if rng.random() < 0.4: base = rng.randint(2, top); wR = [base + rng.choice([0, 0, 1]) for _ in range(5)]
            b = min(wR); wL = {}
            for nom, t, _ in I.lug: wL[nom] = 0 if t == "v" else rng.choice([b, 1, rng.randint(1, b)]) if t == "u" else rng.randint(1, 3 * b)
            o = sorted(range(5), key=lambda r: (-wR[r], r))
            hall = None
            for sg, om, _ in RR.construcciones(I, sigmas(o, r1modo), reglas):
                if RL.fallas(I, sg, om, wR, wL, True) == 0: hall = (sg, om); break
            n += 1
            if hall is None: sin += 1; print("SIN PILA POR LA REGLA:", ci, wR, wL, flush=True); continue
            sg, om = hall; a = {"r%d" % i: wR[i] for i in range(5)}; a.update({u: wL[u] for u in wL if not u.startswith("v")})
            sgg = ["r%d" % x for x in sg]; rango = {x: i for i, x in enumerate(om_geo(om))}; tb = RF.tablas(g, a, sgg)
            etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(sgg, tb)]
            ok, msg = check_1axis(g, a, etapas); assert ok, msg
            if sum(a.values()) <= 110:
                ok, msg = full_check_1axis(g, a, etapas); assert ok, msg; full += 1
        print("C2 reglas %s, r1 %s: %d puntos; sin pila por la regla %d; pilas que pasan check_1axis %d; ideales completos %d" % (",".join(reglas), r1modo, n, sin, n - sin, full))
