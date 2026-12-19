# Sondeo con mas puntos: R en posicion general con K puntos, anfitriones acotados por un punto de R.
# COTA = ultimo (cada anfitrion pesa a lo sumo el punto mas liviano de R) o segundo (a lo sumo el segundo mas pesado).
# Busca una pila de recta fija con el Lema 4 exacto (busqueda local; no es completa). Cada pila pasa el verificador de otra IA.
# Uso: python3 sondeo_cotas.py COTA K CANT SEMILLA [TOPE_SEG]
import sys, os, random, itertools, time, signal, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento")); sys.path.insert(0, os.path.join(AQUI, "..", "homogeneo"))
from cubrir_exacto import RF, GeoGen, check_1axis
from particulas import patron_al_azar
class Tope(Exception): pass
def alarma(*_): raise Tope()
if __name__ == "__main__":
    cota, k, cant, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); tope = int(sys.argv[5]) if len(sys.argv) > 5 else 120
    rng = random.Random(seed); signal.signal(signal.SIGALRM, alarma); t0 = time.time(); con = sin = cortadas = 0; ej = []
    for n in range(cant):
        bloques = patron_al_azar(k, rng, rng.choice([0.3, 0.6, 0.9, 0.97]), rng.choice([2, 3])); g = GeoGen(k, bloques, 0)
        reg = n % 4
        wr = [rng.randint(1, 9) for _ in range(k)] if reg == 0 else [rng.randint(1, 40) for _ in range(k)] if reg == 1 else [20 + rng.randint(0, 3) for _ in range(k)] if reg == 2 else [rng.choice([3, 7, 30]) for _ in range(k)]
        a = {"r%d" % i: wr[i] for i in range(k)}; orden = sorted(wr, reverse=True); b = orden[-1] if cota == "ultimo" else orden[1]
        modo = rng.choice(["azar", "tope", "mixto"])
        for u in g.L: a[u] = b if modo == "tope" else rng.randint(1, b) if modo == "azar" else rng.choice([1, b, max(1, b - 1), rng.randint(1, b)])
        dec = sorted(g.R, key=lambda r: (-a[r], r)); sigmas = [[r1] + [r for r in dec if r != r1] for r1 in dec]
        otras = [list(p) for p in itertools.islice(itertools.permutations(g.R), 5000)]; rng.shuffle(otras)
        res = None; signal.alarm(tope)
        try:
            res = RF.buscar_omega(g, a, iteraciones=6000, rng=rng, sigmas=sigmas) or RF.buscar_omega(g, a, iteraciones=4000, rng=rng, sigmas=otras[:200])
        except Tope: cortadas += 1
        finally: signal.alarm(0)
        if res is None:
            sin += 1
            if len(ej) < 5: ej.append({"k": k, "posiciones": bloques, "libres": 0, "pesos": a})
        else:
            ok, msg = check_1axis(g, a, res[2]); assert ok, msg; con += 1
    print("cota %s, k = %d: %d instancias; con pila de recta fija %d; sin hallar %d (cortadas por tope %d) (%.0f s)" % (cota, k, cant, con, sin, cortadas, time.time() - t0), flush=True)
    for e in ej: print("   sin hallar:", json.dumps(e), flush=True)
