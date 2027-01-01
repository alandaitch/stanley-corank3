# Corolario B (prueba_HI2_INFORME.md §3.4): si el grafo de los pares fusionados es un bosque, sigma = "hijos antes que
# padres" (cada punto tiene a lo sumo un vecino fusionado posterior) sirve. Control con la busqueda completa (particulas.py)
# y con control_F. Control negativo: el mismo patron con sigma = padres antes que hijos.
# Uso: python3 prueba_HI2_bosque.py CANT SEMILLA
import sys, random, itertools, time
from prueba_HI2_lib import *

def patron_bosque(k, rng):
    """Patron al azar cuyo grafo de pares fusionados es un bosque. Arma un bosque al azar, reparte sus aristas en
    emparejamientos de tamano >= 2 y deja privados todos los demas pares."""
    while True:
        padre = {}
        orden = list(range(k)); rng.shuffle(orden)
        aristas = []
        for i in range(1, k):
            if rng.random() < 0.85:
                p = orden[rng.randrange(i)]; aristas.append((min(p, orden[i]), max(p, orden[i])))
        rng.shuffle(aristas); bl = []
        for e in aristas:
            c = [b for b in bl if all(not (set(e) & set(f)) for f in b)]
            if c and rng.random() < 0.9: rng.choice(c).append(e)
            else: bl.append([e])
        fus = [b for b in bl if len(b) >= 2]
        if not fus: continue
        usados = {frozenset(e) for b in fus for e in b}
        priv = [[e] for e in itertools.combinations(range(k), 2) if frozenset(e) not in usados]
        return fus + priv

def sigma_bosque(k, bl):
    ady = {v: set() for v in range(k)}
    for b in bl:
        if len(b) >= 2:
            for x, y in b: ady[x].add(y); ady[y].add(x)
    visto = set(); post = []
    def dfs(v, p):
        visto.add(v)
        for w in ady[v]:
            if w != p:
                assert w not in visto, "no es bosque"
                dfs(w, v)
        post.append(v)   # hijos antes que el padre
    for v in range(k):
        if v not in visto: dfs(v, None)
    return post

if __name__ == "__main__":
    cant, sem = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time()
    ok = neg_falla = 0; grado_max = 0
    for _ in range(cant):
        k = rng.choice([6, 7, 8, 9, 10, 12, 14]); bl = patron_bosque(k, rng)
        sg = sigma_bosque(k, bl)
        Ss = fusionados(k, bl, sg)
        f = [0] * (k + 1)
        for S in Ss:
            for s in S: f[s] += 1
        assert max(f) <= 1
        grado_max = max(grado_max, max(grado_fusionado(k, bl)))
        om = orden_de_lugares(k, bl, sg) if False else None
        from particulas import orden_de_lugares as odl
        om = odl(k, bl, sg)
        if om is not None and control_F(k, bl, sg, om): ok += 1
        else: print("FALLA", bl, sg)
        if not completo(k, bl, list(reversed(sg))): neg_falla += 1
    print("bosques: %d patrones (grado fusionado maximo visto %d); sigma hijos-antes-que-padres valido en %d; "
          "control negativo (sigma invertido) sin omega en %d (%.0f s)" % (cant, grado_max, ok, neg_falla, time.time() - t0))
