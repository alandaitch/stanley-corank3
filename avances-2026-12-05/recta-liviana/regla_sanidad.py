# Control: el chequeo de regla_lib coincide con recta_fija.fallas (motor del autor) en instancias al azar.
import sys, os, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
from cubrir_exacto import RF, GeoGen
import regla_lib as RL
rng = random.Random(5); n = dif = buenos = 0
for it in range(3000):
    k = rng.choice([4, 5, 6]); bl = RL.patron_al_azar(k, rng, rng.random(), 3, 0.3); nf = rng.choice([0, 0, 1])
    I = RL.Inst(k, bl, nf); wR, wL = RL.pesos_al_azar(I, rng)
    g = GeoGen(k, bl, nf); a = {"r%d" % i: wR[i] for i in range(k)}; a.update({u: wL[u] for u in wL if not u.startswith("v")})
    sigma = list(range(k)); rng.shuffle(sigma); om = I.nombres[:]; rng.shuffle(om)
    def gname(u):
        if u.startswith("v"): return ("v", "r%s" % u[1], "r%s" % u[2])
        return u
    sg = ["r%d" % i for i in sigma]; tb = RF.tablas(g, a, sg)
    rango = {gname(u): i for i, u in enumerate(om)}
    f1 = RF.fallas(tb, a, sg, rango); f2 = RL.fallas(I, sigma, om, wR, wL)
    n += 1; dif += (f1 == 0) != (f2 == 0); buenos += f2 == 0
print("casos %d; con pila %d; diferencias %d" % (n, buenos, dif))
