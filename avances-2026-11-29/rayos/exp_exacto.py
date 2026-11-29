"""Experimento 3. Buscador exacto con distintas torres y lados, en el catalogo chico.

Uso: python3 exp_exacto.py mmin mmax
Torres: por capas (no creciente), rayo por rayo de mayor a menor, rayo por rayo de menor a mayor.
Verifica contra h cada pared hallada, con a = 1 y a = W + 1.
"""
import sys
from collections import Counter

import rayos as R
import exacto as X
from exp_catalogo import hvec_perfil

if __name__ == "__main__":
    mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
    for m in range(mmin, mmax + 1):
        perfiles = set()
        for rectas in R.catalogo(m):
            perfiles |= R.perfiles_de(rectas, m)
        cuenta = Counter()
        ejemplos = {}
        for pf in sorted(perfiles):
            gL, otros, ext = pf
            W = gL + sum(otros)
            torres = {
                "capas": R.torre_decreciente(otros),
                "rayos_desc": R.torre_por_rayos(otros, sorted(otros, reverse=True)),
                "rayos_asc": R.torre_por_rayos(otros, sorted(otros)),
            }
            for nombre, js in torres.items():
                for lados in (1, 2):
                    if js[-1] > gL - 1:
                        cuenta[(nombre, lados, "torre imposible")] += 1
                        continue
                    try:
                        res = X.buscar_pared(gL, js, ext, lados)
                    except X.Limite:
                        cuenta[(nombre, lados, "limite")] += 1
                        continue
                    if res is None:
                        cuenta[(nombre, lados, "no existe")] += 1
                        ejemplos.setdefault((nombre, lados), pf)
                        continue
                    cuenta[(nombre, lados, "existe")] += 1
                    for a in (1, W + 1):
                        pisos = X.pisos_completos(res, js, a)
                        assert R.ventanas_ok(pisos), (pf, nombre, lados, a, pisos)
                        ok, motivo = R.verificar_ideal(R.ideal_de_pisos(pisos), hvec_perfil(gL, otros, ext, a))
                        assert ok, (motivo, pf, nombre, lados, a)
                        cuenta["ideales"] += 1
        print("m = %d | perfiles %d" % (m, len(perfiles)))
        for key in sorted(k for k in cuenta if k != "ideales"):
            print("   torre %-10s lados %d %-15s %d" % (key[0], key[1], key[2], cuenta[key]))
        print("   ideales verificados: %d" % cuenta["ideales"])
        for key, pf in sorted(ejemplos.items()):
            print("   ejemplo sin pared: torre %s lados %d gL=%d otros=%s ext=%s" % (key[0], key[1], pf[0], pf[1], dict(Counter(pf[2]))))
        sys.stdout.flush()
