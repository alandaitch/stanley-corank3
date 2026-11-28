"""TD(t,q) en AG(2,q) con su centro: que criterios previos alcanzan.

presupuesto: e >= k//2 + C(J,2) + J(g2-1) (TABLERO_DE_RAYOS).
lateral: primera cadena al final (PARED_EN_NUCLEO_SIMPLE).
franjas: d=t-1 divide a q con parte impar <= 15 (FRANJAS_POR_MITADES), aprox.
tablero: corrida de D' con poda sobre el tablero (sin demostracion general).
"""
from geometria import espacio
from tablero import datos_tablero, correr, presupuesto
from lateral import lateral

print("q t W | presupuesto lateral H<=7 g>=3(t-1) franjas t=q+1 | tablero")
for q in (5, 7, 11, 13):
    for t in range(3, q + 1):
        pts = [(x, y, 1) for x in range(t) for y in range(q)] + [(0, 1, 0)]
        W, L = espacio(pts, q)
        p = W - 1
        rayos = [len(R) - 1 for R in L if p in R]
        ext = [len(R) for R in L if p not in R]
        d = datos_tablero(rayos, ext)
        ok, _, _ = correr(d)
        lq = [g for g in rayos if g >= 2] + ext
        lat = lateral(W - 1, rayos, lq)
        dd = t - 1
        odd = dd
        while odd % 2 == 0:
            odd //= 2
        fr = (q % dd == 0 and odd <= 15)
        previo = presupuesto(d) or lat or t <= 7 or q >= 3 * (t - 1) or fr
        print(q, t, W - 1, "|", presupuesto(d), lat, t <= 7, q >= 3 * (t - 1), fr, "|", ok,
              "NUEVO" if not previo else "")
