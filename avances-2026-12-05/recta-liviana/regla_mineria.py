# Mineria de los certificados del Teorema RL5 (certs_liviano_gp.jsonl.gz): forma de sigma y estructura de omega.
# Uso: python3 regla_mineria.py > regla_mineria.log
import gzip, json, collections, itertools, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import regla_lib as RL, regla_reglas as RR

def nombre(x):
    x = x.strip()
    if x.startswith("("): t = eval(x); return "v%s%s" % (t[1][1:], t[2][1:])
    return x
def inversiones(a, b):
    """Pares en orden distinto entre las listas a y b (mismos elementos)."""
    pb = {x: i for i, x in enumerate(b)}; return sum(1 for i, j in itertools.combinations(range(len(a)), 2) if pb[a[i]] > pb[a[j]])
def es_cebolla(om, ult):
    """Cada lugar con ultima etapa s esta afuera (a la izquierda o a la derecha) de todos los de ultima etapa > s."""
    pos = {u: i for i, u in enumerate(om)}
    for u in om:
        prof = [pos[v] for v in om if ult[v] > ult[u]]
        if prof and min(prof) < pos[u] < max(prof): return False
    return True

L = [json.loads(l)["datos"] for l in gzip.open(os.path.join(AQUI, "certs_liviano_gp.jsonl.gz"), "rt")]
c_sig = collections.Counter(); c_pri = collections.Counter(); c_inv = collections.Counter(); c_k = collections.Counter()
c_om = collections.Counter(); dist = collections.Counter(); c_ceb = collections.Counter(); c_dying = collections.Counter()
c_camara_tmin = 0; ncam = 0
for d in L:
    k = d["k"]; c_k[k] += 1; o = [int(ch) for ch in d["orden"]]
    I = RL.Inst(k, [[tuple(p) for p in gr] for gr in d["pos"]], d["nfree"])
    hay_tmin = False
    for co in d["construcciones"]:
        sg = [int(x[1:]) for x in co["sigma"]]; om = [nombre(x) for x in co["omega"]]
        resto = [x for x in o if x != sg[0]]
        if sg[1:] == resto: c_sig["libre + resto en el orden de la camara"] += 1; c_pri[o.index(sg[0])] += 1
        else: c_sig["otro"] += 1
        c_inv[inversiones(sg[1:], [x for x in o if x != sg[0]])] += 1
        if k < 5: continue
        # omega contra las reglas (se compara solo el orden de los lugares con pares; omega y su inverso son equivalentes)
        conp = [u for u in om if I.pares[u]]
        best = None
        for r in ("tmin", "tmax", "tmax_smax", "smin", "smax", "ult"):
            ro = [u for u in RR.regla(r)(I, sg) if I.pares[u]]
            inv = min(inversiones(conp, ro), inversiones(conp[::-1], ro))
            if best is None or inv < best[0]: best = (inv, r)
            if r == "tmin":
                tot = len(conp) * (len(conp) - 1) // 2; dist[round(10 * inv / max(1, tot))] += 1
                if inv == 0: c_om["igual a tmin (o su inverso)"] += 1; hay_tmin = True
        c_om["regla mas cercana: " + best[1]] += 1
        E = RL.etapas(I, sg); ult = {u: max(s for s, _ in E[u]) for u in conp}
        c_ceb[es_cebolla(conp, ult)] += 1
        # posicion relativa del anfitrion de la ficha que muere en cada etapa: primero, ultimo o en el medio (entre lugares con ficha)
        for s in range(k - 1):
            d_ = I.lugar_de[tuple(sorted((sg[s], sg[s + 1])))]
            if I.tipo[d_] != "u": c_dying["virtual"] += 1; continue
            con_f = [u for u in om if any(ss == s for ss, _ in E[u])]
            i = con_f.index(d_); c_dying["extremo" if i in (0, len(con_f) - 1) else "medio"] += 1
    if k == 5: ncam += 1; c_camara_tmin += hay_tmin
print("camaras por k:", dict(c_k))
print("sigma:", dict(c_sig)); print("primer punto de sigma (indice en el orden de la camara, 0 = el mas pesado), si sigma tiene la forma:", dict(sorted(c_pri.items())))
print("inversiones de sigma[1:] contra el orden de la camara:", dict(sorted(c_inv.items())))
print("omega (k = 5):", dict(c_om)); print("distancia a tmin, en decimos de los pares de lugares:", dict(sorted(dist.items())))
print("omega cebolla por ultima etapa de uso:", dict(c_ceb)); print("anfitrion de la ficha que muere, entre las clases con ficha:", dict(c_dying))
print("camaras de k = 5 con alguna construccion igual a tmin: %d de %d" % (c_camara_tmin, ncam))
