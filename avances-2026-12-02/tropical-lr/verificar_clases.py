# Control exacto de la tabla de realizaciones con arreglo.py (codigo del 29 de noviembre).
# Para cada clase: todos los subconjuntos de anfitriones presentes, con 0 y con 2 puntos libres.
# Comprueba Phi_A = Phi_N (rectas esperadas) y, en una muestra, pureza e igualdad con el vector h.
import sys, os, itertools, json, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-29", "arreglos"))
import arreglo

def caso(k, rectas_R, apices, alturas, presentes, libres):
    """Devuelve (apices del arreglo, rectas grandes esperadas). Todo escalado por 2; alturas libres impares."""
    apR = [(2 * x, 2 * y) for x, y in apices]
    hs = sorted(set([2 * h for h in presentes] + list(libres)), reverse=True)
    bmin = min(y for x, y in apR); amax = max(x for x, y in apR)
    X0 = amax + (max(hs + [0]) - bmin) + 4
    ap = apR + [(X0, h) for h in hs]
    idx = {h: k + i for i, h in enumerate(hs)}
    big = []
    if len(hs) >= 3: big.append(tuple(range(k, k + len(hs))))
    for l, h in zip(rectas_R, alturas):
        pts = list(l)
        if h in presentes: pts.append(idx[2 * h])
        if len(pts) >= 3: big.append(tuple(sorted(pts)))
    return ap, sorted(big)

if __name__ == "__main__":
    rng = random.Random(7)
    tabla = json.load(open(os.path.join(AQUI, "tabla_realizaciones.json")))
    tot = 0; fallas = 0; ideales = 0
    for e in tabla:
        k = e["k"]; rl = [tuple(l) for l in e["rectas_R"]]; ap = [tuple(c) for c in e["apices"]]; H = e["alturas"]
        # coherencia: misma altura <=> mismo grupo de fusion
        grupos = {}
        for l, h in zip(rl, H): grupos.setdefault(h, []).append(sorted(l))
        fus = sorted(sorted(g) for g in grupos.values() if len(g) >= 2)
        assert fus == sorted(sorted(sorted(l) for l in g) for g in e["fusiones"]), (e["tipo"], e["clase"])
        hosts = sorted(grupos)
        n_cl = 0; f_cl = 0; id_cl = 0
        subs = list(itertools.chain.from_iterable(itertools.combinations(hosts, r) for r in range(len(hosts) + 1)))
        for pres in subs:
            for libres in ([], [2 * max(H) + 3, 2 * min(H) - 3], [2 * hosts[len(hosts) // 2] + 1]):
                if len(pres) + len(libres) < 2: continue
                apA, exp = caso(k, rl, ap, H, set(pres), libres)
                cel = arreglo.celdas(apA)
                phi, nc = arreglo.suma_formal(cel)
                big = arreglo.matroide_de(phi, len(apA))
                n_cl += 1
                if big != exp:
                    f_cl += 1
                    if f_cl <= 3: print("  FALLA", e["tipo"], e["clase"], pres, libres, big, exp)
                    continue
                if rng.random() < 0.02:
                    m = len(apA)
                    pesos = [rng.randint(1, 3) for _ in range(m)]
                    while sum(pesos) > 24:
                        i = rng.randrange(m)
                        if pesos[i] > 1: pesos[i] -= 1
                    r = arreglo.analizar(apA, pesos)
                    id_cl += 1
                    if not (r["puro"] and r["artiniano"] and r.get("ok_h")):
                        f_cl += 1; print("  FALLA ideal", e["tipo"], e["clase"], pres, libres, pesos)
        print("%s clase %d: anfitriones %d, casos %d, ideales %d, fallas %d" % (e["tipo"], e["clase"], len(hosts), n_cl, id_cl, f_cl)); sys.stdout.flush()
        tot += n_cl; fallas += f_cl; ideales += id_cl
    print("TOTAL casos %d ideales %d fallas %d" % (tot, ideales, fallas))
