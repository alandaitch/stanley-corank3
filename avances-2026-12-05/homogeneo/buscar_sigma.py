# Busqueda dirigida del orden sigma: arma sigma de atras hacia adelante y poda todo sufijo sin orden omega.
# Un sufijo es valido si el patron restringido a sus puntos, con ese orden, tiene orden de disparo legal.
# Es una busqueda completa si no corta el tope de nodos: "NO EXISTE" seria un contraejemplo a la Conjetura HI.
# Uso: python3 buscar_sigma.py azar K CANT PFUS BLOQUE SEMILLA [TOPE]   |   python3 buscar_sigma.py fact K CANT SEMILLA [TOPE]
import sys, random, time, itertools
from particulas import saltos, secuenciable, patron_al_azar, orden_de_lugares, control_F
def buscar(k, bloques, rng, tope=200000):
    """Devuelve (sigma, nodos) o (None, nodos). nodos > tope significa busqueda cortada."""
    color = {}
    for i, b in enumerate(bloques):
        for x, y in b: color[(x, y)] = i; color[(y, x)] = i
    nodos = [0]; muertos = set()
    def valido(suf):
        # etapas del sufijo: posicion 1..m; S(color) = posiciones de los primeros puntos de sus pares dentro del sufijo
        m = len(suf); S = {}
        for i in range(m):
            for j in range(i + 1, m):
                S.setdefault(color[(suf[i], suf[j])], []).append(i + 1)
        tp = {}
        for s in S.values():
            t = saltos(sorted(s)); tp[t] = tp.get(t, 0) + 1
        return secuenciable(tp) is not None
    def rec(suf):
        if len(suf) == k: return list(suf)
        nodos[0] += 1
        if nodos[0] > tope: return None
        clave = (frozenset(suf), suf[0]) if suf else None
        cands = [v for v in range(k) if v not in suf]; rng.shuffle(cands)
        for v in cands:
            nuevo = (v,) + suf
            if nuevo in muertos: continue
            if valido(nuevo):
                r = rec(nuevo)
                if r is not None: return r
                if nodos[0] > tope: return None
            muertos.add(nuevo)
        return None
    r = rec(())
    return r, nodos[0]
if __name__ == "__main__":
    modo = sys.argv[1]; t0 = time.time()
    if modo == "azar":
        k, cant = int(sys.argv[2]), int(sys.argv[3]); pf = float(sys.argv[4]); mb = int(sys.argv[5]); rng = random.Random(int(sys.argv[6]))
        tope = int(sys.argv[7]) if len(sys.argv) > 7 else 200000
        gen = lambda: patron_al_azar(k, rng, pf, mb); nombre = "azar, k = %d, pfus %.2f, bloque <= %d" % (k, pf, mb)
    else:
        from factorizaciones import al_azar
        k, cant = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
        tope = int(sys.argv[5]) if len(sys.argv) > 5 else 200000
        gen = lambda: [sorted(m) for m in al_azar(k, rng)]; nombre = "1-factorizaciones al azar de K_%d" % k
    con = cortadas = noexiste = 0; peor = 0; suma = 0
    for _ in range(cant):
        bloques = gen(); sigma, nodos = buscar(k, bloques, rng, tope)
        if sigma is not None:
            om = orden_de_lugares(k, bloques, sigma); assert om is not None and control_F(k, bloques, sigma, om)
            con += 1; suma += nodos; peor = max(peor, nodos)
        elif nodos > tope: cortadas += 1
        else: noexiste += 1; print("NO EXISTE ORDEN (busqueda completa):", bloques, flush=True)
    print("%s: %d patrones; con orden valido %d; cortadas por tope %d; sin orden (busqueda completa) %d; nodos: promedio %.0f, maximo %d (%.0f s)" % (nombre, cant, con, cortadas, noexiste, suma / max(1, con), peor, time.time() - t0), flush=True)
