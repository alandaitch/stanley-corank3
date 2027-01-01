"""Verificador propio de (F) y (NA) para una fila (sigma, omega).

Escrito desde cero a partir de RESULTADO.md, seccion 1. Biblioteca estandar.
Revision hecha por una IA.

pos(x, y): funcion que da la posicion de la recta {x, y} (ids hashables).
a: dict punto -> peso (int o Fraction).
"""


def chequear(sigma, omega, pos, a, detalle=False):
    """Devuelve (fallasF, fallasNA): listas de tuplas con el problema.

    fallasF: (s, k, D, cota) con s indice 0-based de la transicion s -> s+1,
    k = largo del segmento inicial P.
    fallasNA: (s, t, D_antes, a_t, cota).
    """
    rango = {p: k for k, p in enumerate(omega)}
    if len(rango) != len(omega):
        raise ValueError("omega repite posiciones")
    n = len(sigma)
    L = len(omega)
    fF, fNA = [], []
    for s in range(n - 1):
        rs, rs1 = sigma[s], sigma[s + 1]
        c = [0] * L
        for t in range(s + 1, n):
            c[rango[pos(rs, sigma[t])]] += a[sigma[t]]
        for t in range(s + 2, n):
            c[rango[pos(rs1, sigma[t])]] -= a[sigma[t]]
        cota = a[rs1]
        pref = [0] * (L + 1)  # pref[k] = D(primeros k)
        acc = 0
        for k in range(L):
            acc += c[k]
            pref[k + 1] = acc
        for k in range(L + 1):
            D = pref[k]
            if D < 0 or D > cota:
                fF.append((s, k, D, cota))
                if not detalle:
                    break
        for t in range(s + 2, n):
            k = rango[pos(rs, sigma[t])]
            D = pref[k]
            if D + a[sigma[t]] > cota:
                fNA.append((s, t, D, a[sigma[t]], cota))
    return fF, fNA


def rayos_camara(orden_sin_libre, libre, puntos):
    """Rayos extremos de la camara cerrada.

    orden_sin_libre: puntos de mas pesado a mas liviano (sin el punto libre).
    El punto libre tiene peso >= 0 arbitrario.
    Una forma lineal es >= 0 en la camara si y solo si es >= 0 en cada rayo.
    """
    rayos = []
    acum = []
    for x in orden_sin_libre:
        acum.append(x)
        w = {y: 0 for y in puntos}
        for y in acum:
            w[y] = 1
        rayos.append(w)
    w = {y: 0 for y in puntos}
    w[libre] = 1
    rayos.append(w)
    return rayos


def chequear_camara(sigma, omega, pos, orden_sin_libre, libre):
    """True si (F) y (NA) valen en toda la camara cerrada.

    Todas las condiciones son formas lineales en los pesos: basta con los rayos.
    """
    for w in rayos_camara(orden_sin_libre, libre, sigma):
        fF, fNA = chequear(sigma, omega, pos, w)
        if fF or fNA:
            return False, (w, fF[:2], fNA[:2])
    return True, None
