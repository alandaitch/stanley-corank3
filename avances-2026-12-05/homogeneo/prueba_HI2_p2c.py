# Parte (c) de prueba_HI2_p2.py con patrones menos densos: casos (patron, sigma) con a lo sumo 2 pares fusionados
# por primer punto, decididos con la busqueda completa con privados (particulas.py).
# Uso: python3 prueba_HI2_p2c.py SEGUNDOS SEMILLA
import sys, random, time
from prueba_HI2_lib import patron_libre, patron_grado, fusionados, completo
seg, sem = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time(); n = mal = 0
while time.time() - t0 < seg:
    k = rng.choice([7, 8, 9, 10, 12, 14])
    bl = patron_libre(k, rng, rng.choice([0.2, 0.35, 0.5]), rng.choice([2, 3, 4])) if rng.random() < 0.5 else patron_grado(k, 3, rng)
    for _ in range(20):
        sigma = rng.sample(range(k), k); Ss = fusionados(k, bl, sigma)
        f = [0] * (k + 1)
        for S in Ss:
            for s in S: f[s] += 1
        if max(f) > 2: continue
        n += 1
        if not completo(k, bl, sigma): mal += 1; print("CONTRAEJEMPLO (patron):", bl, sigma, flush=True)
print("(c') patrones (libres poco densos y de grado fusionado <= 3) con <= 2 pares fusionados por primer punto: %d casos (patron, sigma); sin omega %d (%.0f s)" % (n, mal, time.time() - t0))
