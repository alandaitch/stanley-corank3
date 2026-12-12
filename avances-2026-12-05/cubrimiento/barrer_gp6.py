# Cubre todas las camaras (modulo el estabilizador) de una configuracion de prueba_gp6.CONF y guarda los certificados.
# Uso: python3 barrer_gp6.py NOMBRE DIR_SALIDA [TOPE]
import sys, os, json, gzip, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C, prueba_gp6 as P
nombre, dirsal = sys.argv[1], sys.argv[2]; tope = int(sys.argv[3]) if len(sys.argv) > 3 else 1800
os.makedirs(dirsal, exist_ok=True); conf = P.CONF[nombre]; reps, tamG = P.camaras_de(conf)
print("configuracion %s: estabilizador de orden %d, %d camaras" % (nombre, tamG, len(reps)), flush=True)
for o in reps:
    orden = "".join(map(str, o)); arch = os.path.join(dirsal, "cert_gp6_%s_%s.json.gz" % (nombre, orden))
    if os.path.exists(arch): continue
    t0 = time.time(); msgs = []
    ok, cons = C.cubrir_config(6, [], conf, 0, orden, tope, log=msgs.append, nombre="gp6_" + nombre)
    cuenta = {}
    for c in cons:
        cuenta[c["familia"]] = cuenta.get(c["familia"], 0) + 1; c.pop("muestra", None)
    if ok:
        with gzip.open(arch, "wt") as fh: json.dump({"tipo": "gp6", "conf": nombre, "pos": conf, "nfree": 0, "orden": orden, "construcciones": cons}, fh, default=str)
    print("gp6 %s orden %s: %s, %d construcciones %s, %.0f s" % (nombre, orden, "CUBIERTO" if ok else "NO CUBIERTO: " + (msgs[-1] if msgs else ""), len(cons), cuenta, time.time() - t0), flush=True)
print("FIN", flush=True)
