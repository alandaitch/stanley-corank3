# Verificacion exhaustiva con 7 puntos, por orbitas.
# Todo patron de 7 puntos, restringido a 6 de sus puntos, es un patron de 6 puntos. Entonces, salvo isomorfismo,
# es la extension de un representante de orbita de S_6. Se prueban todas las extensiones de los 524 representantes.
# Uso:
#   python3 exhaustivo7.py reps                  -> escribe reps6.json (524 representantes)
#   python3 exhaustivo7.py correr I N            -> representantes con indice = I (mod N); un orden valido cualquiera
#   python3 exhaustivo7.py primero I N           -> igual, con cada uno de los 7 puntos obligado a ir primero
import itertools, sys, random, time, json, os
from particulas import patrones, orden_de_lugares, control_F
AQUI = os.path.dirname(os.path.abspath(__file__))
K = 6
E6 = list(itertools.combinations(range(K), 2)); IDX = {e: i for i, e in enumerate(E6)}
def serial(bloques):
    return tuple(sorted(tuple(sorted(IDX[tuple(e)] for e in b)) for b in bloques))
def imagen(bloques, perm):
    return [[tuple(sorted((perm[x], perm[y]))) for x, y in b] for b in bloques]
def representantes():
    ids = {}; padre = []; todos = []
    def find(x):
        while padre[x] != x: padre[x] = padre[padre[x]]; x = padre[x]
        return x
    for b in patrones(K):
        ids[serial(b)] = len(todos); todos.append([list(x) for x in b]); padre.append(len(padre))
    g1 = [1, 0, 2, 3, 4, 5]; g2 = [1, 2, 3, 4, 5, 0]          # generan S_6
    for i, b in enumerate(todos):
        for g in (g1, g2):
            a, c = find(i), find(ids[serial(imagen(b, g))])
            if a != c: padre[a] = c
    reps = {}
    for i in range(len(todos)): reps.setdefault(find(i), todos[i])
    return list(reps.values()), len(todos)
def extensiones(bloques):
    """Cada par (i, 6) entra en un bloque que no toca a i ni a 6, o abre un bloque nuevo."""
    bl = [list(b) for b in bloques]; toca = [set(x for e in b for x in e) for b in bl]
    def rec(i):
        if i == K: yield [list(b) for b in bl]; return
        for j in range(len(bl)):
            if i not in toca[j] and 6 not in toca[j]:
                bl[j].append((i, 6)); toca[j].add(i); toca[j].add(6)
                yield from rec(i + 1)
                bl[j].pop(); toca[j].discard(i); toca[j].discard(6)
        bl.append([(i, 6)]); toca.append({i, 6}); yield from rec(i + 1); bl.pop(); toca.pop()
    yield from rec(0)
if __name__ == "__main__":
    modo = sys.argv[1]; t0 = time.time()
    if modo == "reps":
        reps, n = representantes(); json.dump(reps, open(os.path.join(AQUI, "reps6.json"), "w"))
        print("patrones etiquetados de 6 puntos: %d; orbitas de S_6: %d (%.1f s)" % (n, len(reps), time.time() - t0))
    else:
        i0, n = int(sys.argv[2]), int(sys.argv[3]); reps = json.load(open(os.path.join(AQUI, "reps6.json")))
        rng = random.Random(7); perms = list(itertools.permutations(range(7))); rng.shuffle(perms)
        porPrimero = {v: [p for p in perms if p[0] == v] for v in range(7)}
        tot = sin = peor = suma = casos = 0
        for idx in range(i0, len(reps), n):
            r = [[tuple(e) for e in b] for b in reps[idx]]
            for ext in extensiones(r):
                tot += 1
                listas = [perms] if modo == "correr" else [porPrimero[v] for v in range(7)]
                for lista in listas:
                    casos += 1; ok = False
                    for m, sigma in enumerate(lista):
                        om = orden_de_lugares(7, ext, sigma)
                        if om is not None:
                            if tot % 1000 == 0: assert control_F(7, ext, sigma, om)
                            ok = True; suma += m + 1; peor = max(peor, m + 1); break
                    if not ok: sin += 1; print("SIN ORDEN VALIDO:", ext, "lista", lista[0][0], flush=True)
        print("FIN %s parte %d de %d: patrones de 7 puntos %d; casos %d; sin orden valido %d; ordenes probados: promedio %.2f, maximo %d (%.0f s)" % (modo, i0, n, tot, casos, sin, suma / max(1, casos - sin), peor, time.time() - t0), flush=True)
