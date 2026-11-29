# Pisos con un orden inicial de ladrillos dado. La sección 4 del informe deja libre ese orden.
# Regla I ("inversa"): primera etiqueta decreciente; entre iguales, la cadena de la ronda más tardía va primero.
# Regla 10.3 de DG: primera etiqueta decreciente; entre iguales, la ronda más temprana va primero.
import itertools
from base import dprima


def pisos_orden(n, K, chains, idx):
    """Como base.pisos, con los ladrillos en el orden idx. Devuelve lista de (composición, r, U)."""
    k = n - K
    comp = [['b', i, 1 + len(chains[i])] for i in idx]
    resto = (n - 1) - sum(c[2] for c in comp)
    assert resto >= 0
    comp += [['u', None, 1] for _ in range(resto)]

    def cola(c):
        r = 0
        for y in reversed(c):
            if y[0] == 'u':
                r += 1
            else:
                break
        return r
    out = [([y[2] for y in comp], cola(comp), sum(1 for y in comp if y[0] == 'u'))]
    for s in range(1, k):
        perd = [i for i, c in enumerate(comp) if c[0] == 'b' and s in chains[c[1]]]
        if perd:
            ult = perd[-1]
            ps = set(perd)
            nuevo = []
            for i, c in enumerate(comp):
                if i in ps:
                    t = c[2] - 1
                    nuevo.append(['u', None, 1] if t == 1 else ['b', c[1], t])
                    if i != ult:
                        nuevo.append(['u', None, 1])
                else:
                    nuevo.append(c)
        else:
            r = cola(comp)
            medio = [i for i, c in enumerate(comp[:len(comp) - r]) if c[0] == 'u']
            j = medio[0] if medio else len(comp) - 1
            assert comp[j][0] == 'u'
            nuevo = comp[:j] + comp[j + 1:]
        comp = nuevo
        assert sum(y[2] for y in comp) == n - 1 - s and len(comp) >= 2
        out.append(([y[2] for y in comp], cola(comp), sum(1 for y in comp if y[0] == 'u')))
    return out


def perdida(fl):
    rs = [r for c, r, U in fl]
    Us = [U for c, r, U in fl]
    return sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))


def orden_103(chains):
    return sorted(range(len(chains)), key=lambda i: (-chains[i][0], i))


def orden_inverso(chains):
    return sorted(range(len(chains)), key=lambda i: (-chains[i][0], -i))


def minimo_empates(n, K, chains, tope=5040):
    """Mínimo de la pérdida sobre los órdenes con primera etiqueta decreciente (permuta sólo los empates)."""
    grupos = {}
    for i, c in enumerate(chains):
        grupos.setdefault(c[0], []).append(i)
    claves = sorted(grupos, reverse=True)
    total = 1
    for kk in claves:
        f = 1
        for a in range(2, len(grupos[kk]) + 1):
            f *= a
        total *= f
    if total > tope:
        return None
    mejor = None
    for prod in itertools.product(*[itertools.permutations(grupos[kk]) for kk in claves]):
        idx = [i for g in prod for i in g]
        p = perdida(pisos_orden(n, K, chains, idx))
        if mejor is None or p < mejor[0]:
            mejor = (p, idx)
    return mejor


if __name__ == "__main__":
    # ejemplo de masa 100 de la sección 8.3
    sec = [19] + [4]*17 + [3]*12
    x, t = 31, 19
    ch = dprima(x + t, t, sec)
    print("masa 100: cadenas", ch)
    for nombre, idx in (("regla 10.3", orden_103(ch)), ("regla inversa", orden_inverso(ch))):
        print("  %s: orden %s, pérdida %d" % (nombre, idx, perdida(pisos_orden(x + t, t, ch, idx))))
    print("  mínimo sobre empates:", minimo_empates(x + t, t, ch))
    # ejemplo de 24 puntos de la sección 7
    sec = [10] + [4]*8 + [3]*19
    ch = dprima(24, 10, sec)
    print("24 puntos: cadenas", ch)
    for nombre, idx in (("regla 10.3", orden_103(ch)), ("regla inversa", orden_inverso(ch))):
        print("  %s: orden %s, pérdida %d" % (nombre, idx, perdida(pisos_orden(24, 10, ch, idx))))
    print("  mínimo sobre empates:", minimo_empates(24, 10, ch))
