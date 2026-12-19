# Experimento: rectas tropicales en posicion general mas tres clases paralelas (horizontal, vertical, diagonal).
# Pregunta: Phi_A es la suma formal de un espacio lineal siempre que valga la condicion de solapamiento?
import sys, os, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-29", "arreglos"))
import arreglo

def armar(apR, Hs, Vs, Ds):
    """Apices: R en la ventana; horizontales (X, h); verticales (x, Y); diagonales (g - Z, -Z), recta x - y = g."""
    xs = [a for a, b in apR] + Vs + [0]; ys = [b for a, b in apR] + Hs + [0]
    span = (max(xs) - min(xs)) + (max(ys) - min(ys)) + max([abs(g) for g in Ds] + [0]) + 3
    X = max(xs) + span; Y = max(ys) + span; Z = -min(ys) + span + max([abs(g) for g in Ds] + [0])
    ap = list(apR) + [(X, h) for h in Hs] + [(x, Y) for x in Vs] + [(g - Z, -Z) for g in Ds]
    return ap

def condicion(apR, Hs, Vs, Ds):
    """Condicion de solapamiento: una recta de clase que contiene un rayo de r pide a lo sumo un vertice en ese rayo."""
    k = len(apR)
    def cruces_en_rayo(r, rayo):
        a, b = apR[r]; pts = set()
        # cruces con otras rectas de R
        for q in range(k):
            if q == r: continue
            a2, b2 = apR[q]
            be1, be2 = b - a, b2 - a2
            y = max(a, a2) + min(be1, be2); x = max(b, b2) - max(be1, be2)
            if rayo == "W" and y == b and x < a: pts.add((x, y))
            if rayo == "S" and x == a and y < b: pts.add((x, y))
            if rayo == "NE" and x - y == a - b and x > a: pts.add((x, y))
        for h in Hs:
            if rayo == "S" and h < b: pts.add((a, h))
            if rayo == "NE" and h > b: pts.add((a + h - b, h))
        for x in Vs:
            if rayo == "W" and x < a: pts.add((x, b))
            if rayo == "NE" and x > a: pts.add((x, b + x - a))
        for g in Ds:
            if rayo == "S" and a - g < b: pts.add((a, a - g))
            if rayo == "W" and b + g < a: pts.add((b + g, b))
        return len(pts)
    for r in range(k):
        a, b = apR[r]
        if (b in Hs) + (a in Vs) + ((a - b) in Ds) > 1: return False   # dos rectas de clase por un mismo apice
        if b in Hs and cruces_en_rayo(r, "W") > 1: return False
        if a in Vs and cruces_en_rayo(r, "S") > 1: return False
        if (a - b) in Ds and cruces_en_rayo(r, "NE") > 1: return False
    return True

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    st = {"ok_lineal": 0, "cond_falsa_no_lineal": 0, "cond_falsa_lineal": 0, "FALLA_cond_verdadera_no_lineal": 0, "ideal_ok": 0, "FALLA_ideal": 0}
    for it in range(N):
        k = rng.randint(1, 4)
        while True:
            apR = [(rng.randint(0, 6), rng.randint(0, 6)) for _ in range(k)]
            if arreglo.generico(apR): break
        Hs = rng.sample(range(-1, 8), rng.randint(0, 3))
        Vs = rng.sample(range(-1, 8), rng.randint(0, 3))
        Ds = rng.sample(range(-4, 5), rng.randint(0, 3))
        if k + len(Hs) + len(Vs) + len(Ds) < 4: continue
        if len(Hs) + len(Vs) + len(Ds) == 0: continue
        ap = armar(apR, Hs, Vs, Ds)
        cel = arreglo.celdas(ap)
        phi, nc = arreglo.suma_formal(cel)
        big = arreglo.matroide_de(phi, len(ap))
        c = condicion(apR, Hs, Vs, Ds)
        if c and big is None:
            st["FALLA_cond_verdadera_no_lineal"] += 1
            if st["FALLA_cond_verdadera_no_lineal"] <= 5: print("FALLA", apR, Hs, Vs, Ds)
        elif c: st["ok_lineal"] += 1
        elif big is None: st["cond_falsa_no_lineal"] += 1
        else: st["cond_falsa_lineal"] += 1
        if big is not None and rng.random() < 0.15:
            m = len(ap); pesos = [rng.randint(1, 2) for _ in range(m)]
            while sum(pesos) > 18:
                i = rng.randrange(m)
                if pesos[i] > 1: pesos[i] -= 1
                else: break
            if sum(pesos) <= 18:
                r = arreglo.analizar(ap, pesos)
                if r["puro"] and r["artiniano"] and r.get("ok_h"): st["ideal_ok"] += 1
                else: st["FALLA_ideal"] += 1
    print(st)
