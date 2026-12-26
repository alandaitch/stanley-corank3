"""Control de dos datos de la Pregunta B3 de PEGADOS_Y_DOMINANCIA.md, §6. Ningún humano revisó este archivo.

Sistema de Steiner de 13 puntos, cíclico, con bases {0,1,4} y {0,2,7}.
Cada rotulado se da como vector de rangos por punto: rango 0 es el punto más pesado.
Acá el rótulo 0 es el punto más liviano.

Rotulado 1. Sale del registro de noviembre cono_azar_sts13_2.json.
- Ningún último punto da pila de dominancia en el orden por peso. Los trece dan pila de un lado.
- Con un punto movido a otro lugar hay órdenes con pila de dominancia. El control los lista.

Rotulado 2. Lo halló una búsqueda local del 19 de diciembre.
- Ningún último punto da pila de dominancia en el orden por peso.
- Ningún orden con un solo punto movido da pila de dominancia.
- Un orden con dos puntos movidos sí la da.

Uso: python3 -B control_b3_sts13.py
"""
import time

import control_dominancia_un_lado as un_lado

N = 13
RANGO_1 = [2, 7, 3, 11, 4, 9, 1, 6, 0, 5, 10, 8, 12]
RANGO_2 = [12, 10, 2, 6, 0, 8, 7, 5, 4, 1, 11, 3, 9]
ORDEN_2 = [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 8, 0]


def sistema(rango):
    assert sorted(rango) == list(range(N))
    geo = sorted({tuple(sorted((i + d) % N for d in base)) for base in ((0, 1, 4), (0, 2, 7)) for i in range(N)})
    assert len(geo) == 26
    pares = [(a, b) for r in geo for a in r for b in r if a < b]
    assert len(pares) == 78 and len(set(pares)) == 78     # cada par de puntos está en una sola terna
    rotulo = [N - 1 - rango[x] for x in range(N)]
    return sorted(tuple(sorted(rotulo[x] for x in r)) for r in geo)


def un_punto_movido(rectas):
    """Órdenes que salen del orden por peso al mover un punto, con pila de dominancia."""
    vistos, buenos = [], []
    for x in range(N):
        resto = [y for y in range(N) if y != x]
        for j in range(N):
            orden = resto[:j] + [x] + resto[j:]
            if orden in vistos:
                continue
            vistos.append(orden)
            if un_lado.admite(orden, rectas, "dos"):
                buenos.append(orden)
    return len(vistos), buenos


if __name__ == "__main__":
    t0 = time.time()
    print("Control de dos datos de la Pregunta B3. Ningún humano revisó este archivo.")
    bien = True

    rectas = sistema(RANGO_1)
    print("Rotulado 1. Ternas con rótulos por peso:", un_lado.texto(rectas))
    dom = un_lado.ultimos_buenos(rectas, N, "dos")
    uno = un_lado.ultimos_buenos(rectas, N, "uno")
    print(f"   Últimos puntos con pila de dominancia en el orden por peso: {dom}.")
    print(f"   Últimos puntos con pila de un lado: {uno}.")
    vistos, buenos = un_punto_movido(rectas)
    print(f"   Órdenes con un punto movido: {vistos}. Con pila de dominancia: {len(buenos)}.")
    for orden in buenos:
        print("      ", " ".join(str(x) for x in orden))
    bien = bien and dom == [] and uno == list(range(N)) and vistos == 145 and len(buenos) == 10

    rectas = sistema(RANGO_2)
    print("Rotulado 2. Ternas con rótulos por peso:", un_lado.texto(rectas))
    dom = un_lado.ultimos_buenos(rectas, N, "dos")
    uno = un_lado.ultimos_buenos(rectas, N, "uno")
    print(f"   Últimos puntos con pila de dominancia en el orden por peso: {dom}.")
    print(f"   Últimos puntos con pila de un lado: {uno}.")
    vistos, buenos = un_punto_movido(rectas)
    print(f"   Órdenes con un punto movido: {vistos}. Con pila de dominancia: {len(buenos)}.")
    dos = un_lado.admite(ORDEN_2, rectas, "dos")
    print("   Orden con dos puntos movidos:", " ".join(str(x) for x in ORDEN_2))
    print(f"   ¿Tiene pila de dominancia? {'sí' if dos else 'no'}.")
    bien = bien and dom == [] and vistos == 145 and buenos == [] and dos

    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
