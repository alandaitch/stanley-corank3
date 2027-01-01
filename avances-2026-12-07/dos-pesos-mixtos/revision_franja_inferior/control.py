"""Compare ambas elecciones por divisibilidad desde las caras."""
from itertools import product


def capa(s):
    for x in range(s + 1):
        for y in range(s - x + 1):
            yield x, y, s - x - y


def mascara(puntos, codigo):
    valor = 0
    for p in puntos:
        valor |= codigo[p]
    return valor


def caja(p):
    return product(*(range(1 + c) for c in p))


def caso(d, r, alfa, cajas, inversa):
    a, b, c = alfa
    n = d + 3
    if inversa:
        pasos = 'x' * (a - 1) + 'y' * b + 'x'
    else:
        pasos = 'x' * a + 'y' * b
    pasos += 'y' * n
    px = [pasos[:l].count('x') for l in range(n)]
    caras = [(px[l], l - px[l], d + 1 - l)
             for l in range(d + 2) if l < a + b or l > a + b + r - 2]
    assert len(caras) == n - r
    fondo = mascara(caras, cajas)
    signo = {}
    imagen = {}
    for t in capa(d):
        x, y, z = t
        i = int(x < px[x + y + 1])
        signo[t] = i
        v = x + 1 - i, y + i, z
        imagen[t] = cajas[v]
        for u in caras:
            assert u[1 - i] > t[1 - i] or u[2] > z
    for t, i in signo.items():
        for u, j in signo.items():
            if i != j:
                assert u[1 - i] > t[1 - i] or u[2] > t[2]
    return fondo, imagen


def control(d):
    D = d + 3
    codigo = {p: 1 << i for i, p in enumerate(
        p for s in range(d + 2) for p in capa(s))}
    capas = [mascara(capa(s), codigo) for s in range(d + 2)]
    cajas = {p: mascara(caja(p), codigo) for p in codigo}
    for r in range(4, D):
        cuentas = [0, 0]
        for alfa in capa(D - r):
            a, b, c = alfa
            franja = mascara((p for p in capa(d - 1) if p[0] < a), codigo)
            libres = [t for t in capa(d) if not (cajas[t] & codigo[alfa])]
            modos = [caso(d, r, alfa, cajas, i)
                     for i in range(1 + int(bool(a and b)))]
            old = [0]
            for p in libres:
                old += [v | cajas[p] for v in old]
            for G in old[1:]:
                if G & franja != franja:
                    continue
                req = [s + 1 - max(0, s - (D - r) + 1) for s in range(d + 2)]
                for s in range(d + 1):
                    req[s + 1] += (G & capas[s]).bit_count()
                alt = bool(a and b and
                           G & codigo[(a, b - 1, c + r - 2)] and
                           not G & codigo[(a - 1, b, c + r - 2)] and
                           not G & codigo[(a - 1, b - 1, c + r - 1)])
                for i in range(1 + int(alt)):
                    fondo, imagen = modos[i]
                    J = fondo | mascara((t for t in libres if G & codigo[t]), imagen)
                    obtenido = [(J & capa_j).bit_count() for capa_j in capas]
                    assert (obtenido == req) == (i == alt)
                cuentas[int(alt)] += 1
        print('grado', d, 'rayo', r, 'primero', cuentas[0], 'segundo', cuentas[1])


if __name__ == '__main__':
    for d in range(2, 5):
        control(d)
