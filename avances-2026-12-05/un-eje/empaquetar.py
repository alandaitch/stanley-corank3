# Junta los certificados de una carpeta en un solo archivo jsonl.gz (una linea por camara) y escribe su SHA-256.
# Uso: python3 empaquetar.py DIR SALIDA.jsonl.gz
#      python3 empaquetar.py desempaquetar PAQUETE.jsonl.gz DIR
import sys, os, gzip, json, glob, hashlib
if sys.argv[1] == "desempaquetar":
    os.makedirs(sys.argv[3], exist_ok=True)
    for l in gzip.open(sys.argv[2], "rt"):
        d = json.loads(l)
        with gzip.open(os.path.join(sys.argv[3], d["archivo"]), "wt") as fh: json.dump(d["cert"], fh)
else:
    d, sal = sys.argv[1], sys.argv[2]
    with gzip.open(sal, "wt") as fh:
        for p in sorted(glob.glob(os.path.join(d, "cert_*.json.gz"))):
            fh.write(json.dumps({"archivo": os.path.basename(p), "cert": json.load(gzip.open(p, "rt"))}) + "\n")
    h = hashlib.sha256(open(sal, "rb").read()).hexdigest()
    print("%s  %s  %d bytes" % (h, os.path.basename(sal), os.path.getsize(sal)))
