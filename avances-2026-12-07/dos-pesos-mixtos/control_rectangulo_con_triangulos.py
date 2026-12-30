"""RTGE1. Control auxiliar con filas binarias y aserciones activas."""


def contar(filas, regiones, K, radio):
    todo = (1 << K)-1
    hoy = filas
    libres = [todo]*len(filas)
    hist = []
    while any(hoy):
        j = len(hist)
        nuevos = [q & r for q, r in zip(hoy, regiones)]
        if j <= radio:
            assert not any(nuevos)
        else:
            assert hoy == nuevos
        hist.append(sum(q.bit_count() for q in nuevos))
        libres = [v ^ f for v, f in zip(libres, hoy)]
        hoy = [((x >> 1) | y) & z for x, y, z in zip(hoy, hoy[1:]+[0], libres)]
    assert not any(libres)
    return hist


def caso(a, giro):
    b = 2*a-2
    R0 = 7*a
    p = a*(a+1)
    K = 4*p+((R0+a-1)//a+2)*a
    filas, regiones, duros = [], [], []
    lista = []
    regular = sum(1 << x for x in range(a-1, K, a))
    for indice in range(a):
        r = (indice+giro) % a
        u = p*(1+indice % 4)
        R = R0+r
        w = u+R
        assert R0 <= R < R0+a and R0+(w-R0) % a == R
        lista.append((w, R))
        x0 = K-u
        relleno = regular & ((1 << x0)-1)
        alto = w-a
        guarda = (r or a)*(2*a-1)
        assert (alto+guarda) % a == 0
        for y in range(guarda+alto):
            marcas = relleno if y % a == a-1 else 0
            especial = adicional = 0
            if y < guarda:
                f = y % (2*a-1)
                if f in (a-1, b):
                    marcas |= sum(1 << x for x in range(
                        x0+(a-1 if f == a-1 else a), K, a+1))
            else:
                Y = y-guarda
                for x in range(a-1, u, a):
                    if x+Y >= w-2 and (x+Y-w+2) % a == 0:
                        marcas |= 1 << (x0+x)
                especial = ((1 << max(0, min(u, w-2-b-Y)))-1) << x0
                # Marcar adversariamente todo lo que esté más allá
                # de la diagonal siguiente al primer destino.
                adicional = ((1 << max(0, min(u, u+Y-w+1)))-1)
                adicional <<= K-adicional.bit_length()
                if w-2-b-Y+7*a < u:
                    detras = max(0, w-2-b-Y+7*a)
                    zona = ((1 << (u-detras))-1) << (x0+detras)
                    assert marcas & zona == (regular & zona if y % a == a-1 else 0)
            filas.append(marcas)
            regiones.append(especial)
            duros.append(marcas | adicional)
    assert len(filas) % a == 0
    h = contar(filas, regiones, K, b)
    adverso = contar(duros+[0]*(a-1)+[(1 << K)-1], regiones+[0]*a, K, b)
    assert h == adverso
    assert len(h) == max(w for w, _ in lista)-1
    for j in range(b+1, len(h)):
        assert h[j] == sum(max(0, w-j-1)-max(0, R-j-1) for w, R in lista)
    return len(filas)*K, sum(h)


if __name__ == "__main__":
    ensayos = [caso(a, g) for a in range(2, 9) for g in (0, 1)]
    print("Ensayos apilados", len(ensayos))
    print("Celdas y celdas distinguidas", *(sum(v) for v in zip(*ensayos)))
