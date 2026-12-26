# Lectura de un certificado: familias, tamanos de P y los ultimos puntos de z3 normalizados por el peso maximo de R.
# Uso: python3 analizar.py CERT.json.gz [CUANTOS]
import sys, gzip, json, collections
d = json.load(gzip.open(sys.argv[1], "rt")); n = int(sys.argv[2]) if len(sys.argv) > 2 else 15
cs = d["construcciones"]; print(d.get("estado"), len(cs), collections.Counter(c["familia"] for c in cs))
print("tamanos de P:", sorted(collections.Counter(len(c["P"]) for c in cs if c["familia"] == "LF").items()))
for c in cs[-n:]:
    a = c["muestra"]; m = max(a[r] for r in a if r.startswith("r"))
    print(c["familia"], c.get("P", c.get("orden")), " ".join("%s=%.3f" % (k, v / m) for k, v in sorted(a.items())))
