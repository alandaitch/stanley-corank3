# Muestra con 6 puntos en posicion general: camaras enteras cubiertas de forma exacta, con la hipotesis "L liviano" y solo recta fija.
# Configuraciones: patrones completos (cada recta de R con punto en L), un representante por orbita (../homogeneo/reps6.json), elegidos al azar.
# Camara: un orden al azar de los pesos de R. No es un barrido: es evidencia. Cada camara cubierta es un resultado exacto para esa camara.
# Uso: python3 muestra_gp6.py SEMILLA CANT TOPE_SEG [COTA]
import sys, os, json, random, time
AQUI = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 4: os.environ["COTA"] = sys.argv[4]
import barrer_liviano as BL
if __name__ == "__main__":
    seed, cant, tope = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    reps = json.load(open(os.path.join(AQUI, "..", "homogeneo", "reps6.json"))); t0 = time.time(); cuenta = {}; cons = 0; peor = 0
    for n in range(cant):
        idx = rng.randrange(len(reps)); pos = [[tuple(e) for e in b] for b in reps[idx]]; o = list(range(6)); rng.shuffle(o); orden = "".join(map(str, o))
        t1 = time.time(); msgs = []
        est, c, punto = BL.cubrir_liviano(6, pos, 0, orden, tope, log=msgs.append, nombre="rep%d" % idx)
        cuenta[est] = cuenta.get(est, 0) + 1; cons += len(c); peor = max(peor, time.time() - t1)
        if est != "unsat": print("   rep %d (%d lugares) orden %s: %s %s" % (idx, len(pos), orden, est, json.dumps(punto)), flush=True)
    print("muestra de 6 puntos, cota %s: %d camaras; %s; construcciones %d; camara mas lenta %.0f s (%.0f s)" % (os.environ.get("COTA", "ultimo"), cant, json.dumps(cuenta), cons, peor, time.time() - t0), flush=True)
