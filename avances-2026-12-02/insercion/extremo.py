# Prueba de extremo a extremo: fila insertable de la tabla -> insertar m puntos privados por rango -> chequear (F).
# Cierra la duda del experimento numerico: con filas NO insertables la insercion fallaba en el paralelogramo.
import itertools, json, random, sys, os
from insercion import chequear_F, insertar
from insertable import CLASES, automorfismos
AQUI = os.path.dirname(os.path.abspath(__file__))

def cargar(nombre, suf="na"):
    return json.load(open(os.path.join(AQUI, "filas_%s_%s.json" % (nombre.replace("+", "mas"), suf))))

def probar_clase(nombre, N, rng, suf="na"):
    T = cargar(nombre, suf)
    k0 = T["k"]; fus = [tuple(tuple(l) for l in g) for g in T["fusiones"]]
    G = automorfismos(k0, fus)
    por_orden = {tuple(f["orden"]): f for f in T["filas"]}
    st = {"ok": 0, "falla": 0, "sin_fila": 0}; ej = None
    for it in range(N):
        m = rng.randint(0, 5); k = k0 + m
        modo = rng.randint(0, 3)
        if modo == 0: a = [rng.randint(1, 6) for _ in range(k)]
        elif modo == 1: a = [rng.randint(1, 100) for _ in range(k)]
        elif modo == 2: a = [2 ** rng.randint(0, 10) + rng.randint(0, 1) for _ in range(k)]
        else: a = [rng.randint(1, 3) for _ in range(k0)] + [rng.randint(2, 9) for _ in range(m)]
        clave = lambda x: (-a[x], x)
        orden = tuple(sorted(range(k0), key=clave))
        # llevar el orden a un representante de la tabla con un automorfismo g: g(orden) esta en la tabla
        fila = None
        for g in G:
            im = tuple(g[x] for x in orden)
            if im in por_orden:
                inv = [0] * k0
                for x in range(k0): inv[g[x]] = x
                f = por_orden[im]
                sigma = [inv[x] for x in f["sigma"]]
                omega = [tuple(sorted(inv[x] for x in par)) for par in f["omega"]]
                fila = (sigma, omega); break
        if fila is None: st["sin_fila"] += 1; continue
        # posiciones de la configuracion completa; cada posicion se nombra por una recta representante
        pos = {frozenset(p): ("h",) + p for p in itertools.combinations(range(k), 2)}
        rep = {}
        for g_ in fus:
            lineas = [tuple(sorted(l)) for l in g_]
            for l in lineas: rep[l] = lineas
        sigma, omega0 = fila
        # la tabla nombra cada posicion por una de sus rectas; unificar nombres por grupo de fusion
        def nombre_pos(par):
            par = tuple(sorted(par))
            return ("h",) + (min(rep[par]) if par in rep else par)
        for p in itertools.combinations(range(k), 2): pos[frozenset(p)] = nombre_pos(p)
        omega = [nombre_pos(par) for par in omega0]
        assert len(set(omega)) == len(omega) == len(set(pos[frozenset(p)] for p in itertools.combinations(range(k0), 2)))
        if chequear_F(sigma, omega, pos, a) is not None:
            st["falla"] += 1
            if ej is None: ej = ("nucleo", m, a, sigma)
            continue
        sg, om = list(sigma), list(omega)
        priv = list(range(k0, k)); rng.shuffle(priv)         # orden de insercion al azar
        for e in priv:
            j = 1
            while j < len(sg) and clave(sg[j]) < clave(e): j += 1
            sg, om = insertar(sg, om, pos, e, j)
        if chequear_F(sg, om, pos, a) is None: st["ok"] += 1
        else:
            st["falla"] += 1
            if ej is None: ej = ("insercion", m, a, sg)
    return st, ej

if __name__ == "__main__":
    rng = random.Random(17)
    for nm, suf in [("una", "na"), ("paralelogramo", "na"), ("paralelogramo", "f"), ("paralelogramo+1", "na"), ("n5", "na"), ("n6a", "na"), ("n6b", "na"), ("triple", "na")]:
        st, ej = probar_clase(nm, 600, rng, suf)
        print("%-16s tabla %-2s %s %s" % (nm, suf, st, ("EJEMPLO %s" % (ej,)) if ej else "")); sys.stdout.flush()
