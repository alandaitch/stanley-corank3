# Revision independiente: control de extremo a extremo por puntos. Para puntos enteros al azar de la camara (SIN restriccion):
#  - si todo anfitrion pesa a lo sumo el tercer punto de R: debe haber una pila de recta fija del certificado de RL5g (mi Lema 4);
#  - si algun anfitrion pesa mas que el tercero: debe haber una construccion del certificado del texto.
# Se reparte en pesos con muchos empates y pesos grandes. Uso: python3 revision_uneje_union.py SEMILLA POR_CAMARA
import sys, os, json, random, gzip, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
semilla, por = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(semilla); cf = L.configuraciones()
def canon(conf):
    M, S = conf
    return (tuple(sorted(tuple(sorted((tuple(l1), tuple(l2)))) for l1, l2 in M)), tuple(sorted(tuple(l) for l in S)))
IDX = {canon(c): i for i, c in enumerate(cf)}
lista = set(tuple(x) for x in json.load(open(os.path.join(L.AQUI, "revision_uneje_lista298.json"))))
RL = {}
for l in gzip.open(os.path.join(L.AQUI, "..", "recta-liviana", "certs_tercero_gp5_c3b.jsonl.gz"), "rt"):
    d = json.loads(l)["datos"]
    if d.get("k") != 5: continue
    k = (IDX[canon(d["conf"])], d["orden"])
    if k in lista: RL[k] = d["construcciones"]
fin = {}
for d in L.cargar_certs():
    k = (d["cert"]["ci"], d["cert"]["orden"])
    if d["pasada"] == 2 or k not in fin: fin[k] = d["cert"]
st = collections.Counter(); sin = []; t0 = time.time()
for k in sorted(lista):
    geo = L.Geo(cf[k[0]])
    etRL = [L.construir(geo, {"familia": "OM", "sigma": x["sigma"], "omega": x["omega"]})[0] for x in RL[k]]
    etC = [L.construir(geo, x)[0] for x in fin[k]["construcciones"]]
    for _ in range(por):
        esc = rng.choice([2, 3, 4, 6, 10, 30, 1000])
        r = sorted((rng.randint(1, esc) for _ in range(5)), reverse=True); a = {}
        for ch, v in zip(k[1], r): a["r" + ch] = v
        t = r[2]
        for u in geo.hosts: a[u] = max(1, t + rng.choice([-2, -1, 0, 0, 1, 2, rng.randint(-esc, esc)]))
        assert L.camara_ok(a, k[1])
        hip = all(a[u] <= t for u in geo.hosts)
        st["puntos"] += 1
        if hip:
            st["con hipotesis RL5g"] += 1
            ok = any(L.region_num(a, et) for et in etRL)
            if not ok: st["SIN pila (RL5g)"] += 1; sin.append((k, "RL5g", a))
        else:
            st["en el complemento"] += 1
            ok = any(L.region_num(a, et) for et in etC)
            if not ok: st["SIN pila (complemento)"] += 1; sin.append((k, "compl", a))
print(json.dumps(dict(st)), "seg %.0f" % (time.time() - t0))
print("sin pila (primeros):", [(s[0], s[1]) for s in sin[:20]])
print("sin pila por camara:", dict(collections.Counter(s[0] for s in sin)))
