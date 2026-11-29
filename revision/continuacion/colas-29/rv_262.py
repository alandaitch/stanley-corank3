# Perfil de masa 262 (sección 8.3, evidencia del autor): pérdida mínima sobre todos los órdenes.
import itertools
from math import comb
from rv_core import dprima, pisos, medidas
J = 53; z = 21; x = J + 2 + z; t = J + 2
E = comb(x, 2) - comb(J + 2, 2) - 26 * comb(5, 2) - 48 * comb(3, 2)
ms = [J + 1] + [4] * 26 + [2] * 48 + [1] * E + [1] * (t * x)
Npar = 1 + 26 + 48
for var in ("literal", "recorte"):
    run = dprima(t, x, ms, var); ch = run["cadenas"]
    vals = []
    for o in itertools.permutations(range(len(ch))):
        for o2 in ("ultima_medio", "primera_medio"):
            vals.append(medidas(t, x, run, pisos(t, x, ch, list(o), o2))["perdida"])
    print(var, "cadenas", [c[:4] for c in ch], "E", E, "N_par", Npar, "pérdida mín", min(vals), "máx", max(vals),
          "órdenes", len(vals), "masa", 2 * x + 2 * t)
