"""Certificado del Algoritmo D original. Python 3, sin dependencias externas.

Enumera una relajación necesaria para un primer fallo, probada en el informe.
La cota de todos los niveles se evalúa simultáneamente con el peor nivel i=2.
"""
from math import comb, isqrt


def capacidad(k, B):
    """Máximo de incidencias sobre k puntos con hasta C(B,2) pares."""
    pares = comb(B, 2)
    a = (1 + isqrt(1 + 8 * (pares // k))) // 2
    return k * a + (pares - k * comb(a, 2)) // a


def pago_inicial(k, Q, rondas):
    """Suma las cotas inferiores de los primeros rótulos del mismo nivel."""
    h = min(rondas - 1, (k - 1) // (Q + 1))
    return k + h * (k + 1) - (Q + 1) * comb(h + 1, 2) + rondas - 1 - h


def verificar():
    examinados = [0] * 16
    triangulares = [0] * 16
    tempranos = [0] * 16
    # Fuera de k<=1024, la reducción prueba B<=101 y 2k<101^2.
    for k in range(1, 5101):
        maximo_B = 3 * k - 1 if k <= 1024 else 101
        for B in range(1, maximo_B + 1):
            P = capacidad(k, B)
            Q = min((B - 1) // 2, (P - k) // B)
            suma = Q
            # suma contiene las alturas superiores hasta H-1.
            for H in range(2, 16):
                altura = min((B - 1) // 2, (P - H * k) // B)
                if altura < 2:
                    break
                ancho = min(k - 3, B - 3, H + Q + suma - 2)
                c = max(H + 3, B - ancho)
                U = min((H + 1) * k, P - 2 * B, (ancho + 1) * B)
                if U > H * k:
                    examinados[H] += 1
                    if k + c + 3 * comb(c, 2) > U:
                        triangulares[H] += 1
                    elif pago_inicial(k, Q, c + 1) > U:
                        tempranos[H] += 1
                    else:
                        raise ArithmeticError((H, k, B, Q, c, U))
                suma += altura
    print('H  perfiles  triangulares  tempranos  pendientes')
    for H in range(2, 16):
        pendientes = examinados[H] - triangulares[H] - tempranos[H]
        print(H, examinados[H], triangulares[H], tempranos[H], pendientes)
    print('Total:', sum(examinados), 'Pendientes:', sum(examinados)-sum(triangulares)-sum(tempranos))


if __name__ == '__main__':
    verificar()
