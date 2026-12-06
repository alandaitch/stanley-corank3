# Sondeo: que reglas de orden de L alcanzan para hallar pila LF en puntos sin pila de recta fija.
# Uso: python3 sondeo_reglas.py ORDEN CANTIDAD SEMILLA
import sys, time, random, itertools
import uneje_lib as U
from sondeo_lf import muestra
REGLAS = {
  "sigma_FL": [("sigma", "primero"), ("sigma", "ultimo")],
  "peso_FL": [("peso", "primero"), ("peso", "ultimo")],
  "cuatro_FL": [(k, p) for k in ("sigma", "sigmainv", "peso", "liviano") for p in ("primero", "ultimo")],
  "todo": "todo",
}
if __name__ == "__main__":
    orden, cant, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    g, pos, nfree = U.geo(175); o = [g.R[int(c)] for c in orden]; rng = random.Random(sem)
    todas = [list(s) for s in itertools.permutations(g.R)]
    cnt = {k: 0 for k in REGLAS}; sinOM = 0; t0 = time.time()
    for n in range(cant):
        a = muestra(g, o, rng)
        if U.RF.buscar_omega(g, a, iteraciones=600, rng=rng, sigmas=todas) is not None: continue
        sinOM += 1; heavy = sorted(g.L, key=lambda u: (-a[u], u)); res = {}
        for nom, regla in REGLAS.items():
            h = None
            for p in range(1, 8):
                h = U.buscar_LFr(g, a, heavy[:p], todas, rng, regla, 300)
                if h:
                    ok, msg = U.chequear(g, a, h["orden"], h["filas"]); assert ok, msg
                    res[nom] = p; cnt[nom] += 1; break
        print(n, "sin OM", sinOM, cnt, res, "%.0f s" % (time.time() - t0), flush=True)
