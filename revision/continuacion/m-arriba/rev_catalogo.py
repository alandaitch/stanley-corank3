# Revisión: Algoritmo H y Teorema P en el catálogo de 4 a 9 puntos.
# Instancia: geometría y pesos con todas las unidades en una recta de masa máxima (criterio del autor).
# Éxito si alguna recta candidata da un sistema de pistas cuya pila pasa el verificador.
import sys, json, random
from collections import Counter
from geo import catalogo, vector_h
from pistas_rev import datos, correr, hipotesis

mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
st = Counter(); fallas = []
rng = random.Random(1)
for m, gi, Ls in catalogo(4, mmax):
    pts = list(range(m))
    for bits in range(1 << m):
        w = {p: 1 + ((bits >> p) & 1) for p in pts}
        U = {p for p in pts if w[p] == 1}
        K = max(sum(w[p] for p in L) for L in Ls)
        C = [L for L in Ls if sum(w[p] for p in L) == K and U <= L]
        if not C:
            continue
        st["instancias"] += 1
        h = vector_h(pts, Ls, w)
        exito = False; motivos = []
        for L0 in C:
            D, ok, msg = correr(pts, Ls, w, L0, rng, h)
            if ok:
                exito = True; break
            motivos.append(msg)
            if not msg.startswith("algoritmo"):
                st["pila mal formada o h distinto"] += 1
        D = datos(pts, Ls, w, C[0])
        clase = "u0=%s a0=%s" % (min(D["u0"], 4), min(D["a0"], 2))
        st["clase " + clase + (" ok" if exito else " falla")] += 1
        if exito:
            st["ok"] += 1
        else:
            st["falla"] += 1
            H = hipotesis(D)
            st["falla con H1,H2,H3"] += H["H1"] and H["H2"] and H["H3"]
            st["falla con u0<=2"] += D["u0"] <= 2
            fallas.append(dict(m=m, g=gi, bits=bits, u0=D["u0"], a0=D["a0"], x=D["x"],
                               H1=H["H1"], H2=H["H2"], H3=H["H3"], motivo=motivos[0]))
print(json.dumps(st, sort_keys=True))
for f in fallas:
    print(json.dumps(f))
