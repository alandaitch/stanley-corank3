"""I2: pila fina de N(a), sin borrar p (todos los pisos de espesor 1).

Objetivo (Lema 1 con espesores 1), para mu >= 2:
  C_mu = #{ext > mu} + #{rayos: a + s_i > mu} - (t-1)[a > mu] - [Wk > mu].
fin: masa final Wk; None deja Wk libre.
"""
import nucleo as K


def objetivo_i2(rayos, ext, a):
    t = len(rayos)

    def obj(Wk):
        top = sum(rayos) + a + 2
        o = {}
        for mu in range(2, top + 1):
            o[mu] = (sum(1 for l in ext if l > mu) + sum(1 for s in rayos if a + s > mu)
                     - (t - 1) * (1 if a > mu else 0) - (1 if Wk > mu else 0))
        return o
    return obj


def cota_i2(rayos, ext, a):
    o = objetivo_i2(rayos, ext, a)(0)
    return o


def i2(rayos, ext, a, fin=None, limite=None):
    W = sum(rayos)
    n = W + a
    obj = objetivo_i2(rayos, ext, a)
    cota = cota_i2(rayos, ext, a)
    fp = None if fin is None else (lambda x: x in fin)
    return K.buscar_fina(n - 1, None, obj, cota, fin_permitido=fp, limite=limite)


def verificar_i2(m, rectas, p, a, comps):
    pesos = [1] * m
    pesos[p] = a
    h = K.hvec(m, rectas, pesos)
    taus = [1] * len(comps)
    if not K.ventanas_ok(taus, comps):
        return False, "ventanas"
    return K.verificar(taus, comps, h)


def estirar(comps, a):
    """Lema de estabilidad: suma una unidad a la parte >= a de cada piso."""
    out = []
    for c in comps:
        big = [i for i, w in enumerate(c) if w >= a]
        if len(big) != 1:
            return None
        c = list(c)
        c[big[0]] += 1
        out.append(tuple(c))
    return out
