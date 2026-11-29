"""Union de criterios, sentido inverso: espacios que la carpeta `pared` no cubre con sus teoremas.

Recorre la familia de espacios grandes de `pared` (su `grandes.familia`) con un tope de tiempo.
Junta los pares (N, p) donde sus teoremas propios no aplican (se informa aparte si aplica el 10.1').
Despues aplica los criterios de esta carpeta a esos pares.
Uso: python3 union_pared_inverso.py semillas_separadas_por_comas tope_de_puntos segundos
"""
import json
import os
import subprocess
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
PARED = os.path.normpath(os.path.join(AQUI, "..", "pared"))

GUION = r'''
import json, sys, time
sys.path.insert(0, '.')
import cobertura_total as CT
import base as B
G = CT.G
semillas = [int(x) for x in sys.argv[1].split(',')]
tope = int(sys.argv[2]); segundos = float(sys.argv[3])
t0 = time.time(); vistos = set(); out = []; total = 0
for sem in semillas:
    for nom, m, R in G.familia(semilla=sem):
        if m > tope or (sem != semillas[0] and '[' not in nom):
            continue
        for p in range(m):
            if time.time() - t0 > segundos:
                break
            pf = B.perfil_completo(m, R, p)
            if pf in vistos or len(pf[0]) < 2:
                continue
            vistos.add(pf)
            total += 1
            ts = CT.teoremas(m, R, p)
            if not (ts - {'101'}):
                out.append({'nombre': nom, 'm': m, 'R': [list(L) for L in R], 'p': p, 'ts': sorted(ts)})
print('RESULTADO ' + json.dumps({'total': total, 'casos': out, 'segundos': round(time.time() - t0, 1)}))
'''

if __name__ == "__main__":
    semillas, tope, segundos = sys.argv[1], sys.argv[2], sys.argv[3]
    res = subprocess.run([sys.executable, "-c", GUION, semillas, tope, segundos], cwd=PARED, capture_output=True, text=True)
    datos = None
    for linea in res.stdout.splitlines():
        if linea.startswith("RESULTADO "):
            datos = json.loads(linea[len("RESULTADO "):])
    if datos is None:
        print("el codigo de `pared` no dio resultado")
        sys.exit(0)
    sys.path.insert(0, AQUI)
    import rayos as R
    import hueco_td as HT
    print("perfiles recorridos de la familia de `pared`: %d (%.0f s) | sin teorema propio de `pared`: %d" % (
        datos["total"], datos["segundos"], len(datos["casos"])))
    c = Counter()
    for d in datos["casos"]:
        m, rectas, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
        rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
        exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
        colineal = max([x for x in rayos if x >= 2] + list(exts)) == sum(rayos)
        propios = ["casi lapiz"] if colineal else HT.criterios(rayos, exts)
        T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None if not colineal else True
        c[("pared: 10.1'" if d["ts"] else "pared: ninguno", "aqui si" if propios else "aqui no")] += 1
        if not propios or not d["ts"]:
            print("   %s p=%d | %d puntos | rayos %s | exteriores %s | pared: %s | aqui: %s | algoritmo T termina: %s" % (
                d["nombre"], p, m, dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True)),
                ",".join(d["ts"]) if d["ts"] else "ninguno", ",".join(x.split(" q=")[0] for x in propios) if propios else "ninguno", T))
    print("   resumen: %s" % dict(sorted(c.items())))
