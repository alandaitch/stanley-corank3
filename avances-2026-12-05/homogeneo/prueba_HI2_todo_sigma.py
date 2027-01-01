# Que patrones de 6 puntos admiten TODO sigma? Recorre los 524 representantes (reps6.json) y los 720 sigma de cada uno.
# Para los que tienen algun sigma invalido, describe el grafo de pares fusionados (aristas, grados, ciclos).
# Uso: python3 prueba_HI2_todo_sigma.py
import json, os, itertools, time
from prueba_HI2_lib import completo, grado_fusionado
t0 = time.time()
reps = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reps6.json")))
def es_bosque(k, aristas):
    padre = list(range(k))
    def f(x):
        while padre[x] != x: x = padre[x]
        return x
    for a, b in aristas:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        padre[ra] = rb
    return True
todos = malos = 0; resumen = {}
minimo = None
for r in reps:
    bl = [[tuple(e) for e in b] for b in r]; k = 6
    fus = [e for b in bl if len(b) >= 2 for e in b]
    inval = sum(1 for s in itertools.permutations(range(k)) if not completo(k, bl, s))
    gd = max(grado_fusionado(k, bl)); bos = es_bosque(k, fus)
    clave = ("bosque" if bos else "con ciclo", "grado fusionado max %d" % gd)
    a = resumen.setdefault(clave, [0, 0]); a[0] += 1
    if inval:
        a[1] += 1
        if minimo is None or len(fus) < minimo[0]: minimo = (len(fus), bl, inval)
for c in sorted(resumen): print(c, "clases:", resumen[c][0], "con algun sigma invalido:", resumen[c][1])
print("menos pares fusionados con algun sigma invalido:", minimo)
print("(%.0f s)" % (time.time() - t0))
