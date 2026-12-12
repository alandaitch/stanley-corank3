# Prueba de esfuerzo de la Conjetura GP en el patron de 7 puntos del revisor (clase 0).
# R: el punto r0 pesa x < w y los otros seis pesan w. Ahi (F) no tiene solucion con ningun orden.
# Para pesos de L en varios regimenes busca: pila de recta fija con el Lema 4 exacto (OM), cadena de pelado sobre recta fija (D),
# y el Teorema RP. Cada certificado hallado pasa el verificador de otra IA. Tope de tiempo por instancia.
# Uso: python3 esfuerzo_clase0.py SEMILLA CANT TOPE_SEG
import sys, os, random, itertools, time, signal, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-04", "w2-fichas"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF
import cubrir_exacto as CE
from sondeo_general import GeoGen
from gp5_4_ag_lib import check_1axis, full_check_1axis, full_check_3axis
B = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)], [(0, 4), (5, 6)], [(0, 5), (4, 6)], [(0, 6), (4, 5)],
     [(1, 4), (2, 5), (3, 6)], [(1, 5), (2, 6), (3, 4)], [(1, 6), (2, 4), (3, 5)]]
class Tope(Exception): pass
def alarma(*_): raise Tope()
def pesos_L(rng, regimen, w):
    if regimen == "liviano": return [rng.randint(1, w) for _ in range(9)]
    if regimen == "medio": return [rng.randint(2, 4 * w) for _ in range(9)]
    if regimen == "mixto": return [rng.choice([1, rng.randint(2, w), rng.randint(w, 8 * w)]) for _ in range(9)]
    if regimen == "separado":
        base = 7 * w + 5; out = []; tot = 0
        for _ in range(9):
            v = tot + base + rng.randint(1, 9); out.append(v); tot += v
        rng.shuffle(out); return out
if __name__ == "__main__":
    seed, cant, tope = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    g = GeoGen(7, B, 0); t0 = time.time(); cuenta = {}
    signal.signal(signal.SIGALRM, alarma)
    for n in range(cant):
        regimen = ["liviano", "medio", "mixto", "separado"][n % 4]; w = rng.choice([3, 5, 12]); x = rng.randint(1, w - 1)
        a = {"r%d" % i: w for i in range(7)}; a["r0"] = x
        for u, v in zip(g.L, pesos_L(rng, regimen, w)): a[u] = v
        # ordenes: r0 primero con el resto al azar; r0 ultimo; y ordenes al azar
        sigmas = []
        for _ in range(40):
            resto = ["r%d" % i for i in range(1, 7)]; rng.shuffle(resto)
            sigmas.append(["r0"] + resto); sigmas.append(resto + ["r0"])
            p = ["r%d" % i for i in range(7)]; rng.shuffle(p); sigmas.append(p)
        res = "sin certificado"; signal.alarm(tope)
        try:
            r = RF.buscar_omega(g, a, iteraciones=4000, rng=rng, sigmas=sigmas)
            if r is not None:
                ok, msg = check_1axis(g, a, r[2]); res = "recta fija" if ok else "RECTA FIJA MALA " + msg
            else:
                c = CE.buscar_D(g, a, rng, sigmas[:30])
                if c is not None:
                    et = CE.etapas_D(g, c); res = "cadena D (pela %d)" % len(c["P"])
                    if sum(a.values()) <= 120:
                        ok, msg = full_check_3axis(g, a, et)
                        if not ok: res = "CADENA MALA " + str(msg)
        except Tope: res = "tope"
        finally: signal.alarm(0)
        clave = (regimen, res.split(" (")[0]); cuenta[clave] = cuenta.get(clave, 0) + 1
        if res in ("sin certificado", "tope") or "MALA" in res: print("   %s: %s %s" % (res, regimen, json.dumps(a)), flush=True)
    for k_, v in sorted(cuenta.items()): print("%s -> %s: %d" % (k_[0], k_[1], v))
    print("FIN esfuerzo: %d instancias (%.0f s)" % (cant, time.time() - t0), flush=True)
