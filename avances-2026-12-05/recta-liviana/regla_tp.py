# Observacion/Teorema TP: si los pares de cada lugar son incomparables en el orden de pares y el cociente por lugares es
# aciclico, todo orden topologico omega cumple (F) (para todo peso de L). Este programa:
#   (a) controla (F) por su definicion en instancias al azar donde vale la condicion, y la pila de recta fija con check_1axis
#       (verificador de otra IA) con pesos de L al azar y pesados;
#   (b) cuenta en cuantas camaras de gp5 (k = 5) vale la condicion para algun primer punto r_1.
# Uso: python3 regla_tp.py CANT SEMILLA
import sys, os, random, itertools, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
from cubrir_exacto import RF, GeoGen, check_1axis
import regla_lib as RL, regla_reglas as RR, barrer_liviano as BL
def condicion(I, sigma):
    E = RL.etapas(I, sigma)
    if any(RR.menor(p, q) for u in I.nombres for p in E[u] for q in E[u]): return None
    om, ciclo = RR.topo(I, sigma)
    return None if ciclo else om
def F_ok(I, sigma, om, wR):
    pos = {x: n for n, x in enumerate(sigma)}
    for s in range(I.k - 1):
        B1 = B2 = 0
        for u in om:
            x = I.socio.get((u, sigma[s])); y = I.socio.get((u, sigma[s + 1]))
            if x is not None and pos[x] > s: B1 += wR[x]
            if y is not None and pos[y] > s + 1: B2 += wR[y]
            if not (0 <= B1 - B2 <= wR[sigma[s + 1]]): return False
    return True
if __name__ == "__main__":
    cant, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); st = collections.Counter()
    for n in range(cant):
        k = rng.choice([4, 5, 6, 7, 8, 9]); bl = RL.patron_al_azar(k, rng, rng.choice([0.05, 0.1, 0.3, 0.6]), rng.choice([2, 3]), 0.2)
        nf = rng.choice([0, 1]); I = RL.Inst(k, bl, nf); g = GeoGen(k, bl, nf)
        wR = [rng.randint(1, rng.choice([5, 30])) for _ in range(k)]
        sg = RL.sigmas_libre_dec(I, wR)[rng.randrange(k)]; om = condicion(I, sg)
        if om is None: st["sin la condicion"] += 1; continue
        st["con la condicion"] += 1; assert F_ok(I, sg, om, wR), (bl, wR, sg, om)
        a = {"r%d" % i: wR[i] for i in range(k)}
        for u in I.nombres:
            if not u.startswith("v"): a[u] = rng.randint(1, 60)            # pesos de L cualesquiera, tambien pesados
        sgg = ["r%d" % x for x in sg]; geo = [("v", "r%s" % u[1], "r%s" % u[2]) if u.startswith("v") else u for u in om]
        rango = {x: i for i, x in enumerate(geo)}; tb = RF.tablas(g, a, sgg)
        etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(sgg, tb)]
        ok, msg = check_1axis(g, a, etapas); assert ok, msg; st["pila valida (check_1axis)"] += 1
    print("(a) instancias %d: %s" % (cant, dict(st)), flush=True)
    confs = BL.configuraciones(5); tot = con = 0; porconf = collections.Counter()
    for ci, (M, S) in enumerate(confs):
        pos = [[tuple(e[0]), tuple(e[1])] for e in M] + [[tuple(x)] for x in S]; I = RL.Inst(5, pos, max(0, 2 - len(pos)))
        reps, _ = BL.camaras(5, (M, S))
        for o in reps:
            tot += 1; o = list(o)
            if any(condicion(I, [r1] + [x for x in o if x != r1]) is not None for r1 in o): con += 1; porconf[len(M)] += 1
    print("(b) camaras de gp5: %d; con la condicion TP para algun r_1: %d; por cantidad de fusiones: %s" % (tot, con, dict(sorted(porconf.items()))), flush=True)
