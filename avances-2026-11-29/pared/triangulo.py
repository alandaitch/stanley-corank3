"""Teorema del tablero interior: el Algoritmo D' dentro de E.

Orden creciente de rayos. G = g_t, g' = g_{t-1}, k = W - G filas, K0 = G - g' + 1.
El tablero D' con K0 filas completas y k niveles cabe dentro de E, pegado a la izquierda.
Variante 1 (recta final virtual): tablero (K0, k), todas las exteriores son secundarias. Pide K0 >= l*.
Variante 2 (triangulo): tablero (l*, k - l* + 1) mas el triangulo de la exterior mas larga.
Las celdas de E fuera del tablero son unidades.
Hipotesis: los datos numericos cumplen las propiedades (1) y (2) del lema 1 del informe de D'.
"""
import sys

import base as B
import mixto as M
from virtual_dprima import algo_dprima, hypotheses  # noqa: E402  (mixto agrega la ruta)


def datos(orden, ext_todas, variante):
    """(K, k_D, big, cola) del tablero, o None. cola = True si se agrega el triangulo de la recta final."""
    W = sum(orden)
    k = W - orden[-1]
    ls = max(ext_todas)
    if ls < 3 or len(orden) < 2:
        return None
    if variante == 1:
        K0 = orden[-1] - orden[-2] + 1
        if K0 < ls:
            return None
        return K0, k, [l for l in ext_todas if l >= 3], False
    kp = k - ls + 1
    if kp < 1:
        return None
    resto = sorted(ext_todas, reverse=True)[1:]
    return ls, kp, [l for l in resto if l >= 3], True


def hipotesis(K, kD, big):
    """Propiedades numericas del lema 1: J <= min(K-2, k-1), (1) y (2)."""
    if not big:
        return True
    J = max(big) - 2
    if J > min(K - 2, kD - 1):
        return False
    area = K * kD + kD * (kD - 1) // 2
    if sum(l * (l - 1) // 2 for l in big) > area:
        return False
    h1, h2 = hypotheses(K, kD, big)
    return h1 and h2


def filas_tablero(orden, ext_todas, variante):
    """Devuelve (filas, hip) o (None, motivo). hip dice si valen las hipotesis numericas."""
    d = datos(orden, list(ext_todas), variante)
    if d is None:
        return None, "no aplica"
    K, kD, big, cola = d
    W = sum(orden)
    k = W - orden[-1]
    area = K * kD + kD * (kD - 1) // 2
    if sum(l * (l - 1) // 2 for l in big) > area:
        return None, "no cabe"
    hip = hipotesis(K, kD, big)
    cadenas = algo_dprima(K, kD, big)
    if cadenas is None:
        return None, "D' no termina"
    n = K + kD
    filasT = []
    try:
        pisos = M.pisos_dprima(n, K, cadenas)
    except AssertionError as e:
        return None, "pisos: %s" % e
    for comp in pisos:
        ends, acc = set(), 0
        for w in reversed(comp):
            acc += w
            ends.add(acc)
        filasT.append(ends)
    if cola:
        for w in range(K - 1, 0, -1):
            filasT.append({w})
    assert len(filasT) == k, (len(filasT), k)
    om = B.anchos(orden)
    out = []
    for y, w in enumerate(om):
        wt = max(filasT[y])
        assert wt <= w, (y, wt, w)
        out.append(set(filasT[y]) | set(range(wt + 1, w + 1)))
    return out, hip


def certificado(m, R, p, verificar=True):
    """Prueba las dos variantes. Devuelve (variante, hip) del primer certificado correcto, o None."""
    rayos, ext = B.perfil_completo(m, R, p)
    orden = tuple(sorted(rayos))
    mejor = None
    for var in (1, 2):
        filas, hip = filas_tablero(orden, ext, var)
        if filas is None:
            continue
        good, msg = B.filas_ok(orden, filas, B.b_de(list(ext)))
        if good and verificar:
            good, msg = B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 3))
        if not good:
            raise AssertionError(("certificado malo", rayos, var, msg))
        if hip:
            return var, True
        if mejor is None:
            mejor = (var, False)
    return mejor


def main():
    sys.path.insert(0, B.UPP2)
    import grandes as G
    modo = sys.argv[1]
    lim = int(sys.argv[2]) if len(sys.argv) > 2 else 45
    if modo == "catalogo":
        esp = [("cat%d" % mm, mm, B.K.rectas_completas(mm, big)) for mm in range(5, lim + 1) for big in B.K.catalogo(mm)]
    else:
        esp = [e for e in G.familia() if e[1] <= lim]
    vistos = set()
    cuenta = {}
    for nom, m, R in esp:
        for p in range(m):
            pf = B.perfil_completo(m, R, p)
            if pf in vistos or len(pf[0]) < 2 or pf[1][0] < 3:
                continue
            vistos.add(pf)
            c = certificado(m, R, p)
            clave = "sin tablero" if c is None else "variante %d, hipotesis %s" % c
            cuenta[clave] = cuenta.get(clave, 0) + 1
    print("perfiles con alguna exterior >= 3:", len(vistos))
    for kk in sorted(cuenta):
        print("  %-32s %d" % (kk, cuenta[kk]))


if __name__ == "__main__":
    main()
