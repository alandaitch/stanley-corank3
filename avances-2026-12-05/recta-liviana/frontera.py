# La cota "segundo punto mas pesado de R" no se puede cambiar por "el mas pesado".
# Instancia de la configuracion gp5 175 (cuadrangulo tipo Fano mas un punto, todas las rectas con punto en L):
# anfitriones que pesan a lo sumo el punto mas pesado de R, y ninguna pila de recta fija.
# Busqueda COMPLETA: los 120 ordenes sigma de R por los 5.040 ordenes omega de los 7 lugares, con el Lema 4 exacto.
# Uso: python3 frontera.py
import itertools, sys, os, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
import barrer_liviano as BL
from cubrir_exacto import RF, GeoGen
def hay_recta_fija(g, a):
    n = 0
    for sigma in itertools.permutations(g.R):
        tb = RF.tablas(g, a, list(sigma)); items = RF.lugares(tb)
        for om in itertools.permutations(items):
            n += 1
            if RF.fallas(tb, a, list(sigma), {x: i for i, x in enumerate(om)}) == 0: return (sigma, om), n
    return None, n
if __name__ == "__main__":
    confs = BL.configuraciones(5); M, S = confs[175]; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; g = GeoGen(5, pos, 0)
    casos = [("anfitriones <= el mas pesado de R", {"r0": 15, "r1": 10, "r2": 6, "r3": 4, "r4": 3, "u0": 15, "u1": 15, "u2": 15, "u3": 15, "u4": 15, "u5": 1, "u6": 1}),
             ("anfitriones <= el mas pesado de R", {"r0": 18, "r1": 11, "r2": 8, "r3": 1, "r4": 6, "u0": 18, "u1": 18, "u2": 18, "u3": 1, "u4": 18, "u5": 2, "u6": 14}),
             ("anfitriones <= 2 veces el mas liviano de R", {"r0": 17, "r1": 15, "r2": 13, "r3": 12, "r4": 11, "u0": 18, "u1": 20, "u2": 22, "u3": 21, "u4": 21, "u5": 19, "u6": 7})]
    for nombre, a in casos:
        t0 = time.time(); r, n = hay_recta_fija(g, a)
        print("%s; pesos %s: %s; pares (sigma, omega) probados %d (%.0f s)" % (nombre, a, "HAY pila de recta fija %s" % (r,) if r else "NO hay pila de recta fija", n, time.time() - t0), flush=True)
