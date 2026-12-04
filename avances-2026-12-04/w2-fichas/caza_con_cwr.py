# Toma las instancias que la busqueda de contraejemplos (caza_gp.log, de otra IA) dejo sin decidir o sin pila (P1),
# y les busca un certificado de dos escalas (familia CWR). Si lo halla, arma Gamma completo y lo controla.
import json, sys, os, re
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import cadenas_wr as WR, cadenas_w as CW
from sondeo_general import GeoGen
from gp5_4_ag_lib import full_check_3axis
vistos = set(); tot = con = sin = malos = chk = 0
for linea in open(os.path.join(AQUI, "caza_gp.log")):
    if '{"k"' not in linea: continue
    if not ("tope" in linea or "sin_P1" in linea): continue
    js = linea[linea.index('{"k"'):].strip()
    try: d = json.loads(js)
    except Exception: continue
    clave = json.dumps(d, sort_keys=True)
    if clave in vistos: continue
    vistos.add(clave)
    pos = [[tuple(p) for p in grupo] for grupo in d["pos"]]
    g = GeoGen(d["k"], pos, d["nl"])
    a = {r: w for r, w in zip(g.R, d["wR"])}
    if len(d["wL"]) != len(g.L): print("formato raro, salteo"); continue
    a.update({u: w for u, w in zip(g.L, d["wL"])})
    tot += 1
    c = WR.certificado_cwr(g, a)
    if c is None: sin += 1; print("SIN CWR:", js[:300]); continue
    con += 1
    if sum(a.values()) <= 130:
        ok, msg = full_check_3axis(g, a, c[0]); chk += 1
        if not ok: malos += 1; print("CERTIFICADO MALO", js[:200], msg)
print("instancias sin decidir de caza_gp.log: %d; con certificado CWR %d (p >= 1); sin CWR %d; Gamma chequeados %d, malos %d" % (tot, con, sin, chk, malos))
