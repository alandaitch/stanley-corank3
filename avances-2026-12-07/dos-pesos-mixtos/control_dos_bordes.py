"""Paso finito de DOS_BORDES.md. Ningún humano revisó este texto."""


def colas(total, tope, minimo):
    """Particiones decrecientes en sentido amplio, de al menos minimo partes."""
    if total < minimo:
        return
    if total == 0:
        yield ()
        return
    for t in range(min(total, tope), 0, -1):
        for resto in colas(total - t, t, minimo - 1):
            yield (t,) + resto


def coste(P, Q, d):
    """Recta final de tamaño P[0]. Solo se llama si d <= P[0]."""
    n = sum(P) + d
    k = n - P[0]
    pedidos = []
    for familia in (P[1:] + (d,), Q):
        for i in range(1, max(familia)):
            pedidos.append(sum(max(0, t - i) for t in familia))
    filas = list(range(1, k)) + [k] * P[0]
    perdida = 0
    for z in sorted(pedidos):
        i = next(i for i, u in enumerate(filas) if u >= z)
        perdida += filas.pop(i) - z
    return perdida + sum(filas) - 2 * sum(filas[::-1][1::2])


def verificar(A):
    grupos = casos = 0
    for B in range(3, A + 1):
        for d in range(A + 1):
            for n in range(A + B - 1 + d, 4 * A + 8):
                k = n - A
                # Todas las expresiones se redondean hacia arriba.
                e = max((n * (n + 1 - A - B) + 5) // 6,
                        (k * (A - 1) + 1) // 2, A * d,
                        (d * (n - d) + 1) // 2)
                if e >= (A - 1) * (B - 1) + k:
                    continue
                grupos += 1
                for x in colas(n - d - A, A, B - 1):
                    P = (A,) + x
                    for y in colas(n - d - B, B, A - 1):
                        Q = (B,) + y
                        casos += 1
                        pares2 = n * (n - 1) - d * (d - 1)
                        pares2 -= sum(t * (t - 1) for t in P + Q)
                        cota = max(e, (pares2 + 5) // 6)
                        if cota >= coste(P, Q, d):
                            continue
                        if d <= B and cota >= coste(Q, P, d):
                            continue
                        raise ValueError((n, P, Q, d, cota))
    print(A, grupos, casos, flush=True)


if __name__ == "__main__":
    for mayor in range(3, 9):
        verificar(mayor)
