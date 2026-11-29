"""Union con el teorema M completo de la carpeta `pared`.

Parte 1. Lee los pares que `pared` dejo fuera de la union (`pared/registros/caza_union_*_fuera.json`).
Aplica a cada perfil los criterios de esta carpeta y el algoritmo T.
Parte 2. Corre `union_m_completo.py` de `pared` sobre el par de 48 puntos de esta carpeta.
Ese programa prueba el teorema M con todos los cortes de rayos.
Uso: python3 union_m_completo_aqui.py SEGUNDOS_PARTE_1 SEGUNDOS_PARTE_2
"""
import glob
import json
import os
import subprocess
import sys
import time
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rayos as R
import hueco_td as HT

PARED = os.path.normpath(os.path.join(AQUI, "..", "pared"))


def perfil(d):
    """Rayos y exteriores de un par guardado por `pared`. Controla que el espacio sea lineal."""
    m, rectas, p = d["m"], d["R"], d["p"]
    pares = sum(len(L) * (len(L) - 1) // 2 for L in rectas)
    assert pares == m * (m - 1) // 2, "el espacio no es lineal completo"
    rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
    exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
    return rayos, exts


def parte_1(tope):
    t0 = time.time()
    casos = []
    for arch in sorted(glob.glob(os.path.join(PARED, "registros", "caza_union_*_fuera.json"))):
        for d in json.load(open(arch)):
            casos.append((os.path.basename(arch), d))
    # Primero los archivos chicos (tienen resultado de M completo). Despues por tamano.
    casos.sort(key=lambda x: (x[0] == "caza_union_52_fuera.json", x[1]["m"]))
    vistos = set()
    cuenta = Counter()
    menor = None
    for nombre, d in casos:
        if time.time() - t0 > tope:
            cuenta["sin evaluar por tiempo"] += 1
            continue
        rayos, exts = perfil(d)
        if (rayos, exts) in vistos:
            cuenta["perfil repetido"] += 1
            continue
        vistos.add((rayos, exts))
        propios = HT.criterios(rayos, exts)
        T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
        cuenta["criterios de esta carpeta: %s" % ("si" if propios else "no")] += 1
        cuenta["algoritmo T termina: %s" % T] += 1
        if not propios and (menor is None or d["m"] < menor):
            menor = d["m"]
        print("%s | %d puntos en PG(2,%d) | rayos %s | exteriores %s | aqui: %s | algoritmo T termina: %s" % (
            nombre, d["m"], d["q"], dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True)),
            ",".join(propios) if propios else "ninguno", T), flush=True)
    print("parte 1 | perfiles distintos %d | %s | menor par sin criterio de esta carpeta: %s puntos | seg %.0f" % (
        len(vistos), dict(sorted(cuenta.items())), menor, time.time() - t0), flush=True)


def parte_2(tope):
    d = json.load(open(os.path.join(AQUI, "registros", "sin_union_plano2_42_48puntos.json")))
    nombre = os.path.join(AQUI, "registros", "sin_union_48_formato_pared.json")
    json.dump([{"m": d["m"], "R": d["rectas"], "p": d["p"], "q": 8}], open(nombre, "w"))
    try:
        r = subprocess.run([sys.executable, "-B", "union_m_completo.py", str(tope), nombre], cwd=PARED,
                           capture_output=True, text=True, timeout=tope + 120)
    except subprocess.TimeoutExpired:
        print("parte 2 | el programa de `pared` no termino a tiempo")
        return
    for linea in r.stdout.splitlines():
        print("parte 2 | " + linea)
    if r.returncode != 0:
        ultima = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "sin mensaje"
        print("parte 2 | el programa de `pared` fallo: %s" % ultima.split(":")[0])


if __name__ == "__main__":
    s1 = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    s2 = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    parte_2(s2)
    parte_1(s1)
