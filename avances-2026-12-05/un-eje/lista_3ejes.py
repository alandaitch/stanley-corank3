# Lista de camaras de gp5 cuyo certificado del Teorema L5 usa la familia D (3 ejes).
# Lee ../cubrimiento/certs_gp5.jsonl.gz y traduce cada configuracion a su indice en barrer_liviano.configuraciones(5).
# Escribe camaras_3ejes.json: lista de [indice, orden].
import gzip, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "recta-liviana"))
import barrer_liviano as BL
def canon(conf):
    M, S = conf
    return (tuple(sorted(tuple(sorted((tuple(l1), tuple(l2)))) for l1, l2 in M)), tuple(sorted(tuple(l) for l in S)))
confs = BL.configuraciones(5); idx = {canon(c): i for i, c in enumerate(confs)}
out = []; falta = 0
for l in gzip.open(os.path.join(AQUI, "..", "cubrimiento", "certs_gp5.jsonl.gz"), "rt"):
    d = json.loads(l)
    if "datos" not in d: continue
    if '"D"' not in json.dumps(d["datos"].get("construcciones", d["datos"])): continue
    k = canon(d["datos"]["conf"])
    if k not in idx: falta += 1; continue
    out.append([idx[k], d["datos"]["orden"]])
json.dump(sorted(out), open(os.path.join(AQUI, "camaras_3ejes.json"), "w"))
print("camaras con D: %d; sin indice: %d; configuraciones distintas: %d" % (len(out), falta, len(set(c for c, _ in out))))
print(sorted(set(c for c, _ in out)))
