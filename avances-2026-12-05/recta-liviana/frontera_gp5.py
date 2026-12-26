# En posicion general con 5 puntos, la cota "segundo punto mas pesado de R" tampoco alcanza siempre.
# Busqueda COMPLETA de pilas de recta fija: todos los ordenes sigma de R por todos los ordenes omega de los lugares.
# Uso: python3 frontera_gp5.py
import itertools, sys, os, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
import barrer_liviano as BL
from cubrir_exacto import RF, GeoGen
if __name__ == "__main__":
    confs = BL.configuraciones(5)
    for ci, a in ((67, {"r0": 20, "r1": 17, "r2": 8, "r3": 5, "r4": 4, "u0": 9, "u1": 14, "u2": 14, "u3": 17}),):
        M, S = confs[ci]; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; g = GeoGen(5, pos, max(0, 2 - len(pos)))
        print("configuracion gp5 %d: fusiones %s; rectas con punto propio %s" % (ci, M, S), flush=True)
        t0 = time.time(); n = 0; hallado = None
        for sigma in itertools.permutations(g.R):
            tb = RF.tablas(g, a, list(sigma)); items = RF.lugares(tb)
            for om in itertools.permutations(items):
                n += 1
                if RF.fallas(tb, a, list(sigma), {x: i for i, x in enumerate(om)}) == 0: hallado = (sigma, om); break
            if hallado: break
        seg = sorted(a[r] for r in g.R)[-2]
        print("pesos %s; segundo mas pesado de R = %d; mayor anfitrion = %d: %s; pares probados %d (%.0f s)" % (a, seg, max(a[u] for u in g.L), "HAY pila de recta fija %s" % (hallado,) if hallado else "NO hay pila de recta fija", n, time.time() - t0), flush=True)
