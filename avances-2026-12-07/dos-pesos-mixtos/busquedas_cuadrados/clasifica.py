"""Barre vectores con C>=1, V3>=1, holgura <= dmax.
Prueba R (sin unidad de Q) y, si falla, R+U (unidad de Q en n-3).
Si C > pt prohíbe 2a en la última columna (evita mezclar Lema 3 con IMPARES)."""
import sys, signal
signal.alarm(int(sys.argv[6]))
sys.path.insert(0, '.')
from grid import buscar
from barrido import factible
w, a, nmin, nmax, mmax, dmax = map(int, [sys.argv[1], sys.argv[2], sys.argv[7], sys.argv[3], sys.argv[4], sys.argv[5]])
tot = conU = fal = 0
for n in range(nmin, nmax + 1):
    for m in range(3, mmax + 1):
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, n * (m // 3) + 1):
                for H in range(0, m * (n // 2) + 1):
                    resto = n * m - 4 * C - 3 * V3 - 2 * H
                    if resto < 0:
                        break
                    for V in range(max(0, (resto - dmax + 1) // 2), resto // 2 + 1):
                        if not factible(n, m, H, C, V, V3):
                            continue
                        tot += 1
                        c = {}
                        for v, k in ((w, H + C), (a, V + C + V3), (w + a, C), (2 * a, V3)):
                            if k: c[v] = c.get(v, 0) + k
                        p, t = n // 2, m // 2
                        exceso = C > p * t
                        uni = tuple(range(1, 2 * (C - p * t) + 1)) if exceso else ()
                        fil = () if exceso else tuple(3 * b for b in range(min(m // 3, V3)))
                        kw = dict(filas2a=fil, unidades_T=uni, sinT=(m <= 2 or (m == 3 and V3 >= 1)), sinQ=(n <= 2))
                        D = buscar(n, m, w, a, c, tope=60, **kw)
                        if isinstance(D, list):
                            continue
                        uq = n - 3 if n >= 3 else None
                        E = buscar(n, m, w, a, c, tope=90, unidadQ=uq, **kw)
                        if isinstance(E, list):
                            conU += 1
                            print("USA_U", n, m, "H", H, "C", C, "V", V, "V3", V3, "Delta", n*m-4*C-3*V3-2*H-2*V, "exceso", exceso, flush=True)
                        else:
                            fal += 1
                            print("FALLA", n, m, "H", H, "C", C, "V", V, "V3", V3, "Delta", n*m-4*C-3*V3-2*H-2*V, "exceso", exceso, E, flush=True)
print("total", tot, "con_unidad", conU, "fallas", fal, flush=True)
