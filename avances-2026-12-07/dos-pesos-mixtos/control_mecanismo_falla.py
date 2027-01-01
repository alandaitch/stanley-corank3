"""Control del mecanismo de la falla del orden por peso, en dos ejemplos de siete puntos.

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este código.

Enumera por definición las disposiciones alcanzables de cada palabra. No usa otros archivos.
Comprueba la lectura del §8 de ULTIMO_PUNTO_LIBRE.md. No prueba ningún enunciado general.
"""
import itertools


def bloques(ternas, centro, letras):
    """Bloques de la palabra del centro: parejas alineadas con él y letras sueltas."""
    usados, out = set(), []
    for x in letras:
        if x in usados:
            continue
        par = [y for T in ternas if centro in T and x in T for y in T if y not in (centro, x) and y in letras]
        b = tuple(sorted([x] + par))
        usados.update(b)
        out.append(b)
    return out


def cortes(disposicion, a):
    total, out = 0, [0]
    for b in disposicion:
        total += sum(a[x] for x in b)
        out.append(total)
    return out


def compatible(B, A, a, ventana):
    """Cada corte de B tiene un corte de A en [c, c + ventana]."""
    cb, ca = cortes(B, a), cortes(A, a)
    return all(any(c <= d <= c + ventana for d in ca) for c in cb)


def alcanzables(ternas, a, orden):
    """Para cada centro desde el tercero, el conjunto de disposiciones alcanzables de su palabra."""
    R = {((orden[0],),)}
    niveles = {}
    for i in range(2, len(orden)):
        centro, g = orden[i], orden[i - 1]
        bl = bloques(ternas, centro, orden[:i])
        R = {A for A in itertools.permutations(bl) if any(compatible(B, A, a, a[g]) for B in R)}
        niveles[centro] = R
    return niveles


CASOS = {
    "T2 malo": ([(0, 1, 4), (0, 2, 3), (0, 5, 6), (1, 2, 5), (1, 3, 6), (2, 4, 6), (3, 4, 5)],
                [1000000, 1000010, 1000020, 1000050, 1000060, 1000070, 1000080]),
    "Plano de Fano sin una recta": ([(3, 4, 5), (2, 4, 6), (0, 3, 6), (0, 2, 5), (0, 1, 4), (1, 5, 6)],
                                    [107, 121, 126, 129, 134, 138, 138]),
}

for nombre, (ternas, a) in CASOS.items():
    print(nombre)
    niv = alcanzables(ternas, a, list(range(7)))
    R5, R6 = niv[5], niv[6]
    # 1. El piso anterior a la cima tiene disposiciones alcanzables. La cima no tiene ninguna.
    assert R5 and not R6
    # 2. La pareja con el centro anterior, {3,4}, queda siempre en un extremo.
    assert all((3, 4) in (A[0], A[-1]) for A in R5)
    print("   Orden por peso. Disposiciones alcanzables de W_5:", len(R5), "La pareja {3,4} está siempre en un extremo.")
    print("   Disposiciones alcanzables de la cima W_6:", len(R6))
    # 3. Ninguna pareja de la cima pesa tanto como {3,4}.
    cima = bloques(ternas, 6, list(range(6)))
    masas = sorted(sum(a[x] for x in b) for b in cima)
    assert all(len(b) == 2 for b in cima) and masas[-1] < a[3] + a[4]
    print("   Masa de {3,4}:", a[3] + a[4], "Masas de las parejas de la cima:", masas)
    # 4. Regla del tercero: el último punto es el tercero de la recta de 5 y 6.
    t = [x for T in ternas if 5 in T and 6 in T for x in T if x not in (5, 6)][0]
    orden = [x for x in range(7) if x != t] + [t]
    niv2 = alcanzables(ternas, a, orden)
    previo = bloques(ternas, 6, orden[:5])
    assert (5,) in previo and (5, 6) in bloques(ternas, t, orden[:6]) and niv2[t]
    print("   Regla del tercero: último punto", t, "En W_6 la letra 5 es suelta. Disposiciones alcanzables de la cima:", len(niv2[t]))
print("Fin.")
