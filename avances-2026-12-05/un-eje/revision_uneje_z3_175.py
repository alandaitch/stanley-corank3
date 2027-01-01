# Revision independiente: la configuracion 175 (7 anfitriones). El certificado de 40123 debe dar unsat.
# Los certificados parciales de 01234 y 01243 (sin G1) se corren como control: deben dar sat (no cierran).
import sys, json, time, os, gzip
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
import revision_uneje_lib as L
ARCH = ["ir_40123.json.gz", "ir2_01234.json.gz", "ir2_01243.json.gz", "irsem_01234.json.gz"]
cf = L.configuraciones(); modo = sys.argv[1]; tope = int(sys.argv[2])
for fn in ARCH:
    c = json.load(gzip.open(os.path.join(L.AQUI, "pruebas", fn), "rt"))
    assert c["ci"] == 175
    t0 = time.time(); geo = L.Geo(cf[175]); V = {p: z3.Real(p) for p in geo.points}
    s = z3.Solver(); s.set("timeout", tope * 1000)
    for p in geo.points: s.add(V[p] > 0)
    o = [V["r" + ch] for ch in c["orden"]]
    for i in range(4): s.add(o[i] >= o[i + 1])
    if modo == "ge": s.add(z3.Or([V[u] >= o[2] for u in geo.hosts]))
    elif modo == "gt": s.add(z3.Or([V[u] > o[2] for u in geo.hosts]))
    fam = {}
    for x in c["construcciones"]:
        et, sob = L.construir(geo, x)
        s.add(z3.Not(L.region_z3(z3, V, et))); fam[x["familia"]] = fam.get(x["familia"], 0) + 1
    t1 = time.time(); r = s.check(); t2 = time.time()
    print(json.dumps({"archivo": fn, "ci": 175, "orden": c["orden"], "estado_autor": c["estado"], "modo": modo, "z3": str(r), "hosts": len(geo.hosts), "nfree": len(geo.free),
                      "construcciones": len(c["construcciones"]), "familias": fam, "seg_armado": round(t1 - t0, 2), "seg_z3": round(t2 - t1, 2)}), flush=True)
