"""Mide el desperdicio del algoritmo de cadenas en planos proyectivos y afines."""
from math import comb
import rayos as R

for q in (3, 4, 5, 7, 8, 9, 11, 13, 16, 19, 25, 32):
    # PG(2,q): q+1 rayos de q puntos; q^2 exteriores de q+1 puntos.
    gL, otros, ext = q, tuple([q] * q), tuple([q + 1] * (q * q))
    for modo in ("comprimido", "original"):
        est = {}
        res = R.tablero_rayos(gL, otros, ext, modo, est)
        e = len(ext)
        k = sum(otros)
        J = q - 1
        h = q - 1
        pres = k // 2 + comb(J, 2) + J * (h + 1)
        if res is None:
            print("PG q=%d %s FALLA %s" % (q, modo, est))
        else:
            print("PG q=%d %-10s e=%d presupuesto=%d rondas=%d u0=%d reg=%d sal=%d libre=%d cadenas=%d" % (
                q, modo, e, pres, est["rondas"], est["desp_u0"], est["desp_reg"], est["desp_sal"], est["libre_final"], len(res[0])))
