# Control independiente de los contraejemplos de GHI con 6 vertices (prueba_HI2_ghi.log).
# Fuerza bruta pura: todos los sigma (720) y todos los omega (permutaciones de los colores), condicion (E1) por definicion.
# No usa el proceso de particulas. Tambien: clases de isomorfismo de los 45 casos y control positivo (agregar aristas).
import itertools, re, sys

def lee(path):
    out = []
    for linea in open(path):
        if linea.startswith("SIN ORDEN"):
            bl = re.findall(r"\{([^}]*)\}", linea)
            out.append([[(int(p[0]), int(p[1])) for p in b.split()] for b in bl])
    return out

def vale(k, bloques):
    color = {}
    for i, b in enumerate(bloques):
        for x, y in b: color[frozenset((x, y))] = i
    for sigma in itertools.permutations(range(k)):
        T = []
        for s in range(k):
            T.append({color[frozenset((sigma[s], sigma[t]))] for t in range(s + 1, k) if frozenset((sigma[s], sigma[t])) in color})
        for omega in itertools.permutations(range(len(bloques))):
            ok = True; P = set()
            for c in omega:
                P.add(c)
                for s in range(k - 1):
                    if len(T[s] & P) - len(T[s + 1] & P) not in (0, 1): ok = False; break
                if not ok: break
            if ok: return sigma, omega
    return None

def canon(k, bloques):
    mejor = None
    for p in itertools.permutations(range(k)):
        c = tuple(sorted(tuple(sorted(tuple(sorted((p[x], p[y]))) for x, y in b)) for b in bloques))
        if mejor is None or c < mejor: mejor = c
    return mejor

if __name__ == "__main__":
    casos = lee(sys.argv[1]) if len(sys.argv) > 1 else lee("prueba_HI2_ghi.log")
    print("casos leidos del registro (se imprimen hasta 20):", len(casos))
    malos = 0
    for b in casos:
        r = vale(6, b)
        if r is not None: print("EL CONTROL HALLA SOLUCION:", b, r)
        else: malos += 1
    print("sin (sigma, omega) por fuerza bruta:", malos, "de", len(casos))
    clases = {canon(6, b) for b in casos}
    print("clases de isomorfismo entre los leidos:", len(clases))
    for c in clases: print("  representante:", [list(x) for x in c])
    # control positivo: cada contraejemplo con una arista ausente agregada como color nuevo
    b = casos[0]; pres = {frozenset(e) for bb in b for e in bb}
    aus = [e for e in itertools.combinations(range(6), 2) if frozenset(e) not in pres]
    for e in aus:
        r = vale(6, b + [[e]])
        print("agregando la arista", e, "como color propio:", "hay solucion" if r else "sin solucion")
