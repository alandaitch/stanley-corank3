# Revision independiente: (1) la formula z3 de la region coincide con mi evaluacion numerica en puntos al azar (construcciones de los certificados);
# (2) el conjunto omega de las construcciones OM es exactamente anfitriones + lugares virtuales de las rectas sin anfitrion;
# (3) el certificado antiguo de 175/40123 de CUB (877 construcciones) tiene esa cantidad.
import sys, os, json, random, gzip, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
import revision_uneje_lib as L
rng = random.Random(99); cf = L.configuraciones(); certs = L.cargar_certs(); st = collections.Counter()
for d in certs:
    c = d["cert"]; geo = L.Geo(cf[c["ci"]])
    for x in c["construcciones"]:
        if x["familia"] == "OM":
            hostl = {(min(i, j), max(i, j)) for ls in geo.pos for (i, j) in ls}
            esperado = set(geo.L) | {str(("v", "r%d" % i, "r%d" % j)) for i in range(5) for j in range(i + 1, 5) if (i, j) not in hostl}
            st["OM omega exacto" if set(x["omega"]) == esperado and len(x["omega"]) == len(esperado) else "OM omega DISTINTO"] += 1
V = {}
pool = [(d, x) for d in certs for x in d["cert"]["construcciones"]]
for _ in range(3000):
    d, x = rng.choice(pool); c = d["cert"]; geo = L.Geo(cf[c["ci"]]); et, _s = L.construir(geo, x)
    V = {p: z3.Real(p) for p in geo.points}; F = L.region_z3(z3, V, et)
    for _k in range(3):
        esc = rng.choice([2, 3, 5, 12])
        a = dict(x["muestra"]) if rng.random() < 0.3 else {p: rng.randint(1, esc) for p in geo.points}
        if rng.random() < 0.3:
            for p in rng.sample(geo.points, 2): a[p] = max(1, a[p] + rng.choice([-1, 1]))
        val = z3.simplify(z3.substitute(F, *[(V[p], z3.RealVal(a[p])) for p in geo.points]))
        zz = z3.is_true(val); assert zz or z3.is_false(val)
        nn = L.region_num(a, et); ee = L.region_num_explicita(a, et) is not None
        st["coinciden"] += (zz == nn == ee); st["DISTINTOS"] += (not (zz == nn == ee)); st["region verdadera"] += nn
print(dict(st))
# 877
try:
    c = json.load(gzip.open(os.path.join(L.AQUI, "..", "cubrimiento", "cert_1eje_gp5_175_40123.json.gz"), "rt"))
    ks = list(c.keys()) if isinstance(c, dict) else None
    cons = c["construcciones"] if isinstance(c, dict) and "construcciones" in c else c.get("datos", {}).get("construcciones")
    print("CUB cert_1eje_gp5_175_40123: claves", ks, "construcciones", len(cons), collections.Counter(y.get("familia") for y in cons))
    for fn in ("cert_1eje_gp5_175_01234.json.gz", "cert_1eje_gp5_175_01243.json.gz"):
        c2 = json.load(gzip.open(os.path.join(L.AQUI, "..", "cubrimiento", fn), "rt")); cc = c2["construcciones"] if "construcciones" in c2 else c2["datos"]["construcciones"]
        print(fn, len(cc), c2.get("estado"))
except Exception as e: print("no se pudo leer el certificado antiguo:", repr(e))
