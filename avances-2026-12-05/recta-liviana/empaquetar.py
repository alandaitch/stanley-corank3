# Empaqueta los certificados de un barrido en un .jsonl.gz con una linea por camara (sin rutas): {"nombre": archivo, "datos": certificado}.
# Uso: python3 empaquetar.py PAQUETE.jsonl.gz DIR [DIR ...]
import sys, os, gzip, json, glob
n = 0
with gzip.open(sys.argv[1], "wt", compresslevel=9) as out:
    for d in sys.argv[2:]:
        for arch in sorted(glob.glob(os.path.join(d, "cert_*.json.gz"))):
            out.write(json.dumps({"nombre": os.path.basename(arch), "datos": json.load(gzip.open(arch, "rt"))}, separators=(",", ":")) + "\n"); n += 1
print("%s: %d certificados" % (os.path.basename(sys.argv[1]), n))
