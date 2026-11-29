"""Certificados TX' (smax=0), TP-tipo (smax=1) y TL (smax>=2) en perfiles de fuera_101.json y grillas.
Verificacion propia. Uso: python3 r3_t1_certs.py <grupo> <salida.json> <tiempo> <i0> <i1>"""
import json, sys, time
sys.path.insert(0, '.')
from r3_run import *  # noqa
import grandes as G
import nucleo as K

grupo, salida = sys.argv[1], sys.argv[2]
tiempo = int(sys.argv[3]) if len(sys.argv) > 3 else 40
casos = []
if grupo == "fuera":
    d = json.load(open(os.path.join(AUT, "registros", "fuera_101.json")))
    vis = set()
    for pf in d["perfiles"]:
        key = (tuple(pf["rayos"]), tuple(pf["ext"]))
        if key in vis: continue
        vis.add(key)
        casos.append((pf["nom"], key[0], key[1], pf["clase"]))
elif grupo == "grillas":
    for mm, nn in [(3, 8), (3, 9), (4, 10), (5, 12), (5, 7), (6, 7)]:
        for inf in ([(1, 0, 0)], [(1, 0, 0), (0, 1, 0)]):
            m, R = G.grilla(mm, nn, inf)
            p = mm * nn
            r, e = K.perfil(m, R, p)
            casos.append(("grilla%dx%d+%d" % (mm, nn, len(inf)), r, e, "?"))
i0, i1 = int(sys.argv[4]), int(sys.argv[5])
out = []
for nom, r, e, cl in casos[i0:i1]:
    fila = {"nom": nom, "rayos": list(r), "ext": list(e), "clase_autor": cl}
    for smax in (0, 1, 3):
        t0 = time.time()
        try:
            o, s = certificado(r, e, smax, tiempo=tiempo, tope=3)
        except Exception as ex:
            fila["s%d" % smax] = "error %r" % ex; continue
        if s is None:
            fila["s%d" % smax] = "sin certificado"
            continue
        v = chequear(r, e, o, s)
        fila["s%d" % smax] = v
        fila["s%d_orden" % smax] = o
        fila["s%d_puentes" % smax] = [list(k[1]) for k in s if k[0] == "z"]
        fila["s%d_seg" % smax] = round(time.time() - t0, 1)
        if v == "ok": break
    print(json.dumps(fila), flush=True)
    out.append(fila)
    json.dump(out, open(salida, "w"), indent=0)
