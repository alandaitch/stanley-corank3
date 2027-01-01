# Verificacion de los certificados de recta liviana con el verificador de OTRA IA (../cubrimiento/verificador_indep_geo.py y verificador_indep.py).
# Ese verificador fue escrito por otra IA desde las definiciones, sin leer los programas del autor, para el Teorema L5.
# Aca se reutilizan sin cambios: su geometria, su armado de la region de cada pila de recta fija y su control de la configuracion.
# Lo unico agregado es la hipotesis del teorema: V[anfitrion] <= V[punto de R numero COTA de la camara].
# Controles:
#   V1. Para cada certificado: las regiones de sus construcciones cubren la camara con la hipotesis (z3 responde unsat).
#   V2. El conjunto de (tipo, configuracion, camara) coincide con el del Teorema L5 (su enumeracion ya tiene verificacion independiente).
#   V3. En puntos enteros al azar que cumplen la hipotesis: alguna region contiene al punto, y su pila pasa el Lema 4 de la biblioteca de otra IA;
#       con masa chica, el ideal completo coincide con h.
# Uso: python3 verificar_liviano.py COTA SALIDA.jsonl I N PAQUETE.jsonl.gz [PAQUETE ...]     (certificados con indice = I mod N; reanuda)
#      python3 verificar_liviano.py resumen COTA SALIDA_*.jsonl ... -- PAQUETE.jsonl.gz ...     (junta resultados y hace V2)
import gzip, json, os, sys, time, random, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
def indice(cota, k): return -1 if cota == "ultimo" else min({"segundo": 1, "tercero": 2, "cuarto": 3}[cota], k - 1)
def leer(paquetes):
    for p in paquetes:
        for l in gzip.open(p, "rt"):
            d = json.loads(l)
            if "datos" in d: yield d["nombre"], d["datos"]
def tipo_de(c): return c.get("tipo") or "gp%d" % c.get("k", 5)
def claves_L5():
    claves = set(); cub = os.path.join(AQUI, "..", "cubrimiento")
    for nombre in ("certs_gp5.jsonl.gz", "certs_c3a.jsonl.gz", "certs_c3b.jsonl.gz", "certs_otros.jsonl.gz"):
        for l in gzip.open(os.path.join(cub, nombre), "rt"):
            d = json.loads(l)
            if "datos" in d: claves.add((d["datos"].get("tipo") or "gp5", json.dumps(d["datos"]["conf"]), d["datos"]["orden"]))
    return claves
if __name__ == "__main__":
    if sys.argv[1] == "resumen":
        cota = sys.argv[2]; i = sys.argv.index("--"); salidas, paquetes = sys.argv[3:i], sys.argv[i + 1:]
        res = {}
        for s in salidas:
            for l in open(s):
                d = json.loads(l); res[d["nombre"]] = d
        claves = set((tipo_de(c), json.dumps(json.loads(json.dumps(c["conf"]))), c["orden"]) for _, c in leer(paquetes))
        por = collections.Counter((r["tipo"], r["z3"]) for r in res.values())
        fallas = [r for r in res.values() if r["z3"] != "unsat" or r["msg"]]
        L5 = claves_L5()
        print("cota %s: certificados verificados %d; construcciones %d" % (cota, len(res), sum(r["n"] for r in res.values())))
        print("V1 por tipo:", "; ".join("%s %s: %d" % (t, z, v) for (t, z), v in sorted(por.items())))
        print("V2: claves de los paquetes %d; claves del Teorema L5 %d; faltan %d; sobran %d" % (len(claves), len(L5), len(L5 - claves), len(claves - L5)))
        print("V3: puntos al azar %d; pilas controladas %d; ideales completos %d" % (sum(r["puntos"] for r in res.values()), sum(r["pilas"] for r in res.values()), sum(r["ideales"] for r in res.values())))
        print("FALLAS: %d %s" % (len(fallas), [(r["nombre"], r["z3"], r["msg"]) for r in fallas[:5]]))
        sys.exit(0)
    import z3
    import verificador_indep_geo as G
    from verificador_indep import control_conf
    from gp5_4_ag_lib import check_1axis, full_check_1axis
    cota, salida, i0, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); paquetes = sys.argv[5:]
    assert cota in ("ultimo", "segundo", "tercero", "cuarto"); hechos = set()
    if os.path.exists(salida): hechos = set(json.loads(l)["nombre"] for l in open(salida))
    t0 = time.time(); m = 0
    with open(salida, "a") as out:
        for idx, (nombre, c) in enumerate(leer(paquetes)):
            if idx % n != i0 or nombre in hechos: continue
            rng = random.Random(nombre); tipo = tipo_de(c); c["tipo"] = tipo; k = G.K[tipo]
            rec = {"nombre": nombre, "tipo": tipo, "n": len(c["construcciones"]), "z3": "", "msg": control_conf(tipo, c), "puntos": 0, "pilas": 0, "ideales": 0}
            if c.get("estado") != "unsat": rec["msg"] += " estado del autor: %s" % c.get("estado")
            geo = G.geo_desde_cert(tipo, c["pos"], c["nfree"]); V = {p: z3.Real(p) for p in geo.points}
            regs = [G.construir(geo, {"familia": "OM", "sigma": cons["sigma"], "omega": cons["omega"]}) for cons in c["construcciones"]]
            s = z3.Solver(); s.set("timeout", 300000)
            for p in geo.points: s.add(V[p] > 0)
            for x, y in G.camara(c["orden"]): s.add(V[x] >= V[y])
            tope = G.rn(int(c["orden"][indice(cota, k)])); hosts = ["u%d" % j for j in range(len(c["pos"]))]
            for u in hosts: s.add(V[u] <= V[tope])
            if regs: s.add(z3.Not(z3.Or([G.to_z3(fo, V) for fo, _ in regs])))
            rec["z3"] = str(s.check())
            if rec["z3"] == "unsat" and rng.random() < 0.08:
                for _ in range(3):
                    o = [G.rn(int(ch)) for ch in c["orden"]]; ws = sorted((rng.randint(1, 30) for _ in range(k)), reverse=True); a = dict(zip(o, ws))
                    for u in hosts: a[u] = rng.randint(1, a[tope])
                    for p in geo.points:
                        if p not in a: a[p] = rng.randint(1, 40)
                    rec["puntos"] += 1; ok = False
                    for fo, datos in regs:
                        if G.eval_f(fo, a):
                            st = [(q, list(fila)) for q, fila in datos[1]]; bien, msg = check_1axis(geo, a, st); rec["pilas"] += 1
                            if bien and sum(a.values()) <= 110:
                                bien, msg = full_check_1axis(geo, a, st); rec["ideales"] += 1 if bien else 0
                            if not bien: rec["msg"] += " pila mala en %s: %s" % (a, msg)
                            ok = True; break
                    if not ok: rec["msg"] += " punto sin region: %s" % a
            out.write(json.dumps(rec) + "\n"); out.flush(); m += 1
    print("FIN verificacion %s parte %d de %d: %d certificados (%.0f s)" % (cota, i0, n, m, time.time() - t0), flush=True)
