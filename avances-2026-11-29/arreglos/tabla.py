"""Tabla de realizabilidad a partir de los registros (real_m.pkl y buscar_*.txt)."""
import ast
import glob
import itertools
import pickle
import re
from arreglo import geom, generico, celdas, suma_formal, matroide_de
from realizar import invariante

cat7 = geom.catalogo(7)
INV_F = invariante(7, cat7[21])
INV_NF = invariante(7, cat7[14])


def contiene_fano(m, big):
    """Devuelve 'Fano', 'no-Fano' o '' segun las restricciones a 7 puntos."""
    for sub in itertools.combinations(range(m), 7):
        idx = {p: i for i, p in enumerate(sub)}
        b2 = []
        for L in big:
            r = [idx[p] for p in L if p in idx]
            if len(r) >= 3:
                b2.append(tuple(sorted(r)))
        k = invariante(7, sorted(b2))
        if k == INV_F:
            return "Fano"
        if k == INV_NF:
            return "no-Fano"
    return ""


extra = {}
for f in sorted(glob.glob("registros/buscar_*.txt")):
    for line in open(f):
        mt = re.match(r"(\d+) (\d+) (pg|phi) HALLADO (\[.*?\]) generico (True|False) criterio True", line)
        if mt:
            m, gi = int(mt.group(1)), int(mt.group(2))
            ap = ast.literal_eval(mt.group(4))
            extra.setdefault((m, gi), []).append(ap)

censo_si = set()
for f in sorted(glob.glob("registros/censo_pg_[4-8].txt")):
    for line in open(f):
        mt = re.match(r"(\d+) (\d+) REALIZABLE en PG", line)
        if mt:
            censo_si.add((int(mt.group(1)), int(mt.group(2))))   # verificados aparte por verif_censo.py

print("| Puntos | Geometrías | Con rectas ≤ 3 | Realizadas en PG | Realizadas (con o sin PG) | Sin arreglo hallado |")
print("|---:|---:|---:|---:|---:|---|")
detalle = []
for m in range(4, 9):
    cat = geom.catalogo(m)
    d = pickle.load(open("registros/real_%d.pkl" % m, "rb"))
    gen = set(d["hallado_gen"])
    todo = set(d["hallado"])
    for (mm, gi), aps in extra.items():
        if mm == m:
            for ap in aps:
                phi, _ = suma_formal(celdas(ap))
                assert matroide_de(phi, m) is not None
                assert invariante(m, matroide_de(phi, m)) == invariante(m, cat[gi])
                todo.add(gi)
                if generico(ap):
                    gen.add(gi)
    for (mm, gi) in censo_si:
        if mm == m:
            gen.add(gi)
            todo.add(gi)
    chicas = [gi for gi, big in enumerate(cat) if all(len(L) <= 3 for L in big)]
    falt = [gi for gi in range(len(cat)) if gi not in todo]
    notas = []
    for gi in falt:
        c = contiene_fano(m, cat[gi]) if m >= 7 else ""
        notas.append("%d%s" % (gi, "(" + c + ")" if c else ""))
    print("| %d | %d | %d | %d | %d | %s |" % (m, len(cat), len(chicas), len(gen), len(todo), ", ".join(notas) or "ninguna"))
    solo_deg = [gi for gi in chicas if gi in todo and gi not in gen]
    detalle.append((m, solo_deg, [gi for gi in chicas if gi not in todo]))
for m, solo_deg, nada in detalle:
    print("m", m, "rectas <= 3 realizadas solo sin PG:", solo_deg, "| rectas <= 3 sin arreglo:", nada)
