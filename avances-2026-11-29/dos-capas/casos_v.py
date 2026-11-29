# Algoritmo V en tres casos con nombre: los dos contraejemplos a las pistas y la grilla 2 x 3.
from base import *
from nucleo import target_from_hist
from alg_v import algoritmo_v, resolver_v, Falla
casos = {
    "PG(2,11), unidades en L0, a0=0": (21, 11, [7] + [6] + [5]*4 + [3]*44),
    "PG(2,7), unidades en L0, a0=1": (23, 9, [9, 8] + [5]*12 + [4]*4 + [3]*21),
    "grilla 2x3 con dos unidades, recta terminal = una fila": (14, 7, [7, 5, 5, 5] + [4]*6),
}
for nombre, (n, K, sec) in casos.items():
    fl, info = resolver_v(n, K, sec)
    if fl is None:
        print(nombre, "falla", info); continue
    an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
    print(nombre, "| (f, recorte) =", info, "| anidada:", an, "| ideal:", check_ideal(stack_ideal(fl), target_from_hist(n, list(sec) + [K]))[1])
    for t, comp in fl:
        print("   ", t, comp)
