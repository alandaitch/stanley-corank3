# Censo con patrones densos (casi todos los pares fusionados) y pesos genericos: prueba de esfuerzo de la Conjetura GP.
# Para cada instancia busca: pila de recta fija con el Lema 4 exacto (OM) y, si no hay, cadena de pelado sobre recta fija (D).
# Cada certificado pasa el verificador de otra IA. Tope de tiempo por instancia. Las instancias sin certificado se imprimen completas.
# Uso: python3 censo_denso.py SEMILLA CANT K TOPE_SEG
import sys, os, random, itertools, time, signal, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-04", "w2-fichas"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF
import cubrir_exacto as CE
from sondeo_general import GeoGen
from gp5_4_ag_lib import check_1axis, full_check_3axis
from particulas import patron_al_azar
class Tope(Exception): pass
def alarma(*_): raise Tope()
REG_R = {"iguales": lambda rng: [rng.choice([3, 7])] * 9, "casi": lambda rng: [20 + rng.randint(0, 3) for _ in range(9)],
         "chicos": lambda rng: [rng.randint(1, 9) for _ in range(9)], "anchos": lambda rng: [rng.randint(1, 40) for _ in range(9)]}
def pesos_L(rng, regimen, n, tope_r, total_r):
    if regimen == "liviano": return [rng.randint(1, max(1, tope_r)) for _ in range(n)]
    if regimen == "medio": return [rng.randint(2, 3 * tope_r + 2) for _ in range(n)]
    if regimen == "mixto": return [rng.choice([1, rng.randint(2, tope_r + 1), rng.randint(tope_r, 6 * tope_r + 1)]) for _ in range(n)]
    out = []; tot = 0
    for _ in range(n):
        v = tot + total_r + rng.randint(1, 9); out.append(v); tot += v
    rng.shuffle(out); return out
if __name__ == "__main__":
    seed, cant, k, tope = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed)
    signal.signal(signal.SIGALRM, alarma); t0 = time.time(); cuenta = {}
    for n in range(cant):
        bloques = patron_al_azar(k, rng, 0.97, 3); g = GeoGen(k, bloques, 0)
        rr = rng.choice(list(REG_R)); rl = ["liviano", "medio", "mixto", "separado"][n % 4]
        wr = REG_R[rr](rng)[:k]; a = {"r%d" % i: wr[i] for i in range(k)}
        for u, v in zip(g.L, pesos_L(rng, rl, len(g.L), max(wr), sum(wr))): a[u] = v
        sigmas = [[r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], rng.random())) for r1 in g.R for _ in range(3)]
        res = "sin certificado"; signal.alarm(tope)
        try:
            r = RF.buscar_omega(g, a, iteraciones=4000, rng=rng, sigmas=sigmas)
            if r is not None:
                ok, msg = check_1axis(g, a, r[2]); res = "recta fija" if ok else "RECTA FIJA MALA " + msg
            else:
                c = CE.buscar_D(g, a, rng, sigmas[::3])
                if c is not None:
                    res = "cadena D"
                    if sum(a.values()) <= 120:
                        ok, msg = full_check_3axis(g, a, CE.etapas_D(g, c))
                        if not ok: res = "CADENA MALA " + str(msg)
        except Tope: res = "tope"
        finally: signal.alarm(0)
        clave = (rr, rl, res); cuenta[clave] = cuenta.get(clave, 0) + 1
        if res in ("sin certificado", "tope") or "MALA" in res:
            print("   %s: R %s, L %s: %s" % (res, rr, rl, json.dumps({"k": k, "posiciones": bloques, "libres": 0, "pesos": a})), flush=True)
    tot = {}
    for (rr, rl, res), v in sorted(cuenta.items()):
        print("R %s, L %s -> %s: %d" % (rr, rl, res, v)); tot[res] = tot.get(res, 0) + v
    print("FIN censo denso k = %d: %d instancias; %s (%.0f s)" % (k, cant, json.dumps(tot, ensure_ascii=False), time.time() - t0), flush=True)
