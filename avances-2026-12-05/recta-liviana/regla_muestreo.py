# Muestreo de una regla con k = 6, 7, 8: instancias como sondeo_cotas.py (patrones al azar con 0.3 a 0.97 de fusiones,
# bloques de 2 o 3 pares, cuatro regimenes de pesos de R, anfitriones al azar bajo la cota del punto mas liviano de R).
# Para cada instancia prueba las construcciones de la regla. Cada pila que da la regla pasa ademas check_1axis (otra IA).
# Si la regla falla, corre la busqueda local del autor (RF.buscar_omega) para saber si hay pila de recta fija.
# Variable de entorno FACTOR (default 1): cota de los anfitriones = FACTOR * (punto mas liviano de R), redondeada abajo.
# Uso: python3 regla_muestreo.py REGLAS K CANT SEMILLA [R1] [TOPE_SEG]
import sys, os, random, itertools, time, json, signal
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento")); sys.path.insert(0, os.path.join(AQUI, "..", "homogeneo"))
from cubrir_exacto import RF, GeoGen, check_1axis
from particulas import patron_al_azar
import regla_lib as RL, regla_reglas as RR
class Tope(Exception): pass
def alarma(*_): raise Tope()
def om_geo(om): return [("v", "r%s" % u[1], "r%s" % u[2]) if u.startswith("v") else u for u in om]
if __name__ == "__main__":
    reglas = sys.argv[1].split(","); k, cant, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    r1modo = sys.argv[5] if len(sys.argv) > 5 else "todos"; tope = int(sys.argv[6]) if len(sys.argv) > 6 else 3000
    rng = random.Random(seed); t0 = time.time(); con = 0; sin_regla = 0; sin_pila = 0; ej = []; usadas = {}
    signal.signal(signal.SIGALRM, alarma); signal.alarm(tope)
    try:
        for n in range(cant):
            bloques = patron_al_azar(k, rng, rng.choice([0.3, 0.6, 0.9, 0.97]), rng.choice([2, 3]))
            g = GeoGen(k, bloques, 0); I = RL.Inst(k, bloques, 0); reg = n % 4
            wr = [rng.randint(1, 9) for _ in range(k)] if reg == 0 else [rng.randint(1, 40) for _ in range(k)] if reg == 1 else [20 + rng.randint(0, 3) for _ in range(k)] if reg == 2 else [rng.choice([3, 7, 30]) for _ in range(k)]
            b = max(1, int(min(wr) * float(os.environ.get('FACTOR', '1')))); modo = rng.choice(["azar", "tope", "mixto"]); wL = {}
            for nom, t, _ in I.lug:
                wL[nom] = 0 if t == "v" else b if modo == "tope" else rng.randint(1, b) if modo == "azar" else rng.choice([1, b, max(1, b - 1), rng.randint(1, b)])
            sig = RL.sigmas_libre_dec(I, wr)
            sig = sig if r1modo == "todos" else sig[:1] if r1modo == "primero" else sig[:int(r1modo)]
            hallada = None
            for sg, om, r in RR.construcciones(I, sig, reglas):
                if RL.fallas(I, sg, om, wr, wL, True) == 0: hallada = (sg, om, r); break
            if hallada:
                sg, om, r = hallada; a = {"r%d" % i: wr[i] for i in range(k)}; a.update({u: wL[u] for u in wL if not u.startswith("v")})
                rango = {x: i for i, x in enumerate(om_geo(om))}; tb = RF.tablas(g, a, ["r%d" % x for x in sg])
                etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(["r%d" % x for x in sg], tb)]
                ok, msg = check_1axis(g, a, etapas); assert ok, msg
                con += 1; clave = (sig.index(sg) if sg in sig else -1, r); usadas[clave] = usadas.get(clave, 0) + 1
            else:
                sin_regla += 1; a = {"r%d" % i: wr[i] for i in range(k)}; a.update({u: wL[u] for u in wL if not u.startswith("v")})
                dec = sorted(g.R, key=lambda r: (-a[r], r)); sigmas = [[r1] + [r for r in dec if r != r1] for r1 in dec]
                res = RF.buscar_omega(g, a, iteraciones=6000, rng=rng, sigmas=sigmas)
                if res is None: sin_pila += 1
                if len(ej) < 8: ej.append({"bloques": bloques, "wR": wr, "wL": {u: wL[u] for u in wL if not u.startswith("v")}, "pila_por_busqueda": res is not None})
        signal.alarm(0); hechas = cant
    except Tope: hechas = n
    print("FACTOR %s, reglas %s, r1 %s, k = %d: %d instancias; con pila por la regla %d; sin pila por la regla %d (de esas, sin pila tampoco por busqueda local: %d) (%.0f s)%s"
          % (os.environ.get("FACTOR", "1"), ",".join(reglas), r1modo, k, hechas, con, sin_regla, sin_pila, time.time() - t0, "" if hechas == cant else " CORTADO POR TOPE"), flush=True)
    print("   construccion usada (indice del primer punto en el orden de pesos, regla):", sorted(usadas.items()), flush=True)
    for e in ej: print("   sin pila por la regla:", json.dumps(e), flush=True)
