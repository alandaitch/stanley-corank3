"""Marcos de puntos de N mas marcos al azar sobre F_q, con todos los ordenes.
Uso: python3 muestra.py NOMBRE q 'vecs' 'pesos' NAZAR [tipo]"""
import itertools, json, random, sys, time
from grob import Campo, Geo, Monos, defecto, det3, hvec_subsets, matroide, medir, todos_los_ordenes
nom, q, vecs, a, naz = sys.argv[1], int(sys.argv[2]), [tuple(v) for v in json.loads(sys.argv[3])], json.loads(sys.argv[4]), int(sys.argv[5])
tipo = sys.argv[6] if len(sys.argv) > 6 else "K"
F = Campo(q); rng = random.Random(3)
g = Geo(len(vecs), matroide(F, vecs), a); h = hvec_subsets(g); d = g.n - 3; MN = Monos(d + 1); ORD = todos_los_ordenes(d)
fr = [("P", [vecs[i] for i in T]) for T in itertools.combinations(range(len(vecs)), 3) if det3(F, *[vecs[i] for i in T])]
while len(fr) < len([f for f in fr if f[0] == "P"]) + naz:
    b = [tuple(rng.randrange(q) for _ in range(3)) for _ in range(3)]
    if det3(F, *b): fr.append(("R", b))
t0 = time.time(); out = {"P": [0, 0], "R": [0, 0]}; dmin = 99
for k, b in fr:
    if time.time() - t0 > 160: break
    res, hil = medir(F, g, vecs, b, tipo, ordenes=ORD, MN=MN)
    assert hil[:d + 1] == h
    out[k][0] += 1; out[k][1] += any(p for p, S in res.values())
    dmin = min(dmin, min(defecto(S, d) for p, S in res.values()))
r = dict(nombre=nom, q=q, tipo=tipo, a=a, n=g.n, h=h, ordenes=len(ORD), puntos=out["P"], azar=out["R"], defecto_min=dmin, seg=round(time.time() - t0, 1))
print(r); open("muestra.jsonl", "a").write(json.dumps(r) + "\n")
