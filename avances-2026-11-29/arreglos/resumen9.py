"""Resume el censo exacto en PG de 9 puntos a partir de registros/censo_pg_9*.txt."""
import glob
import re
from arreglo import geom
from tabla import contiene_fano

cat = geom.catalogo(9)
chicas = [gi for gi, big in enumerate(cat) if all(len(L) <= 3 for L in big)]
est = {}
for f in sorted(glob.glob("registros/censo_pg_9*.txt")):
    for line in open(f):
        mt = re.match(r"9 (\d+) (REALIZABLE|NO realizable|INDECISO|CORTE)", line)
        if not mt:
            continue
        gi, e = int(mt.group(1)), mt.group(2)
        if e == "INDECISO":
            # no realizable en PG si cada hoja factible listada trae una coincidencia PG forzada
            hojas = int(re.search(r"'hojas_factibles': (\d+)", line).group(1))
            forz = line.split("forzadas:")[1]
            n_pg = len(re.findall(r"\[\('PG'", forz))
            e = "NO realizable" if (hojas <= 3 and n_pg == hojas) else "INDECISO"
        if est.get(gi) in ("REALIZABLE", "NO realizable"):
            continue
        est[gi] = e
si = [g for g in chicas if est.get(g) == "REALIZABLE"]
no = [g for g in chicas if est.get(g) == "NO realizable"]
otros = [g for g in chicas if est.get(g) not in ("REALIZABLE", "NO realizable")]
print("9 puntos: geometrias", len(cat), "| con rectas <= 3:", len(chicas), "| realizables en PG:", len(si),
      "| no realizables en PG:", len(no), "| sin decidir:", len(otros), otros)
print("no realizables:", [(g, contiene_fano(9, cat[g]) or "sin Fano ni no-Fano") for g in no])
