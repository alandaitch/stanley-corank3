# Revision independiente (extra): en el punto sin cubrir de 157/23401 que da z3, busca al azar una pila de 1 eje
# (familias OM, LF e IR, con mis reglas) y, si hay, comprueba que el multicomplejo completo cumple ideal, pureza y h.
# Uso: python3 revision_uneje_hueco.py INTENTOS SEMILLA
import sys, os, json, math, random, time, itertools
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
cf = L.configuraciones(); geo = L.Geo(cf[157])
for l in open(os.path.join(L.AQUI, "revision_uneje_z3_ge.jsonl")):
    r = json.loads(l)
    if r["ci"] == 157 and r["orden"] == "23401" and r["pasada"] == 2: pt = r["punto"]
fr = {p: Fraction(v) for p, v in pt.items()}; den = 1
for v in fr.values(): den = den * v.denominator // math.gcd(den, v.denominator)
a = {p: int(v * den) for p, v in fr.items()}; g = 0
for v in a.values(): g = math.gcd(g, v)
a = {p: v // g for p, v in a.items()}
print("punto entero (cámara 23401, conf 157):", a, "masa", sum(a.values()))
intentos, semilla = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(semilla)
om_all = list(geo.L) + [str(("v", "r%d" % i, "r%d" % j)) for i, j in itertools.combinations(range(5), 2)]
hall = None; t0 = time.time(); n = 0
for it in range(intentos):
    tipo = rng.choice(["OM", "LF", "IR"]); R = geo.R[:]; rng.shuffle(R)
    if tipo == "OM": orden = R
    else:
        Ls = rng.sample(geo.L, rng.randint(1, len(geo.L)))
        if tipo == "LF": orden = Ls + R
        else:
            orden = []; l_ = Ls[:]; r_ = R[:]
            while l_ or r_:
                if l_ and (not r_ or rng.random() < 0.4): orden.append(l_.pop(0))
                else: orden.append(r_.pop(0))
    om = om_all[:]; rng.shuffle(om)
    try: et, sob = L.etapas(geo, orden, omega=om, sigma=R)
    except AssertionError: continue
    n += 1
    ch = L.region_num_explicita(a, et)
    if ch is not None:
        hall = (tipo, orden, om, ch, et); break
    if time.time() - t0 > 170: break
print("estructuras probadas:", n, "seg: %.0f" % (time.time() - t0))
if hall:
    tipo, orden, om, ch, et = hall; rows = [et[s]["opts"][ch[s]] for s in range(len(et))]
    print("HALLADA pila", tipo, orden)
    if sum(a.values()) <= 400:
        h = L.hvec_np(geo, a); print("ideal completo:", L.controlar_ideal(a, et, rows, h) or "sin errores")
else: print("ninguna pila hallada en esas estructuras al azar")
