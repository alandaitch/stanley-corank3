# Los dos contraejemplos conocidos a los sistemas de pistas (unidades en L0, pila toda gruesa).
# Aquí: sistema de ladrillos sin nacimientos, en tiempo de pisos gruesos. Verifica contra h.
import sys
from base import *
from nucleo import target_from_hist
from ladrillos import resolver, armar, disponer
casos = {
    "PG(2,11), a0=0, u0=11, x=5": (21, 11, [7] + [6] + [5]*4 + [3]*44),
    "PG(2,7), a0=1, u0=7, x=7": (23, 9, [9, 8] + [5]*12 + [4]*4 + [3]*21),
}
for nombre, (n, K, sec) in casos.items():
    x = (n - K)//2
    taus = [2]*x
    tabla, why = resolver(n, K, sec, taus, nacimientos=(1,), tl=60, objetivo=lambda b, i, l: 1.0)
    print(nombre, why)
    if tabla is None:
        continue
    cad = armar(tabla)
    fl = disponer(n, K, taus, cad)
    h = target_from_hist(n, list(sec) + [K])
    ok = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
    print("  cadenas:", [c[1] for c in cad])
    print("  anidado:", ok, " ideal:", check_ideal(stack_ideal(fl), h)[1])
    for t, comp in fl:
        print("   ", t, comp)
