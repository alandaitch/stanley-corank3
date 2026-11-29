"""Muestreo de la cobertura (seccion 11): 30 perfiles. Para cada uno:
- clase propia: Q colineal / (*) directa (r3_t2_estrella) / si no, certificado TX'/TL;
- arma la pila con pared: 10.1' via el D' propio de la segunda revision (revision/continuacion/avances-2,
  no es codigo del autor) pegado sobre E(orden+[g]); o las marcas TX'/TL (r3_tl);
- verifica el ideal con un verificador 3D propio contra hvec_perfil, a en {1,2,3}.
Uso: python3 r3_t3_cobertura.py semilla cuantos_cat cuantos_grandes"""
import sys, os, random, json
sys.path.insert(0, '.')
from r3_run import *  # noqa  (agrega la carpeta del autor al final de sys.path, solo para datos)
sys.path.insert(1, os.path.join(AQUI, '..', 'avances-2'))
import r2_nucleo as R2
from r3_t2_estrella import datos, directa  # noqa
import grandes as G

def ver3d(I, hv):
    S = set(I)
    for (x, y, z) in S:
        for v in ((x-1, y, z), (x, y-1, z), (x, y, z-1)):
            if min(v) >= 0 and v not in S: return "cierre"
    degs = set()
    for (x, y, z) in S:
        if (x+1, y, z) not in S and (x, y+1, z) not in S and (x, y, z+1) not in S:
            degs.add(x+y+z)
    if len(degs) != 1: return "puro %s" % sorted(degs)[:4]
    hil = [0]*(max(degs)+1)
    for (x, y, z) in S: hil[x+y+z] += 1
    return "ok" if hil == list(hv) else "hilbert"

def perfil_de(m, R, p):
    rayos = sorted((len(L)-1 for L in R if p in L), reverse=True)
    ext = sorted((len(L) for L in R if p not in L and len(L) >= 3), reverse=True)
    return rayos, ext

def caso_101(m, R, p, rayos, ext, pesos=(1, 2, 3)):
    pts = list(range(m))
    Sp = [q for q in pts if q != p]
    Gs = R2.Geo(Sp, [frozenset(L) for L in R], {q: 1 for q in Sp})
    Gm = R2.gamma_simple(Gs)
    if Gm is None: return "D' sin pila"
    g = rayos[0]; orden = rayos[1:]
    E = R2.escalera(list(orden) + [g])
    sec = {(u[0], u[2]) for u in Gm if u[1] == 0}
    if not sec <= E: return "seccion fuera de E"
    res = []
    for a in pesos:
        I = {(x, y + a, z) for (x, y, z) in Gm} | {(x, y, z) for (x, z) in E for y in range(a)}
        res.append(ver3d(I, hvec_perfil(rayos, ext, a)))
    return "ok" if all(r == "ok" for r in res) else str(res)

sem, ncat, ngr = map(int, sys.argv[1:4])
rng = random.Random(sem)
cands = []
for m in (8, 9, 10):
    for pts, lines in R2.catalogo(m):
        cands.append(("cat%d" % m, m, [sorted(L) for L in R2.Geo(pts, lines, {q: 1 for q in pts}).lines]))
rng.shuffle(cands)
fam = G.familia()
rng.shuffle(fam)
muestra, vis = [], set()
def toma(lista, cuantos):
    k = 0
    for nom, m, R in lista:
        if k >= cuantos: break
        p = rng.randrange(m)
        rayos, ext = perfil_de(m, R, p)
        key = (tuple(rayos), tuple(ext))
        if key in vis or sum(rayos) > 45: continue
        vis.add(key); muestra.append((nom, m, R, p, rayos, ext)); k += 1
toma(cands, ncat); toma(fam, ngr)
for nom, m, R, p, rayos, ext in muestra:
    W, e2 = lineas_perfil(rayos, ext)
    if all(g == 1 for g in rayos) and W in ext:
        print(nom, p, rayos, ext[:6], "clase Q colineal (piso unico, trivial)"); continue
    W_, K_, k_, J_, Rr = datos(rayos, ext, e2)
    est = directa(rayos[1:], k_, J_, Rr)
    if est:
        v = caso_101(m, R, p, rayos, ext)
        print(nom, p, rayos, ext[:6], "clase 10.1'", v, flush=True)
    else:
        o, s = certificado(rayos, ext, 3, tiempo=30, tope=3)
        v = chequear(rayos, ext, o, s) if s else "sin certificado"
        print(nom, p, rayos, ext[:6], "clase TX'/TL", v, flush=True)
