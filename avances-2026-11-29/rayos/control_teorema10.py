"""Control del Teorema 10 sobre perfiles numericos, geometricos o no.

La prueba solo usa: L rayo mayor, las exteriores tienen a lo sumo t puntos,
la identidad de area, la desigualdad (c) del Lema 5 y el presupuesto (B).
Para todo perfil numerico con esas hipotesis el algoritmo T debe terminar.
Uso: python3 control_teorema10.py Wmax [tope]
"""
import sys
from math import comb

import rayos as R
from perfiles_libres import particiones, multis


def hipotesis_prueba(rayos, largas, e):
    k = sum(rayos[1:])
    J = max(largas) - 2
    g2 = rayos[1]
    for i in range(1, J + 1):
        B = sum(1 for l in largas if l >= i + 2)
        E = sum(max(0, l - 1 - i) for l in largas)
        if E - k > comb(B, 2) - i * B:
            return False
    return e >= k // 2 + comb(J, 2) + J * g2


if __name__ == "__main__":
    Wmax = int(sys.argv[1])
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    for W in range(4, Wmax + 1):
        tot = con = fallan_sin = 0
        for rayos in particiones(W, W):
            t = len(rayos)
            if t < 3:
                continue
            pares = sum(a * b for i, a in enumerate(rayos) for b in rayos[i + 1:])
            for largas in multis(t, pares, tope):
                if not largas:
                    continue
                tot += 1
                dos = pares - sum(comb(l, 2) for l in largas)
                ext = largas + tuple([2] * dos)
                res = R.tablero_rayos(rayos[0], rayos[1:], ext)
                if hipotesis_prueba(rayos, largas, len(ext)):
                    con += 1
                    assert res is not None, ("CONTRAEJEMPLO al Teorema 10", rayos, largas)
                elif res is None:
                    fallan_sin += 1
        print("W = %d | perfiles %d | con las hipotesis: %d, el algoritmo T termina en todos | fallas sin hipotesis: %d" % (W, tot, con, fallan_sin), flush=True)
