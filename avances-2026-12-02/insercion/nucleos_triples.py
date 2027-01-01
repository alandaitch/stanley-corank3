# Nucleos con dos fusiones, cada una de 2 o 3 rectas, donde todo punto esta en una recta fusionada.
# Invariante completo: la matriz M (rectas de la fusion 1 x rectas de la fusion 2), M[i][j] = 1 si las rectas comparten un punto.
# Razon: las rectas de una misma fusion son disjuntas, asi que cada punto esta en a lo sumo una recta de cada fusion.
# Cada 1 de M es un punto compartido distinto. Los demas puntos son propios de su recta.
# Restricciones: sumas de fila y de columna <= 2 (una recta tiene 2 puntos). Dos rectas no comparten 2 puntos (serian la misma).
# Isomorfismo = permutar filas, permutar columnas y, si las dos fusiones tienen igual tamano, trasponer.
import itertools, json, os, math

def canon(M):
    a, b = len(M), len(M[0])
    formas = []
    for pf in itertools.permutations(range(a)):
        for pc in itertools.permutations(range(b)):
            formas.append(tuple(tuple(M[pf[i]][pc[j]] for j in range(b)) for i in range(a)))
    if a == b:
        T = tuple(zip(*M))
        for pf in itertools.permutations(range(a)):
            for pc in itertools.permutations(range(b)):
                formas.append(tuple(tuple(T[pf[i]][pc[j]] for j in range(b)) for i in range(a)))
    return min(formas)

def construir(M):
    """Devuelve (k, fusiones) con puntos 0..k-1."""
    a, b = len(M), len(M[0])
    sig = [0]
    def nuevo():
        sig[0] += 1; return sig[0] - 1
    comp = {(i, j): nuevo() for i in range(a) for j in range(b) if M[i][j]}
    g1 = []
    for i in range(a):
        pts = [comp[(i, j)] for j in range(b) if M[i][j]]
        while len(pts) < 2: pts.append(nuevo())
        g1.append(tuple(sorted(pts)))
    g2 = []
    for j in range(b):
        pts = [comp[(i, j)] for i in range(a) if M[i][j]]
        while len(pts) < 2: pts.append(nuevo())
        g2.append(tuple(sorted(pts)))
    return sig[0], [g1, g2]

def clases(a, b):
    vistos = {}
    for bits in itertools.product((0, 1), repeat=a * b):
        M = tuple(tuple(bits[i * b + j] for j in range(b)) for i in range(a))
        if any(sum(f) > 2 for f in M) or any(sum(M[i][j] for i in range(a)) > 2 for j in range(b)): continue
        vistos[canon(M)] = True
    return sorted(vistos)

if __name__ == "__main__":
    salida = []
    for (a, b) in ((2, 2), (2, 3), (3, 3)):
        cs = clases(a, b)
        print("fusiones de %d y %d rectas: %d clases" % (a, b, len(cs)))
        for M in cs:
            k, fus = construir(M)
            lineas = [l for g in fus for l in g]
            assert len(set(lineas)) == len(lineas)
            npos = k * (k - 1) // 2 - sum(len(g) - 1 for g in fus)
            nombre = "m%d%d_%s" % (a, b, "".join(str(x) for f in M for x in f))
            print("   %s: k %d posiciones %d  fusiones %s" % (nombre, k, npos, [["%d-%d" % l for l in g] for g in fus]))
            salida.append({"nombre": nombre, "a": a, "b": b, "M": [list(f) for f in M], "k": k, "posiciones": npos, "fusiones": [[list(l) for l in g] for g in fus]})
    json.dump(salida, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "nucleos_triples.json"), "w"), indent=1)
    print("total", len(salida), "| con k <= 8:", sum(1 for s in salida if s["k"] <= 8), "| con k >= 9:", sum(1 for s in salida if s["k"] >= 9))
