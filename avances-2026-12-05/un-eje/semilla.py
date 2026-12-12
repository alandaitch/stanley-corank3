# Semilla para el cubrimiento: junta candidatos (OM, LF, IR) en puntos al azar de la camara restringida,
# mide cada uno sobre una muestra global y elige un subconjunto voraz que cubre la mayor parte de la muestra.
# El resultado es una lista de construcciones con el mismo formato de cubrir_ir.py. No prueba nada: solo acelera.
# Uso: python3 semilla.py CI ORDEN SALIDA.json.gz [PUNTOS_CANDIDATOS] [MUESTRA] [SEMILLA] [TOPE_SEG]
import sys, gzip, json, random, time
import uneje_lib as U
import cubrir_ir as CI

def punto(g, o, rng, res=True):
    wR = sorted((rng.randint(1, 10**6) for _ in o), reverse=True); b = dict(zip(o, wR))   # enteros: aritmetica exacta
    while True:
        for u in g.L: b[u] = rng.randint(1, 3 * wR[0])
        if not res or any(b[u] >= wR[2] for u in g.L): return b

def entero(b, esc=200):
    m = max(b.values()); return {p: max(1, int(round(v * esc * 3 / m))) for p, v in b.items()}

if __name__ == "__main__":
    ci, orden, salida = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    npc = int(sys.argv[4]) if len(sys.argv) > 4 else 300; nm = int(sys.argv[5]) if len(sys.argv) > 5 else 2000
    rng = random.Random(int(sys.argv[6]) if len(sys.argv) > 6 else 1); tope = float(sys.argv[7]) if len(sys.argv) > 7 else 1500
    g, _, _ = U.geo(ci); o = [g.R[int(ch)] for ch in orden]; t0 = time.time()
    muestra = [punto(g, o, rng) for _ in range(nm)]
    pool = []
    for i in range(npc):
        if time.time() - t0 > tope / 2: break
        a = entero(punto(g, o, rng))
        for c in CI.candidatos(g, a, rng, 1.5):
            ok, msg = U.chequear(g, a, *CI.etapas(g, c))
            if not ok: continue
            pr = CI.pre(g, c, a); cub = frozenset(j for j, b in enumerate(muestra) if CI.vale(g, c, pr, b))
            pool.append((c, a, cub))
    print("candidatos %d en %.0f s" % (len(pool), time.time() - t0), flush=True)
    resto = set(range(nm)); elegidos = []
    while resto:
        mejor = max(pool, key=lambda x: len(x[2] & resto))
        gan = len(mejor[2] & resto)
        if gan == 0: break
        elegidos.append(mejor); resto -= mejor[2]
        print("  %d elegidos; sin cubrir %d de %d (%s)" % (len(elegidos), len(resto), nm, mejor[0]["familia"]), flush=True)
    cons = [CI.serial(c, a, len(cub), 0) for c, a, cub in elegidos]
    with gzip.open(salida, "wt") as fh:
        json.dump({"ci": ci, "orden": orden, "semilla": True, "construcciones": cons, "sin_cubrir": len(resto), "muestra": nm}, fh, default=str)
    print("FIN: %d construcciones; sin cubrir %d de %d; %.0f s" % (len(cons), len(resto), nm, time.time() - t0), flush=True)
