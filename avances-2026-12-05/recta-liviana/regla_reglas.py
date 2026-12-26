# Reglas explicitas para omega, dado sigma. Cada regla depende solo de la configuracion y de sigma (no de los pesos).
# Notacion: para un lugar u, E[u] = lista de (s, t): s = posicion en sigma del primer punto del par (la etapa),
# t = posicion de la ficha (el segundo punto). Los puntos libres no tienen pares y van primero.
# "Trayectoria" de la ficha t: sus lugares pos(1, t), ..., pos(t-1, t). Sin fusiones, omega = trayectorias de las fichas
# en orden de muerte decreciente (la ultima ficha primero), cada una en orden de etapas, cumple (F).
import regla_lib as RL

def _orden(I, claves):
    return sorted(I.nombres, key=lambda u: (claves[u], u))

def regla(nombre):
    def f(I, sigma):
        if nombre in ("topo", "topo_tmax"): return topo(I, sigma, "tmin" if nombre == "topo" else "tmax")[0]
        E = RL.etapas(I, sigma); c = {}
        for u in I.nombres:
            ps = E[u]
            if not ps: c[u] = (-10**9,); continue
            if nombre == "tmin":          # el lugar va en la trayectoria de su ficha que muere primero
                s, t = min(ps, key=lambda p: (p[1], p[0])); c[u] = (-t, s)
            elif nombre == "tmax":        # ... de su ficha que muere ultima
                s, t = max(ps, key=lambda p: (p[1], p[0])); c[u] = (-t, s)
            elif nombre == "tmax_smax":
                c[u] = (-max(p[1] for p in ps), max(p[0] for p in ps))
            elif nombre == "smin":        # ... del par de etapa mas temprana
                s, t = min(ps); c[u] = (-t, s)
            elif nombre == "smax":        # ... del par de etapa mas tardia
                s, t = max(ps); c[u] = (-t, s)
            elif nombre == "diag_tmin":   # otra extension lineal sin fusiones: por distancia t - s decreciente, luego t decreciente
                s, t = min(ps, key=lambda p: (p[1], p[0])); c[u] = (-(t - s), -t)
            elif nombre == "diag_tmax":
                s, t = max(ps, key=lambda p: (p[1], p[0])); c[u] = (-(t - s), -t)
            elif nombre == "tmin_inv":    # trayectorias con las etapas al reves dentro de cada bloque
                s, t = min(ps, key=lambda p: (p[1], p[0])); c[u] = (-t, -s)
            elif nombre == "ult":         # cebolla simple: por ultima etapa de uso
                c[u] = (max(p[0] for p in ps),)
            else: raise ValueError(nombre)
        return _orden(I, c)
    return f

def menor(p, q):
    """Orden de los pares (s, t) de la Observacion TP: p antes que q si t_q <= t_p y t_q - s_q <= t_p - s_p (p != q)."""
    (s, t), (s2, t2) = p, q
    return p != q and t2 <= t and (t2 - s2) <= (t - s)

def topo(I, sigma, prio="tmin"):
    """Orden topologico del cociente del orden de pares por los lugares. Si hay ciclo, toma el lugar de menor clave
    entre los que quedan (rompe restricciones). Clave: la de tmin (o tmax). Devuelve (omega, hubo_ciclo)."""
    import itertools
    E = RL.etapas(I, sigma); nodos = [u for u in I.nombres if E[u]]
    succ = {u: set() for u in nodos}
    for u, v in itertools.permutations(nodos, 2):
        if any(menor(p, q) for p in E[u] for q in E[v]): succ[u].add(v)
    pre = {u: 0 for u in nodos}
    for u in nodos:
        for v in succ[u]: pre[v] += 1
    if prio == "tmin": rep = lambda u: min(E[u], key=lambda p: (p[1], p[0]))
    else: rep = lambda u: max(E[u], key=lambda p: (p[1], p[0]))
    key = lambda u: (-rep(u)[1], rep(u)[0], u)
    hechos = []; resto = set(nodos); ciclo = False
    while resto:
        listos = [u for u in resto if pre[u] == 0]
        if not listos: ciclo = True; listos = list(resto)
        u = min(listos, key=key); hechos.append(u); resto.discard(u)
        for v in succ[u]: pre[v] -= 1
    return [u for u in I.nombres if not E[u]] + hechos, ciclo

def construcciones(I, sigmas, reglas):
    out = []; vistos = set()
    for sg in sigmas:
        for r in reglas:
            om = regla(r)(I, sg); key = (tuple(sg), tuple(om))
            if key not in vistos: vistos.add(key); out.append((list(sg), om, r))
    return out
