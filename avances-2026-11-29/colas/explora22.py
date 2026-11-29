# ¿Algún orden de ladrillos cumple siempre el criterio del Teorema 10.7?
# Candidatos con a0 = 0: X = recta M de J+2 puntos más un plano afín AG(2,s) (z = s^2 puntos).
# Cada recta afín se alarga con un punto de M: s^2+s rectas de s+1 puntos. No hay más rectas largas.
# Todas las rectas de dos puntos son secantes: N_par = beta_1 = 1 + s^2 + s.
# Mide la pérdida° con la regla 10.3, con la regla inversa y el mínimo sobre todos los órdenes (hasta 5 cadenas).
import sys, itertools
from base import dprima
from orden import pisos_orden, perdida, orden_103, orden_inverso

for s in (3, 4, 5):
    z = s*s
    peor = None
    for J in range(s, 100):
        x = J + 2 + z
        sec = [J + 2] + [s + 1]*(s*s + s)
        beta1 = len(sec)
        for t in (J + 2,):
            ch = dprima(x + t, t, sec)
            if ch is None:
                continue
            p103 = perdida(pisos_orden(x + t, t, ch, orden_103(ch)))
            pinv = perdida(pisos_orden(x + t, t, ch, orden_inverso(ch)))
            if len(ch) <= 5:
                pmin = min(perdida(pisos_orden(x + t, t, ch, list(p))) for p in itertools.permutations(range(len(ch))))
            else:
                pmin = None
            mejor = pmin if pmin is not None else min(p103, pinv)
            if peor is None or beta1 - mejor < peor[0]:
                peor = (beta1 - mejor, J, t, x, beta1, p103, pinv, pmin, [c[:5] for c in ch])
    print("s=%d z=%d: peor (beta_1 - mejor pérdida, J, t, x, beta_1, regla 10.3, regla inversa, mínimo, cadenas):" % (s, z), peor)
