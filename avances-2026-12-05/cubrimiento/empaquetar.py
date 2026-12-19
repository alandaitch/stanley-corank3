# Empaqueta o desempaqueta los certificados. Un paquete es un .jsonl.gz con una linea por camara: {"archivo": ruta, "datos": certificado}.
# Uso: python3 empaquetar.py empaquetar PAQUETE.jsonl.gz DIR [DIR ...]
#      python3 empaquetar.py desempaquetar PAQUETE.jsonl.gz        (recrea las carpetas con un cert_*.json.gz por camara)
import sys, os, gzip, json, glob
modo, paquete = sys.argv[1], sys.argv[2]
if modo == "empaquetar":
    n = 0
    with gzip.open(paquete, "wt", compresslevel=9) as out:
        for d in sys.argv[3:]:
            for arch in sorted(glob.glob(os.path.join(d, "cert_*.json.gz"))):
                out.write(json.dumps({"archivo": arch, "datos": json.load(gzip.open(arch, "rt"))}, separators=(",", ":")) + "\n"); n += 1
            for arch in sorted(glob.glob(os.path.join(d, "resumen_*.jsonl"))):
                out.write(json.dumps({"archivo": arch, "texto": open(arch).read()}) + "\n")
    print("%s: %d certificados" % (paquete, n))
else:
    n = 0
    for l in gzip.open(paquete, "rt"):
        d = json.loads(l); os.makedirs(os.path.dirname(d["archivo"]), exist_ok=True)
        if "datos" in d:
            with gzip.open(d["archivo"], "wt") as fh: json.dump(d["datos"], fh)
            n += 1
        else: open(d["archivo"], "w").write(d["texto"])
    print("%s: %d certificados recreados" % (paquete, n))
