# Perfil de un RGDD con bloques de tamaño kb y grupos de tamaño dos, como espacio S'.
# X: x puntos. K = (x-2)/(kb-1) clases paralelas, una por punto de L0'. Rectas medias: K*x/kb, de kb+1 puntos.
# Rectas exteriores: x/2 pares (emparejamiento perfecto). D' sólo usa el perfil.
import sys
from base import dprima, pisos

def colas_perfil(n, K, sec):
    ch = dprima(n, K, sec)
    if ch is None:
        return None
    out = {}
    for orden in (False, True):
        fl = pisos(n, K, ch, orden=orden)
        rs = [r for c, r, U in fl]
        out[orden] = rs
    return ch, out

if __name__ == "__main__":
    for kb, x in [(3, 18), (3, 24), (3, 30), (4, 20), (4, 32), (4, 44), (5, 30), (5, 50), (4, 56), (4, 68)]:
        if (x - 2) % (kb - 1) or x % kb:
            continue
        K = (x - 2)//(kb - 1)
        if K < kb + 1:
            continue
        n = K + x
        sec = [kb + 1]*(K*x//kb)
        ch, out = colas_perfil(n, K, sec)
        for orden, rs in out.items():
            vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
            N1 = sum(1 for v in vs if v >= 1)
            print("kb", kb, "x", x, "K", K, "n", n, "rectas medias", len(sec), "orden", orden, "N1", N1, "emparejamiento", x//2,
                  "FALLA la condición de colas con u0=1" if N1 < x//2 else "ok")
        print("   cadenas", ch)
        print("   r", out[True])
