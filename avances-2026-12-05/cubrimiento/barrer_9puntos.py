# Barrido para matroides simples de rango 3 con 9 puntos cuya recta mas larga tiene 3 puntos.
# Se toma como L una recta de 3 puntos: quedan 6 puntos en R. Una configuracion es:
#   T = las ternas colineales dentro de R (dos ternas comparten a lo sumo un punto);
#   para cada punto u de L, el conjunto m_u de pares de R que estan en recta con u (pares disjuntos; un par no esta en dos m_u ni dentro de una terna de T).
# Se recorren TODAS las configuraciones etiquetadas (anfitriones sin orden) y se cubre solo la camara 012345:
# todo par (configuracion, orden de pesos) es equivalente, por una permutacion de R, a uno con el orden 012345.
# Filtro: solo se corren las configuraciones donde L tiene invariante maximo entre las rectas de 3 puntos de la matroide
# (invariante de una terna = grados de sus tres puntos, ordenados de mayor a menor; grado = cantidad de ternas por el punto).
# Toda matroide tiene una terna de invariante maximo, asi que alcanza.
# Uso: python3 barrer_9puntos.py TRABAJADOR CANTIDAD DIR_SALIDA [TOPE] [MUESTRA_CADA]
import itertools, sys, os, json, time, gzip
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C
TR = list(itertools.combinations(range(6), 3)); PR = list(itertools.combinations(range(6), 2))

def empaquetamientos():
    out = [()]
    def rec(i, act):
        for j in range(i, len(TR)):
            if all(len(set(TR[j]) & set(t)) <= 1 for t in act):
                n = act + (TR[j],); out.append(n); rec(j + 1, n)
    rec(0, ())
    return out

def emparejamientos(pares):
    out = [()]
    def r(i, act, usados):
        for j in range(i, len(pares)):
            p = pares[j]
            if p[0] in usados or p[1] in usados: continue
            n = act + (p,); out.append(n); r(j + 1, n, usados | set(p))
    r(0, (), frozenset())
    return sorted(out)

def configuraciones():
    for T in empaquetamientos():
        prohib = set(p for t in T for p in itertools.combinations(t, 2)); ms = emparejamientos([p for p in PR if p not in prohib])
        for i0 in range(len(ms)):
            s0 = set(ms[i0])
            for i1 in range(i0, len(ms)):
                if ms[i1] and (s0 & set(ms[i1])): continue
                if i1 == i0 and ms[i0]: continue
                s1 = s0 | set(ms[i1])
                for i2 in range(i1, len(ms)):
                    if ms[i2] and (s1 & set(ms[i2])): continue
                    if i2 == i1 and ms[i1]: continue
                    hosts = [ms[i0], ms[i1], ms[i2]]
                    ternas = [("u0", "u1", "u2")] + [tuple("r%d" % x for x in t) for t in T] + [("u%d" % h, "r%d" % p[0], "r%d" % p[1]) for h, m in enumerate(hosts) for p in m]
                    grado = {}
                    for t in ternas:
                        for x in t: grado[x] = grado.get(x, 0) + 1
                    inv = lambda t: tuple(sorted((grado[x] for x in t), reverse=True))
                    if inv(ternas[0]) == max(inv(t) for t in ternas): yield T, hosts

if __name__ == "__main__":
    w, nw, dirsal = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; tope = int(sys.argv[4]) if len(sys.argv) > 4 else 900
    cada = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    os.makedirs(dirsal, exist_ok=True); registro = os.path.join(dirsal, "resumen_9p_%d.jsonl" % w); hechas = set()
    if os.path.exists(registro):
        for l in open(registro): hechas.add(json.loads(l)["i"])
    salida = gzip.open(os.path.join(dirsal, "certs_9p_%d.jsonl.gz" % w), "at")
    t00 = time.time(); n = 0
    for i, (T, hosts) in enumerate(configuraciones()):
        if i % cada != 0 or (i // cada) % nw != w or i in hechas: continue
        pos = [[tuple(p) for p in m] for m in hosts if m]; nfree = sum(1 for m in hosts if not m)
        t0 = time.time(); msgs = []
        ok, cons = C.cubrir_config(6, [tuple(t) for t in T], pos, nfree, "012345", tope, log=msgs.append, nombre="9p_%d" % i)
        cuenta = {}
        for c in cons:
            cuenta[c["familia"]] = cuenta.get(c["familia"], 0) + 1; c.pop("muestra", None)
        salida.write(json.dumps({"i": i, "tipo": "9p", "largas": T, "pos": pos, "nfree": nfree, "orden": "012345", "ok": ok, "construcciones": cons}, default=str) + "\n"); salida.flush()
        with open(registro, "a") as fh:
            fh.write(json.dumps({"i": i, "ok": ok, "n": len(cons), "familias": cuenta, "seg": round(time.time() - t0, 1), "msg": msgs[-1] if (msgs and not ok) else ""}) + "\n")
        n += 1
        if n % 200 == 0 or not ok: print("trabajador %d: %d corridas, ultima i = %d, %s, %.0f s en total" % (w, n, i, "ok" if ok else "NO CUBIERTA: " + (msgs[-1] if msgs else ""), time.time() - t00), flush=True)
    print("FIN trabajador %d: %d corridas en %.0f s" % (w, n, time.time() - t00), flush=True)
