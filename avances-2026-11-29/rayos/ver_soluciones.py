"""Muestra paredes halladas por el buscador exacto y por el algoritmo de cadenas."""
import sys
from collections import Counter
import rayos as R
import exacto as X

casos = [
    # (gL, otros, ext): Fano; AG(2,3) con p afin; PG(2,3)
    (2, (2, 2), (3, 3, 3, 3)),
    (2, (2, 2, 2), tuple([3] * 8)),
    (3, (3, 3, 3), tuple([4] * 9)),
    (3, (2, 2, 1), (4, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2)),
]
for gL, otros, ext in casos:
    pares = sum(l * (l - 1) // 2 for l in ext)
    cruz = sum(a * b for i, a in enumerate((gL,) + otros) for b in ((gL,) + otros)[i + 1:])
    if pares != cruz:
        print("perfil inconsistente", gL, otros, ext, pares, cruz)
        continue
    print("=== gL=%d otros=%s ext=%s" % (gL, otros, dict(Counter(ext))))
    for nombre, js in (("capas", R.torre_decreciente(otros)), ("rayos", R.torre_por_rayos(otros))):
        H = R.capacidades(gL, js)
        try:
            res = X.buscar_pared(gL, js, ext, 1, limite=3000000)
        except X.Limite:
            print(nombre, "limite")
            continue
        print(" torre %s j=%s H=%s" % (nombre, js, H))
        if res is None:
            print("   no existe")
            continue
        for (izq, der), j in zip(res, js):
            print("   pared %s | torre a+%d" % (izq, j))
    res = R.tablero_rayos(gL, otros, ext)
    print(" cadenas D':", res[0] if res else None)
