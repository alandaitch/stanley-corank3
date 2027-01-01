"""Control entero de la caída final. Python 3.10 o posterior."""
from math import comb


def particiones(resto, tope):
    """También se permite terminar con masa sin usar."""
    yield ()
    for u in range(1, min(resto, tope) + 1):
        for cola in particiones(resto - u, u):
            yield (u,) + cola


def verificar():
    total = pruebas = fallas = 0
    print("n perfiles pares minimo")
    for n in range(11, 33):
        perfiles = pares = 0
        minimo = 10**6
        for partes in particiones(n - 3, n - 9):
            if len(partes) > 1 and sum(partes[:2]) > n - 4:
                continue
            perfiles += 1
            # Sin partes, usar e <= n-2, pues toda recta contiene dos puntos.
            e = n - 3 - partes[0] if partes else n - 2
            H = comb(n - 2, 2) - sum(comb(j + 1, 2) for j in partes)
            costo = sum((j + 1)//2 for j in partes)
            for b in range(1 + min(n - 11, n//2)):
                pares += 1
                J = max(-comb(b - 1, 2), b - 1 - costo) if b else 0
                piso = (H + J + 1)//2
                margen = piso - (H + e + n - 3)//3
                minimo = min(minimo, margen)
                if margen < 0:
                    fallas += 1
                    print("Fallo", n, partes, b, H, J, e, margen)
        print(n, perfiles, pares, minimo)
        total += perfiles
        pruebas += pares
    print("Totales", total, pruebas, "fallas", fallas)
    assert fallas == 0


if __name__ == "__main__":
    verificar()
