# Mide un certificado (parcial o completo) por muestreo: fraccion de puntos al azar de la camara restringida
# que no cae en ninguna region. Solo es una medida de avance; no prueba nada.
# Los puntos: pesos de R al azar ordenados por la camara; anfitriones al azar hasta 3 veces el peso maximo de R,
# con al menos uno >= el tercer punto de R.
# Uso: python3 medir.py CERT.json.gz [MUESTRAS] [SEMILLA]
import sys, gzip, json, random
import uneje_lib as U
import cubrir_ir as CI

def reconstruir(g, c):
    d = dict(c)
    if "omega" in d:
        lug = {str(x): x for x in U.lugares_IR(g)}
        lug.update({str(x): x for x in g.L})
        d["omega"] = [lug.get(x, x) for x in d["omega"]]
        if d["familia"] in ("OM", "LF") and "orden_completo" not in d:
            items = U.RF.lugares(U.RF.tablas(U.SubL(g, set(d.get("P", []))), {p: 1 for p in g.points}, d["sigma"]))
            m = {str(x): x for x in items}; d["omega"] = [m.get(str(x), x) for x in c["omega"]]
    if "filas_en_muestra" in c:
        d["filas"] = [[frozenset(cl) for cl in f] for f in c["filas_en_muestra"]]
    if d["familia"] == "LF" and "orden_completo" not in d and "orden" not in d:
        # LF de la primera version, sin filas guardadas: se pasa a su forma IR (misma region)
        import cubrir_ir as CI
        d = U.lf_a_ir(g, c["muestra"], d, CI.REGLA); d["muestra"] = c["muestra"]
    return d

if __name__ == "__main__":
    cert = json.load(gzip.open(sys.argv[1], "rt")); n = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
    g, _, _ = U.geo(cert["ci"]); o = [g.R[int(ch)] for ch in cert["orden"]]
    cons = [reconstruir(g, c) for c in cert["construcciones"]]
    pres = [CI.pre(g, c, c["muestra"]) for c in cons]
    fuera = []
    for _ in range(n):
        wR = sorted((rng.randint(1, 10**6) for _ in o), reverse=True); b = dict(zip(o, wR))   # enteros: aritmetica exacta
        while True:
            for u in g.L: b[u] = rng.randint(1, 3 * wR[0])
            if any(b[u] >= wR[2] for u in g.L): break
        if not any(CI.vale(g, c, p, b) for c, p in zip(cons, pres)): fuera.append(b)
    print("%s: %d construcciones; %d de %d puntos sin cubrir (%.2f %%)" % (sys.argv[1], len(cons), len(fuera), n, 100.0 * len(fuera) / n))
    for b in fuera[:8]:
        m = max(b[r] for r in g.R); print("   ", " ".join("%s=%.2f" % (k, v / m) for k, v in sorted(b.items())))
