# Seccion 4 de la nota: las instancias SIN pila de recta fija, con busqueda completa propia.
# (1) buscador en C++ con poda exacta; (2) fuerza bruta en Python con el Lema 4 directo sobre TODOS los pares (sigma, omega).
# La geometria sale de las descripciones de la nota (fusiones, rectas con anfitrion propio); no usa programas ni certificados del autor.
import itertools, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_liviana_lib as B

def geo(tipo, fusiones, simples, nfree=0):
    grupos = [[tuple(a), tuple(b)] for a, b in fusiones] + [[tuple(l)] for l in simples]
    return B.Geo(tipo, grupos, max(nfree, 2 - len(grupos)))

CUAD = lambda: geo("gp5", [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))], [(0, 4), (1, 4), (2, 4), (3, 4)])
G67 = lambda: geo("gp5", [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 4)), ((0, 4), (1, 2))], [])
C3A = lambda: geo("c3a", [((0, 1, 2), (3, 4)), ((0, 3), (1, 4)), ((0, 4), (1, 3))], [(2, 3)])
C3B = lambda: geo("c3b", [((1, 3), (2, 4)), ((1, 4), (2, 3))], [(0, 1, 2), (0, 3, 4)])
CASOS = [("gp5 175 (cuadrangulo + punto), anfitriones <= el mas pesado", CUAD, [15, 10, 6, 4, 3], [15, 15, 15, 15, 15, 1, 1]),
         ("gp5 175, anfitriones <= el mas pesado", CUAD, [18, 11, 8, 1, 6], [18, 18, 18, 1, 18, 2, 14]),
         ("gp5 175, anfitriones <= 2 veces el mas liviano", CUAD, [17, 15, 13, 12, 11], [18, 20, 22, 21, 21, 19, 7]),
         ("gp5 67, anfitriones <= segundo mas pesado", G67, [20, 17, 8, 5, 4], [9, 14, 14, 17]),
         ("c3a 92, anfitriones <= segundo mas pesado", C3A, [8, 3, 3, 7, 2], [7, 7, 7, 4]),
         ("c3a 92, anfitriones <= segundo mas pesado", C3A, [13, 4, 2, 11, 3], [10, 11, 11, 6]),
         ("c3b 26, anfitriones <= segundo mas pesado", C3B, [2, 5, 2, 5, 1], [5, 5, 5, 5])]

def bruta(g, a):
    """Todos los pares (sigma, omega); devuelve (pares probados, primera pila o None). Lema 4 directo."""
    n = g.nplaces; total = 0
    for sigma in itertools.permutations(range(g.k)):
        et = g.etapas(sigma, a); deltas = [a[sigma[s + 1]] for s in range(g.k - 1)]
        for omega in itertools.permutations(range(n)):
            total += 1
            rango = {p: i for i, p in enumerate(omega)}
            cs = [B.cortes([d[p] for p in sorted(d, key=lambda x: rango[x])]) for d in et]
            if all(B.lema4(cs[s], cs[s + 1], deltas[s]) for s in range(g.k - 1)): return total, (sigma, omega)
    return total, None

if __name__ == "__main__":
    for nombre, mk, aR, aL in CASOS:
        g = mk(); a = aR + aL; srt = sorted(aR, reverse=True)
        assert g.nL == len(aL), (g.nL, len(aL)); hs = sorted(set(q for l in g.lineas for q in l if q >= g.k and len(l & set(range(g.k))) >= 2)); assert hs == g.hosts
        mx = max(a[u] for u in hs)
        t0 = time.time(); r = B.correr([(g, a)])[0]; t1 = time.time() - t0
        t0 = time.time(); tot, hall = bruta(g, a); t2 = time.time() - t0
        print("%s; R=%s; anfitriones=%s; mayor anfitrion %d; mas pesado de R %d; segundo %d; mas liviano %d; lugares %d" % (nombre, aR, aL, mx, srt[0], srt[1], srt[-1], g.nplaces))
        print("   C++: %s (nodos %d, %.1f s); fuerza bruta Python: %s sobre %d pares (sigma, omega) (%.0f s)" % (r[0], r[1], t1, "HAY pila" if hall else "NO hay pila", tot, t2), flush=True)
        print("   hipotesis: <= mas pesado %s; <= segundo mas pesado %s; <= mas liviano %s; <= 2 veces el mas liviano %s" % (mx <= srt[0], mx <= srt[1], mx <= srt[-1], mx <= 2 * srt[-1]), flush=True)
