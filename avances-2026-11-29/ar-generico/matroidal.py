# Clase matroidal: espacios lineales N' de k puntos con beta = 8 y pesos b
# con K_{N'}(b) = K_{Fano}(2^p). Masa 127.
# Recorre espacios lineales etiquetados (cubrimiento de pares) y resuelve pesos por masa creciente.
# Uso: python3 matroidal.py k SEGUNDOS
import sys, time, itertools

LINEAS = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
A = [2 ** p for p in range(7)]
N = 127
OBJ = {}
for L in LINEAS:
    m = sum(A[p] for p in L); OBJ[m] = OBJ.get(m, 0) - 1
for p in range(7):
    OBJ[A[p]] = OBJ.get(A[p], 0) + 2
# coeficiente pedido por masa m: Σ_{b_q=m}(d_q-1) - #rectas de masa m = OBJ.get(m,0)

k = int(sys.argv[1]); seg = float(sys.argv[2])
t_fin = time.time() + seg
presupuesto = k * (k - 1) // 2 - k - 7   # Σ_L C(|L|-1, 2)

def espacios():
    cub = [[False] * k for _ in range(k)]
    lineas = []
    def rec(gasto):
        if time.time() > t_fin:
            return
        par = None
        for i in range(k):
            for j in range(i + 1, k):
                if not cub[i][j]:
                    par = (i, j); break
            if par: break
        if par is None:
            if gasto == presupuesto:
                yield list(lineas)
            return
        i, j = par
        libres = [x for x in range(j + 1, k) if not cub[i][x] and not cub[j][x]]
        # elegir el resto de la recta: subconjuntos de libres compatibles, en orden creciente
        def ext(L, desde):
            s = len(L)
            c = (s - 1) * (s - 2) // 2
            if gasto + c <= presupuesto:
                for a in L:
                    for b in L:
                        if a < b: cub[a][b] = True
                lineas.append(tuple(L))
                yield from rec(gasto + c)
                lineas.pop()
                for a in L:
                    for b in L:
                        if a < b: cub[a][b] = False
            for idx in range(desde, len(libres)):
                x = libres[idx]
                if all(not cub[min(x, y)][max(x, y)] for y in L):
                    yield from ext(L + [x], idx + 1)
        yield from ext([i, j], 0)
    yield from rec(0)

def resolver(lineas):
    d = [0] * k
    for L in lineas:
        for q in L: d[q] += 1
    if any(x < 2 for x in d):
        return []
    sols = []
    b = [0] * k
    def rec(m, resto, libres):
        if time.time() > t_fin:
            return
        if not libres:
            if resto == 0:
                # control final: masas mayores
                coef = {}
                for q in range(k): coef[b[q]] = coef.get(b[q], 0) + d[q] - 1
                for L in lineas:
                    s = sum(b[q] for q in L); coef[s] = coef.get(s, 0) - 1
                coef = {x: v for x, v in coef.items() if v}
                if coef == {x: v for x, v in OBJ.items() if v}:
                    sols.append(list(b))
            return
        if m > resto:
            return
        # rectas de masa m con todos sus puntos ya asignados
        nl = sum(1 for L in lineas if all(b[q] for q in L) and sum(b[q] for q in L) == m)
        falta = OBJ.get(m, 0) + nl
        # elegir subconjunto S de libres con peso m y Σ(d-1) = falta
        lib = sorted(libres)
        for r in range(0, len(lib) + 1):
            if r * m > resto: break
            for S in itertools.combinations(lib, r):
                if sum(d[q] - 1 for q in S) != falta: continue
                for q in S: b[q] = m
                rec(m + 1, resto - r * m, libres - set(S))
                for q in S: b[q] = 0
    rec(1, N, set(range(k)))
    return sols

cnt = 0; nsol = 0; nfano = 0
for lin in espacios():
    cnt += 1
    esfano = sorted(len(L) for L in lin) == [3] * 7
    for s in resolver(lin):
        nsol += 1
        if esfano:
            nfano += 1
            continue
        if nsol - nfano <= 5:
            print("solucion", sorted(len(L) for L in lin if len(L) > 2), lin, s, flush=True)
print("k =", k, "espacios etiquetados =", cnt, "soluciones =", nsol, "de ellas Fano =", nfano,
      "completo" if time.time() <= t_fin else "CORTADO", flush=True)
