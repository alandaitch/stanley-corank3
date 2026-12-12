# Revision independiente: vectores de la camara con TODOS los anfitriones <= el tercer punto de R (fuera de la restriccion del texto):
# verifica que igual alguna construccion del certificado final los cubre (explica el unsat del modo "none").
import sys, os, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
cf = L.configuraciones(); rng = random.Random(3); fin = {}
for d in L.cargar_certs():
    k = (d["cert"]["ci"], d["cert"]["orden"])
    if d["pasada"] == 2 or k not in fin: fin[k] = d["cert"]
st = collections.Counter(); sin = collections.Counter()
for k, c in sorted(fin.items()):
    geo = L.Geo(cf[k[0]]); ets = [L.construir(geo, x)[0] for x in c["construcciones"]]
    for _ in range(100):
        esc = rng.choice([3, 6, 12, 50]); r = sorted((rng.randint(1, esc) for _ in range(5)), reverse=True); a = {}
        for ch, v in zip(k[1], r): a["r" + ch] = v
        for u in geo.hosts: a[u] = rng.randint(1, r[2])
        st["puntos"] += 1
        if not any(L.region_num(a, et) for et in ets): st["sin construccion"] += 1; sin[k] += 1
print(dict(st), "por camara:", dict(sin))
