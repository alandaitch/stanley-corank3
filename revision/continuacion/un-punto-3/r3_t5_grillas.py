"""Seccion 14: grillas m x n con p = punto del infinito de las rectas de m puntos.
Rectas calculadas aqui (propio). Marca (*) directa (r3_t2_estrella) y el ancho pedido max(ext)-1 contra m y 2m.
Uso: python3 r3_t5_grillas.py mmin mmax nmax"""
import sys
from math import gcd
from itertools import combinations
sys.path.insert(0, '.')
from r3_t2_estrella import datos, directa

def perfil_grilla(m, n):
    # puntos afines (i,j), i<m, j<n; p = direccion (1,0): rectas j=cte (m puntos) son los rayos
    pts = [(i, j) for i in range(m) for j in range(n)]
    lines = {}
    for (a, b) in combinations(pts, 2):
        dx, dy = b[0]-a[0], b[1]-a[1]
        g = gcd(abs(dx), abs(dy)); dx//=g; dy//=g
        if dx < 0 or (dx == 0 and dy < 0): dx, dy = -dx, -dy
        c = dy*a[0] - dx*a[1]
        lines.setdefault((dx, dy, c), set()).update([a, b])
    rayos = [m] * n
    ext = sorted([len(L) for (dx, dy, c), L in lines.items() if not (dx == 1 and dy == 0) and len(L) >= 3], reverse=True)
    return rayos, ext

if __name__ == "__main__":
  mmin, mmax, nmax = map(int, sys.argv[1:4])
  for m in range(mmin, mmax + 1):
      fallan = []
      for n in range(m + 1, nmax + 1):
          rayos, ext = perfil_grilla(m, n)
          pares = sum(rayos[i]*rayos[j] for i in range(n) for j in range(i+1, n))
          e2 = pares - sum(l*(l-1)//2 for l in ext)
          W, K, k, J, R = datos(rayos, ext, e2)
          est = directa(rayos[1:], k, J, R)
          w = max(ext) - 1
          if not est and w > 2*m: fallan.append(n)
          elif not est and w > m: fallan.append("%d(TP)" % n)
          elif not est: fallan.append("%d(T)" % n)
      print("m=%d: sin (*) ->" % m, fallan, flush=True)
