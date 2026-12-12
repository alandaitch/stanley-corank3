"""Familia S_q = {p} ∪ L_0 ∪ R_2 ∪ F* dentro de PG(2,q): dos rectas por p y una recta F* sin p.
Los otros rayos de p tienen 1 punto. Agujeros bajos consecutivos {1..q-1} en el tablero MT; (N1) justa."""
import sys
from caza_pg import pg_puntos, rectas_de, colineales
from tablero_arriba import tablero_MT, tablero_arriba, corre
from construye_arriba_v2 import prueba_v2
from control_teorema_od import run_original_D, check_criterio_OD

def familia(q):
    P = pg_puntos(q)
    p = (0, 0, 1)
    # L_0: y = 0 (afin) ; R_2: x = 0 ; F*: x + y = 1 (no pasa por p)
    L0 = [x for x in P if colineales(p, (1, 0, 1), x, q)]
    R2 = [x for x in P if colineales(p, (0, 1, 1), x, q)]
    F = [x for x in P if colineales((1, 0, 1), (0, 1, 1), x, q)]
    S = list(dict.fromkeys(L0 + R2 + F))
    return S, S.index(p)

if __name__ == '__main__':
  for q in [int(x) for x in sys.argv[1].split(',')]:
      S, ip = familia(q)
      m = len(S); L = rectas_de(S, q)
      k, r, holes, nu = tablero_MT(m, L, ip)
      ok, ch, razon, W = run_original_D(k, r, holes, nu)
      crit = check_criterio_OD(k, r, holes, nu)
      ta = None
      cands = [x for x in L if ip not in x and len(x) < m - 1]
      Kmax = max(len(x) for x in cands)
      L0b = [x for x in cands if len(x) == Kmax][0]
      kp, r2, h2, nu2 = tablero_arriba(m, L, ip, L0b)
      okta = run_original_D(kp, r2, h2, nu2)[0] if len(nu2) > 1 and max(nu2) > 0 else True
      print(f"q={q} m={m} MT: k={k} r={r} agujeros={sorted(holes)[:6]}.. nu={nu[1:4]}.. D={ok} ({razon}) W={W} criterio={crit['ok_od']} | TA: D={okta}", flush=True)
