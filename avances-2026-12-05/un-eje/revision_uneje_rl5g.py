# Revision independiente (extra): comprueba con mi formula del Lema 4 y z3 el Teorema RL5g en las camaras pedidas:
# camara + "todo anfitrion pesa a lo sumo el tercer punto mas pesado de R" + fuera de las regiones de recta fija de RL = unsat.
# Uso: python3 revision_uneje_rl5g.py lista|todas SALIDA.jsonl TOPE_SEG [TRABAJADOR CANTIDAD]
import sys, os, json, gzip, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
import revision_uneje_lib as L
modo, salida, tope = sys.argv[1], sys.argv[2], int(sys.argv[3])
W, NW = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
cf = L.configuraciones()
lista = set(tuple(x) for x in json.load(open(os.path.join(L.AQUI, "revision_uneje_lista298.json"))))
RL = os.path.join(L.AQUI, "..", "recta-liviana", "certs_tercero_gp5_c3b.jsonl.gz")
hechos = set()
if os.path.exists(salida):
    for l in open(salida): d = json.loads(l); hechos.add((d["ci"], d["orden"]))
visto = set()
def canon(conf):
    M, S = conf
    return (tuple(sorted(tuple(sorted((tuple(l1), tuple(l2)))) for l1, l2 in M)), tuple(sorted(tuple(l) for l in S)))
IDX = {canon(c): i for i, c in enumerate(cf)}
for l in gzip.open(RL, "rt"):
    d = json.loads(l)["datos"]
    if d.get("k") != 5: continue
    d["ci"] = IDX[canon(d["conf"])]
    k = (d["ci"], d["orden"]); visto.add(k)
    if modo == "lista" and k not in lista: continue
    if k in hechos: continue
    if k[0] % NW != W: continue
    t0 = time.time(); geo = L.Geo(cf[d["ci"]]); V = {p: z3.Real(p) for p in geo.points}
    s = z3.Solver(); s.set("timeout", tope * 1000)
    for p in geo.points: s.add(V[p] > 0)
    o = [V["r" + ch] for ch in d["orden"]]
    for i in range(4): s.add(o[i] >= o[i + 1])
    for u in geo.hosts: s.add(V[u] <= o[2])
    for x in d["construcciones"]:
        et, sob = L.construir(geo, {"familia": "OM", "sigma": x["sigma"], "omega": x["omega"]})
        s.add(z3.Not(L.region_z3(z3, V, et)))
    r = s.check()
    reg = {"ci": d["ci"], "orden": d["orden"], "estado_autor": d["estado"], "z3": str(r), "construcciones": len(d["construcciones"]), "seg": round(time.time() - t0, 2)}
    with open(salida, "a") as fh: fh.write(json.dumps(reg) + "\n")
print("claves gp5 en el archivo RL:", len(visto), "; de la lista de 298 que faltan en RL:", sorted(lista - visto)[:10], len(lista - visto))
