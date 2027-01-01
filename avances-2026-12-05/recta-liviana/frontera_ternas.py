# Con ternas colineales en R, las cotas "segundo" y "tercer punto mas pesado de R" no alcanzan: instancias de los tipos c3a y c3b sin pila de recta fija.
# Busqueda COMPLETA: todos los ordenes sigma de R por todos los ordenes omega de los lugares, con el Lema 4 exacto.
# Uso: python3 frontera_ternas.py
import itertools, sys, os, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
import cubrir_rl as C
from cubrir_rl import RF
CASOS = [("c3a", 92, {"r0": 8, "r1": 3, "r2": 3, "r3": 7, "r4": 2, "u0": 7, "u1": 7, "u2": 7, "u3": 4}),
         ("c3a", 92, {"r0": 13, "r1": 4, "r2": 2, "r3": 11, "r4": 3, "u0": 10, "u1": 11, "u2": 11, "u3": 6}),
         ("c3b", 26, {"r0": 2, "r1": 5, "r2": 2, "r3": 5, "r4": 1, "u0": 5, "u1": 5, "u2": 5, "u3": 5}),
         # con la cota "tercer punto mas pesado de R" (aca vale 9):
         ("c3a", 96, {"r0": 12, "r1": 10, "r2": 9, "r3": 1, "r4": 1, "u0": 9, "u1": 5, "u2": 5, "u3": 7})]
if __name__ == "__main__":
    for tipo, ci, a in CASOS:
        k, largas, reps, camaras = C.configuraciones(tipo); M, S = reps[ci]; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]
        g = C.GeoRL(k, largas, pos, max(0, 2 - len(pos)))
        t0 = time.time(); n = 0; hallado = None
        for sigma in itertools.permutations(g.R):
            tb = C.tablas(g, a, list(sigma)); items = RF.lugares(tb)
            for om in itertools.permutations(items):
                n += 1
                if RF.fallas(tb, a, list(sigma), {x: i for i, x in enumerate(om)}) == 0: hallado = (sigma, om); break
            if hallado: break
        seg = sorted(a[r] for r in g.R)[-2]; ter = sorted(a[r] for r in g.R)[-3]
        print("tipo %s, configuracion %d (rectas largas %s; fusiones %s; puntos propios %s); pesos %s; segundo y tercero mas pesados de R = %d y %d; mayor anfitrion = %d: %s; pares probados %d (%.0f s)" % (tipo, ci, largas, M, S, a, seg, ter, max(a[u] for u in g.L), "HAY pila de recta fija" if hallado else "NO hay pila de recta fija", n, time.time() - t0), flush=True)
