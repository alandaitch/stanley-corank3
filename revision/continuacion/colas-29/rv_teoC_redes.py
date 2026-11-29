# Teorema C sobre redes de AG(2,q) (donde el criterio 9.1 falla): L0' recta de la red, u0 en 2..7,
# secantes por emparejamientos en las rectas de las clases faltantes. Ideal contra h.
import sys, random
from rv_geo import ag2_red, completar
from rv_pesos import armar_N, es_lineal_pesos, teorema_C

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
st = dict(inst=0, hip=0, ok=0, falla=0, sinH4=0, sinH4_crit_falla=0)
for q in (5, 7):
    for r in range(2, q + 1):
        m, largas, por = ag2_red(q, r)
        LS = completar(m, [tuple(sorted(y)) for y in largas])
        L0p = por[0][0]
        for u0 in (2, 3, 4, 5, 6, 7):
            for rep in range(2):
                D = armar_N(m, LS, L0p, u0, rng, frac=1.0)
                assert es_lineal_pesos(D)
                st["inst"] += 1
                res = teorema_C(D, "literal", rng.choice(("rondas", "103", "inverso")), "ultima_medio", "lemaS", True)
                if res["H3"] and res["H4"]:
                    st["hip"] += 1
                    if res.get("criterio") and res.get("ideal"):
                        st["ok"] += 1
                    else:
                        st["falla"] += 1
                        print("FALLA", q, r, u0, res)
                elif res["H3"]:
                    st["sinH4"] += 1
                    st["sinH4_crit_falla"] += not res.get("criterio")
                print(q, r, u0, "E", D["E"], "Npar", D["Npar"], "J", D["J"], "H3", res["H3"], "H4", res["H4"],
                      "crit", res.get("criterio"), "ideal", res.get("ideal"), flush=True)
print(st)
