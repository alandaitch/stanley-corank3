"""Control ponderado autónomo con la trayectoria inversa de Obstrucción."""
from collections import Counter

from control_obstruccion_maximos import agregar, rectas, todo, n

assert __debug__


def ensayo(pesos):
    assert len(pesos) == n and max(pesos) < 2*min(pesos)
    masa = [sum(u for i, u in enumerate(pesos) if S >> i & 1)
            for S in range(todo+1)]
    cuenta = Counter()
    centros = Counter()

    def visitar(t, bloques, minimo, k, C):
        cuenta[k] += 1
        if k == 1:
            centros[C] += 1
        x, y = 0, masa[todo]
        for i in range(0, len(t), 2):
            V, H = -t[i], t[i+1]
            y -= masa[V]
            for j, L in enumerate(bloques):
                if L & ~(V | H):
                    continue
                e = x + y + masa[L]
                if e < minimo:
                    continue
                Q = L & V
                while Q:
                    P = L ^ Q
                    if P and not (P & ~H):
                        C1 = C or L
                        # Detener ante la primera pareja exterior.
                        assert not (P & ~C1 and Q & ~C1)
                        otros = bloques[:j] + bloques[j+1:]
                        hijos = tuple(S for S in (P, Q) if S & (S-1))
                        visitar(agregar(t, i, P, Q), otros+hijos, e, k+1, C1)
                    Q = (Q-1) & L & V
            x += masa[H]

    visitar((-todo, todo), rectas, 0, 0, 0)
    assert len(centros) == 13 and set(centros.values()) == {14}
    print('Pesos', pesos)
    print('Prefijos', sorted(cuenta.items()))
    print('Total', sum(cuenta.values()))


if __name__ == '__main__':
    ensayo(tuple(13+i for i in range(n)))
    ensayo(tuple(100+99*(i % 2) for i in range(n)))
