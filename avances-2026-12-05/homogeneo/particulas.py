# R con todos los pesos iguales: la condicion (F) del Lema de fichas es un proceso de particulas con exclusion.
# Patron: una particion de los pares de R en emparejamientos (un bloque = los pares cuya recta pasa por un mismo lugar).
# Sitios 1..k-1. Para un orden sigma de R, el lugar u tiene el conjunto de etapas S(u): la posicion en sigma del primer
# punto de cada par de u. Cada tramo [p, q] de S(u) lleva una particula del sitio p-1 al sitio q (p = 1: nace).
# Disparar u es legal si cada origen esta ocupado y cada destino esta vacio. Hay que disparar cada lugar una vez.
# Un orden de disparo legal es un orden omega de los lugares con (F). Ver RESULTADO.md.
# Uso:
#   python3 particulas.py exhaustivo K          -> todos los patrones etiquetados con K puntos (K <= 6)
#   python3 particulas.py primero K             -> igual, pero con cada punto obligado a ir primero
#   python3 particulas.py azar K CANT PFUS BLOQUE SEMILLA
import itertools, sys, random, time
def etapas_de(k, bloques, sigma):
    pos = [0] * k
    for i, v in enumerate(sigma): pos[v] = i + 1
    return [sorted(min(pos[x], pos[y]) for x, y in b) for b in bloques]
def saltos(S):
    """Mascaras (origenes, destinos) de un conjunto de etapas ordenado. Bit i = sitio i."""
    src = dst = 0; i = 0
    while i < len(S):
        j = i
        while j + 1 < len(S) and S[j + 1] == S[j] + 1: j += 1
        if S[i] >= 2: src |= 1 << (S[i] - 1)
        dst |= 1 << S[j]
        i = j + 1
    return src, dst
def tipos(k, bloques, sigma):
    out = {}
    for S in etapas_de(k, bloques, sigma):
        t = saltos(S); out[t] = out.get(t, 0) + 1
    return out
def secuenciable(tp):
    """tp: dict tipo -> cantidad. Devuelve la lista de tipos en un orden de disparo legal, o None. Busqueda completa con memoria."""
    claves = list(tp); cuentas = [tp[c] for c in claves]; vistos = set()
    def rec(e, quedan):
        if quedan == 0: return []
        key = tuple(cuentas)
        if key in vistos: return None
        vistos.add(key)
        for i, (src, dst) in enumerate(claves):
            if cuentas[i] and (e & src) == src and not (e & dst):
                cuentas[i] -= 1
                r = rec((e & ~src) | dst, quedan - 1)
                cuentas[i] += 1
                if r is not None: return [claves[i]] + r
        return None
    return rec(0, sum(cuentas))
def orden_de_lugares(k, bloques, sigma):
    """Devuelve la lista de indices de bloques en orden de disparo (el orden omega), o None."""
    r = secuenciable(tipos(k, bloques, sigma))
    if r is None: return None
    porTipo = {}
    for i, S in enumerate(etapas_de(k, bloques, sigma)): porTipo.setdefault(saltos(S), []).append(i)
    return [porTipo[t].pop() for t in r]
def control_F(k, bloques, sigma, omega):
    """Control directo de (F) a pesos iguales: para todo segmento inicial P y toda etapa s, |T_s ∩ P| - |T_{s+1} ∩ P| en {0, 1}."""
    E = etapas_de(k, bloques, sigma); cuenta = [0] * (k + 2)
    for i in omega:
        for s in E[i]: cuenta[s] += 1
        for s in range(1, k):
            if cuenta[s] - cuenta[s + 1] not in (0, 1): return False
    return all(cuenta[s] == k - s for s in range(1, k + 1))
def patrones(k):
    """Todas las particiones de los pares de {0..k-1} en emparejamientos."""
    E = list(itertools.combinations(range(k), 2)); n = len(E)
    masks = [(1 << a) | (1 << b) for a, b in E]; bl = []; bm = []
    def rec(i):
        if i == n: yield [list(b) for b in bl]; return
        m = masks[i]
        for j in range(len(bl)):
            if not (bm[j] & m):
                bm[j] |= m; bl[j].append(E[i]); yield from rec(i + 1); bl[j].pop(); bm[j] ^= m
        bl.append([E[i]]); bm.append(m); yield from rec(i + 1); bl.pop(); bm.pop()
    yield from rec(0)
def patron_al_azar(k, rng, pfus=0.8, maxbloque=3):
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares); bloques = []
    for e in pares:
        c = [b for b in bloques if len(b) < maxbloque and all(not (set(e) & set(f)) for f in b)]
        if c and rng.random() < pfus: rng.choice(c).append(e)
        else: bloques.append([e])
    return bloques
if __name__ == "__main__":
    modo = sys.argv[1]; t0 = time.time()
    if modo in ("exhaustivo", "primero"):
        k = int(sys.argv[2]); rng = random.Random(1)
        perms = list(itertools.permutations(range(k))); rng.shuffle(perms)
        tot = sin = suma = peor = 0
        for bloques in patrones(k):
            tot += 1
            metas = [None] if modo == "exhaustivo" else list(range(k))
            for v in metas:
                ok = False; n = 0
                for sigma in perms:
                    if v is not None and sigma[0] != v: continue
                    n += 1
                    om = orden_de_lugares(k, bloques, sigma)
                    if om is not None:
                        assert control_F(k, bloques, sigma, om)
                        ok = True; suma += n; peor = max(peor, n); break
                if not ok: sin += 1; print("SIN ORDEN VALIDO:", bloques, "primero", v, flush=True)
        casos = tot * (1 if modo == "exhaustivo" else k)
        print("%s, k = %d: %d patrones etiquetados, %d casos; sin orden valido %d; ordenes probados: promedio %.2f, maximo %d (%.1f s)" % (modo, k, tot, casos, sin, suma / max(1, casos - sin), peor, time.time() - t0), flush=True)
    else:
        k, cant = int(sys.argv[2]), int(sys.argv[3]); pf = float(sys.argv[4]); mb = int(sys.argv[5]); rng = random.Random(int(sys.argv[6]))
        sin = 0; suma = 0; peor = 0
        for _ in range(cant):
            bloques = patron_al_azar(k, rng, pf, mb); ok = False
            for n in range(3000):
                sigma = list(range(k)); rng.shuffle(sigma)
                om = orden_de_lugares(k, bloques, sigma)
                if om is not None:
                    assert control_F(k, bloques, sigma, om); ok = True; suma += n + 1; peor = max(peor, n + 1); break
            if not ok: sin += 1; print("SIN HALLAR en 3000 ordenes:", bloques, flush=True)
        print("azar, k = %d, pfus %.2f, bloque <= %d: %d patrones; sin hallar %d; ordenes probados: promedio %.2f, maximo %d (%.1f s)" % (k, pf, mb, cant, sin, suma / max(1, cant - sin), peor, time.time() - t0), flush=True)
