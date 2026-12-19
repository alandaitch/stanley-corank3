# Revision independiente: reconstruye la lista de camaras "donde el Teorema L5 uso 3 ejes" (familia D).
# Lee ../cubrimiento/certs_gp5.jsonl.gz con una prueba estructurada (no por subcadena).
# Compara con camaras_3ejes.json (301, con la conf. 175), camaras_3ejes_sin175.json (298) y con los certificados del barrido.
import gzip, json, os, itertools, ast, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
CUB = os.path.join(AQUI, "..", "cubrimiento")

# indice de configuracion: se extraen las funciones puras de barrer_liviano.py sin importar z3
src = open(os.path.join(AQUI, "..", "recta-liviana", "barrer_liviano.py")).read()
tree = ast.parse(src)
ns = {"itertools": itertools}
for nd in tree.body:
    if isinstance(nd, ast.FunctionDef) and nd.name in ("rectas", "emparejamientos", "imagen", "configuraciones", "camaras"):
        exec(compile(ast.Module([nd], []), "x", "exec"), ns)
CONFS = ns["configuraciones"](5)
def canon(conf):
    M, S = conf
    return (tuple(sorted(tuple(sorted((tuple(l1), tuple(l2)))) for l1, l2 in M)), tuple(sorted(tuple(l) for l in S)))
IDX = {canon(c): i for i, c in enumerate(CONFS)}

todas = {}; dup = collections.Counter(); fam_cnt = collections.Counter(); sin_datos = 0
for l in gzip.open(os.path.join(CUB, "certs_gp5.jsonl.gz"), "rt"):
    d = json.loads(l)
    if "datos" not in d: sin_datos += 1; continue
    dd = d["datos"]; k = (IDX.get(canon(dd["conf"])), dd["orden"])
    usa3 = any(c.get("familia") == "D" for c in dd["construcciones"])
    for c in dd["construcciones"]: fam_cnt[c.get("familia")] += 1
    dup[k] += 1
    if k in todas and todas[k] != usa3: print("CONFLICTO entre duplicados", k)
    todas[k] = todas.get(k, False) or usa3
print("lineas sin 'datos':", sin_datos, "; claves (ci, orden):", len(todas), "; claves repetidas:", sum(1 for v in dup.values() if v > 1))
print("claves con ci None (conf no hallada en configuraciones(5)):", sum(1 for k in todas if k[0] is None))
print("familias en certs_gp5:", dict(fam_cnt))
L3 = sorted(k for k, v in todas.items() if v)
print("camaras con alguna construccion D:", len(L3), "; configuraciones:", len(set(c for c, _ in L3)))
print("sin la 175:", sum(1 for c, _ in L3 if c != 175), "; con ci=175:", [k for k in L3 if k[0] == 175])
a = json.load(open(os.path.join(AQUI, "camaras_3ejes.json"))); b = json.load(open(os.path.join(AQUI, "camaras_3ejes_sin175.json")))
sa = set((x, y) for x, y in a); sb = set((x, y) for x, y in b); s3 = set(L3)
print("camaras_3ejes.json:", len(a), "igual a la mia:", sa == s3, "; dif:", sorted(sa ^ s3)[:10])
print("camaras_3ejes_sin175.json:", len(b), "igual a la mia sin 175:", sb == set(k for k in s3 if k[0] != 175), "; dif:", sorted(sb ^ set(k for k in s3 if k[0] != 175))[:10])
# lista contra los certificados del barrido
cert = set()
for fn in ("certs_3ejes.jsonl.gz", "certs_3ejes_segunda.jsonl.gz"):
    for l in gzip.open(os.path.join(AQUI, fn), "rt"):
        d = json.loads(l); cert.add((d["cert"]["ci"], d["cert"]["orden"]))
print("claves en los certificados del barrido (union de las dos pasadas):", len(cert), "; igual a la lista de 298:", cert == sb)
# camaras con 3 ejes fuera de gp5 en otros archivos no se consideran (el texto es solo gp5)
# informacion de configuraciones: fusiones y hosts
import collections
print("distribucion por ci:", dict(collections.Counter(c for c, _ in sorted(sb))))
print("anfitriones por ci (|M|+|S|), nfree:", {c: (len(CONFS[c][0]) + len(CONFS[c][1]), max(0, 2 - len(CONFS[c][0]) - len(CONFS[c][1]))) for c in sorted(set(c for c, _ in sb))})
json.dump(sorted(sb), open(os.path.join(AQUI, "revision_uneje_lista298.json"), "w"))
