# Revision independiente: recuentos de los certificados contra las cifras del texto y resumen de los registros de z3.
import sys, os, json, collections, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
cf = L.configuraciones(); certs = L.cargar_certs()
por = collections.defaultdict(list)
for d in certs: por[d["pasada"]].append(d)
print("certificados por pasada:", {k: len(v) for k, v in por.items()})
for k, v in por.items():
    print(" pasada", k, "estados del autor:", dict(collections.Counter(d["cert"]["estado"] for d in v)))
cub1 = [d for d in por[1] if d["cert"]["estado"] == "unsat"]; cub2 = [d for d in por[2] if d["cert"]["estado"] == "unsat"]
cut1 = [d for d in por[1] if d["cert"]["estado"] != "unsat"]; cut2 = [d for d in por[2] if d["cert"]["estado"] != "unsat"]
print("pasada 1: cubiertas", len(cub1), "cortadas", len(cut1), "cortadas por conf:", dict(collections.Counter(d["cert"]["ci"] for d in cut1)))
print("pasada 2: cubiertas", len(cub2), "cortadas", [(d["cert"]["ci"], d["cert"]["orden"]) for d in cut2])
def nc(ds): return sum(len(d["cert"]["construcciones"]) for d in ds)
print("construcciones de las cubiertas: pasada 1:", nc(cub1), "max", max(len(d["cert"]["construcciones"]) for d in cub1), "; pasada 2:", nc(cub2), "max", max(len(d["cert"]["construcciones"]) for d in cub2))
fam = collections.Counter()
for d in cub1 + cub2:
    for x in d["cert"]["construcciones"]: fam[x["familia"]] += 1
print("familias en las", len(cub1 + cub2), "cubiertas por el programa:", dict(fam))
# 157: cuantas cubiertas
cls = {}
for d in cub1 + cub2: cls[(d["cert"]["ci"], d["cert"]["orden"])] = 1
print("conf 157: claves cubiertas por el programa (union de pasadas):", sum(1 for k in cls if k[0] == 157))
# IR que empieza en R
def ir_desde_R(c): return sum(1 for x in c["construcciones"] if x["familia"] == "IR" and x["orden"][0].startswith("r"))
sin = [d for d in cub1 if ir_desde_R(d["cert"]) == 0]
print("pasada 1, cubiertas sin construcciones IR que empiezan en R:", len(sin), "de", len(cub1), [(d["cert"]["ci"], d["cert"]["orden"]) for d in sin])
cua = [d for d in cub1 + cub2 if ir_desde_R(d["cert"]) == 0]
print("pasadas 1 y 2 (296 cubiertas), sin IR desde R:", len(cua))
# pilas explicitas
def npilas(geo, c):
    tot = 0
    for x in c["construcciones"]:
        et, _ = L.construir(geo, x); n = 1
        for e in et: n *= len(e["opts"])
        tot += n
    return tot
tot_all = 0; tot_fin = 0; fin = {}
for d in certs:
    geo = L.Geo(cf[d["cert"]["ci"]]); n = npilas(geo, d["cert"]); tot_all += n
    if d["pasada"] == 2 or (d["cert"]["ci"], d["cert"]["orden"]) not in fin: fin[(d["cert"]["ci"], d["cert"]["orden"])] = n
print("pilas explicitas: en los 314 certificados:", tot_all, "; en los 298 finales:", sum(fin.values()))
import gzip
c = json.load(gzip.open(os.path.join(L.AQUI, "pruebas", "ir_40123.json.gz"), "rt")); geo = L.Geo(cf[175])
print("175/40123: construcciones", len(c["construcciones"]), "pilas explicitas", npilas(geo, c), "IR desde R:", ir_desde_R(c), "IR totales:", sum(1 for x in c["construcciones"] if x["familia"] == "IR"))
# resumen de los registros z3
for modo in ("ge", "gt", "none", "ge_enteros"):
    fn = "revision_uneje_z3_%s.jsonl" % modo
    if not os.path.exists(fn): continue
    r = [json.loads(l) for l in open(fn)]
    print("z3 modo", modo, ":", len(r), "registros; por pasada y resultado:", {str(k): v for k, v in sorted(collections.Counter((x["pasada"], x["z3"]) for x in r).items())})
    print("   tiempo z3 total %.1f s, max %.1f s; armado total %.1f s" % (sum(x["seg_z3"] for x in r), max(x["seg_z3"] for x in r), sum(x["seg_armado"] for x in r)))
    # certificados finales: pasada 2 si existe, si no pasada 1
    finz = {}
    for x in r:
        k = (x["ci"], x["orden"])
        if x["pasada"] == 2 or k not in finz: finz[k] = x
    print("   298 finales: unsat", sum(1 for x in finz.values() if x["z3"] == "unsat"), "; no unsat:", [(k, x["z3"]) for k, x in sorted(finz.items()) if x["z3"] != "unsat"])
    print("   discrepancias con el estado del autor (autor unsat, yo no / autor no-unsat, yo unsat):",
          [(x["pasada"], x["ci"], x["orden"], x["z3"]) for x in r if (x["estado_autor"] == "unsat") != (x["z3"] == "unsat")])
