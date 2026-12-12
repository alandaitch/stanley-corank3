"""verificador_indep_lecturas: prueba lecturas alternativas de la definición D.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_lecturas.py
Lectura A (la usada): en C1, C2 y C3 las sumas prefijas no vacías incluyen
la suma total de los rayos. Lectura B: solo prefijos propios.
Cuenta en cuántos certificados con D cambia el resultado de z3.
"""
import gzip
import json
import os
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep as V1  # noqa: E402
import verificador_indep_geo as G  # noqa: E402

orig = G.prefijos


def prefijos_B(clases, propios=True):
    return orig(clases, True)


def main():
    cnt = Counter()
    for t, d in [("gp5", "certs_completos"), ("c3b", "certs_c3b")]:
        for f in sorted(os.listdir(os.path.join(AQUI, d))):
            if not f.endswith(".json.gz"):
                continue
            c = json.load(gzip.open(os.path.join(AQUI, d, f)))
            if not any(x["familia"] == "D" for x in c["construcciones"]):
                continue
            G.prefijos = orig
            a = V1.verificar_cert(t, c)["z3"]
            G.prefijos = prefijos_B
            b = V1.verificar_cert(t, c)["z3"]
            G.prefijos = orig
            cnt[(d, "A_" + a, "B_" + b)] += 1
    print("RESUMEN_LECTURAS", dict(cnt))


if __name__ == "__main__":
    main()
