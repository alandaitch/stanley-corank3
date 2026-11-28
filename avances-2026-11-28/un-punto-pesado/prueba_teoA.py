"""Control: Gamma_Q del teorema A realiza H_Q en espacios reales."""
import random
import sys
from geometria import espacio, grilla, triangular, pg, es_espacio_lineal, es_colineal
from teoA import gamma
from verificador import control_completo, hvec_por_rectas, hvec_fuerza_bruta

random.seed(1)
casos = []
for m in range(2, 6):
    for n in range(m, 7):
        if m * n >= 4:
            casos.append(("grilla%dx%d" % (m, n), espacio(grilla(m, n))))
for m in range(3, 7):
    casos.append(("tri%d" % m, espacio(triangular(m))))
for q in (2, 3, 5):
    casos.append(("PG%d" % q, espacio(pg(q), q)))
for t in range(30):
    pts = random.sample(grilla(6, 6), random.randint(5, 20))
    casos.append(("azar%d" % t, espacio(pts)))
malos = 0
for nom, (W, L) in casos:
    assert es_espacio_lineal(W, L)
    if es_colineal(W, L):
        continue
    G, d, cad, P = gamma(W, L)
    H = hvec_por_rectas([1] * W, L)
    if W <= 14:
        assert H == hvec_fuerza_bruta([1] * W, L), nom
    ok, info = control_completo(G, H)
    if not ok:
        malos += 1
    print(nom, W, "K=%d" % d["K"], "cadenas=%d" % len(cad), "ok" if ok else info)
print("fallas:", malos)
sys.exit(1 if malos else 0)
