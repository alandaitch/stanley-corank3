"""Caso PG(2,9)[41], p = 32: criterios con programa entero chico de un-punto-pesado-2 (TX', TP, TL)."""
import pickle
import sys
import time

import base as B
sys.path.insert(0, B.UPP2)
import puentes as P  # noqa: E402
import puentes_largos as PL  # noqa: E402
import torres_ext as TE  # noqa: E402

m, R, p = pickle.load(open("registros/caso_abierto.pkl", "rb"))
rayos, ext = B.perfil_completo(m, R, p)
ordenes = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
for nombre, fun in (("TX' (mixtas)", lambda: TE.buscar_mixto(rayos, list(ext), ordenes)),
                    ("TP (puentes)", lambda: P.buscar(rayos, list(ext), ordenes)),
                    ("TL (puentes largos)", lambda: PL.buscar(rayos, list(ext), ordenes))):
    t0 = time.time()
    try:
        s = fun()
        print(nombre, "certificado" if s else "sin certificado", round(time.time() - t0, 1), flush=True)
    except Exception as e:  # noqa: BLE001
        print(nombre, "error", type(e).__name__, flush=True)
