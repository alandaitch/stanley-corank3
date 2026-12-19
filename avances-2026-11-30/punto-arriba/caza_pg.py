"""Caza de fallas del Algoritmo D original en tableros de torre (Teorema H) sobre restricciones al azar de PG(2,q).
Para cada (S, p): tablero MT (L_0 = recta mas larga por p) y tablero 'arriba' (L_0 recta mas larga sin p).
Reporta pares donde fallan ambos."""
import sys, random, itertools, time
from tablero_arriba import tablero_MT, tablero_arriba, corre

def pg_puntos(q):
    P = []
    for x in range(q):
        for y in range(q):
            P.append((x, y, 1))
    for x in range(q):
        P.append((x, 1, 0))
    P.append((1, 0, 0))
    return P

def colineales(a, b, c, q):
    d = (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) % q
    return d == 0

def rectas_de(sub, q):
    m = len(sub); vistas = set(); L = []
    for i, j in itertools.combinations(range(m), 2):
        if (i, j) in vistas: continue
        S = [k for k in range(m) if k in (i, j) or colineales(sub[i], sub[j], sub[k], q)]
        for a_, b_ in itertools.combinations(S, 2): vistas.add((a_, b_))
        L.append(tuple(S))
    return L

if __name__ == "__main__":
    q = int(sys.argv[1]); M = int(sys.argv[2]); NT = int(sys.argv[3]); semilla = int(sys.argv[4])
    rng = random.Random(semilla)
    P = pg_puntos(q)
    fallos_mt = fallos_arriba = fallos_ambos = pares = 0
    t0 = time.time()
    for t in range(NT):
      sub = rng.sample(P, M)
      L = rectas_de(sub, q)
      if max(len(x) for x in L) == M: continue
      for p in range(M):
          if len([x for x in L if p in x]) < 2: continue
          pares += 1
          k, r, holes, nu = tablero_MT(M, L, p)
          okm = corre(k, r, holes, nu)[0] if k >= 2 else True
          oka = False
          cands = [x for x in L if p not in x and len(x) < M - 1]
          if cands:
              K = max(len(x) for x in cands)
              for L0 in [x for x in cands if len(x) == K][:3]:
                  kp, r2, h2, nu2 = tablero_arriba(M, L, p, L0)
                  if kp >= 1 and corre(kp, r2, h2, nu2)[0]:
                      oka = True; break
          fallos_mt += not okm; fallos_arriba += not oka; fallos_ambos += (not okm and not oka)
          if not okm and not oka:
              print('FALLA AMBOS', q, M, sorted(len(x) for x in L if len(x) > 2), 'p', p, flush=True)
    print(f"q={q} M={M} pares={pares} fallas MT={fallos_mt} fallas arriba={fallos_arriba} fallas ambos={fallos_ambos} ({time.time()-t0:.0f}s)")
