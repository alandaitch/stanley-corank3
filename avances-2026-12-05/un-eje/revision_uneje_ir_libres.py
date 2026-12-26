# Revision independiente (extra): el texto dice que para las IR que empiezan en un punto de R poner f primero o ultimo en omega
# "falla en general". Se mide: con la muestra de cada construccion IR (empieza en R) y un punto libre f de peso al azar,
# fraccion de casos donde la pila extendida (f primero / f ultimo en omega, mismas reglas de L) sigue siendo anidada en alguna eleccion.
import sys, os, json, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
rng = random.Random(11); cf = L.configuraciones(); st = collections.Counter()
for d in L.cargar_certs():
    c = d["cert"]
    if d["pasada"] != 1 or c["estado"] != "unsat": continue
    for x in c["construcciones"]:
        if x["familia"] != "IR" or not x["orden"][0].startswith("r"): continue
        if rng.random() > 0.15: continue
        geo2 = L.Geo(cf[c["ci"]], nfree_extra=1); a = dict(x["muestra"]); a["f0"] = rng.randint(1, 3 * max(a.values()))
        oc = list(x["orden_completo"]); st["IR desde R probadas"] += 1
        for nombre, om in (("f primero", ["f0"] + x["omega"]), ("f ultimo", x["omega"] + ["f0"])):
            try:
                et, _ = L.etapas(geo2, list(x["orden"]), omega=om, sigma=[y for y in oc if y in geo2.Rset])
                ok = L.region_num_explicita(a, et) is not None
            except AssertionError: ok = False
            st[nombre + (": sigue anidada" if ok else ": se rompe")] += 1
print(dict(st))
