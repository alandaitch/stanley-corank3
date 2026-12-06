# Revision independiente, item 2: control por programa propio de los Lemas M y F (y de la formula de h propia contra fuerza bruta).
# Uso: python3 revision_uneje_lemas.py SEMILLA N_M N_F
import sys, os, random, itertools, time, collections, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L

CF = L.configuraciones()
def nombres_lugares(geo):
    v = [str(("v", "r%d" % i, "r%d" % j)) for i, j in itertools.combinations(range(5), 2)]
    return list(geo.L) + v

def valida_cadena(a, et, ch):
    rows = [et[s]["opts"][ch[s]] for s in range(len(et))]
    return all(L.l4_num(a, rows[s], rows[s + 1], et[s + 1]["j"]) for s in range(len(et) - 1))

def sorteo_pesos(rng, geo, esc):
    return {p: rng.randint(1, esc) for p in geo.points}

# ---------------- h por formula contra fuerza bruta ----------------
def control_h(rng, n):
    ok = 0
    while ok < n:
        ci = rng.randrange(len(CF)); geo = L.Geo(CF[ci])
        if len(geo.points) > 12: continue
        a = {p: 1 for p in geo.points}
        extra = rng.randint(0, 12 - len(geo.points))
        for _ in range(extra): a[rng.choice(geo.points)] += 1
        h1 = L.hvec(geo, a); h2 = L.hvec_np(geo, a); h3 = L.h_fuerza_bruta(geo, a)
        assert h1 == h2 == h3, (ci, a, h1, h2, h3)
        ok += 1
    return ok

# ---------------- Lema M ----------------
def lema_m(rng, objetivo):
    st = collections.Counter(); t0 = time.time()
    while st["casos validos"] < objetivo:
        ci = rng.randrange(len(CF)); geo = L.Geo(CF[ci])
        if len(geo.hosts) < 2: continue
        p = rng.randint(2, min(5, len(geo.hosts))); P = rng.sample(geo.hosts, p)
        R = geo.R[:]; rng.shuffle(R); orden = P + R
        om = nombres_lugares(geo); rng.shuffle(om)
        try: et, sob = L.etapas(geo, orden, omega=om, sigma=R)
        except AssertionError: st["pila mal formada"] += 1; continue
        if len(et) <= p: continue
        ch = [(len(et[s]["opts"]) - 1 if s < p else 0) for s in range(len(et))]    # clase de L ultima en las etapas de P
        esc = rng.choice([2, 3, 4, 6, 10]); a = sorteo_pesos(rng, geo, esc)
        st["intentos"] += 1
        v = valida_cadena(a, et, ch)
        # Parte 1: la validez no depende de a(u_1), en los dos sentidos (valida o no)
        for _ in range(2):
            b = dict(a); b[P[0]] = rng.randint(1, 3 * esc)
            st["cambio solo u_1"] += 1
            if valida_cadena(b, et, ch) != v: st["FALLA independencia de u_1"] += 1
        if not v: continue
        st["casos validos"] += 1
        # Parte 2: subir a(u_2..u_p) y cambiar a(u_1)
        for _ in range(3):
            b = dict(a); b[P[0]] = rng.randint(1, 3 * esc)
            for u in P[1:]: b[u] = a[u] + rng.randint(0, 3 * esc)
            st["variantes"] += 1
            if not valida_cadena(b, et, ch): st["FALLA monotonia"] += 1
        # Control negativo: bajar a 1 algun a(u_t), t >= 2
        t = rng.randrange(1, p); b = dict(a); b[P[t]] = 1
        if a[P[t]] > 1:
            st["neg: bajados"] += 1
            if not valida_cadena(b, et, ch): st["neg: se rompe"] += 1
        # Control de necesidad de "L ultima": con L primera en alguna etapa de P, subir a(u_t), t >= 2, puede romper la validez
        if any(len(et[s]["opts"]) > 1 for s in range(p)):
            ch2 = [0] * len(et)
            if valida_cadena(a, et, ch2):
                st["neg2: L primera valida"] += 1
                b = dict(a)
                for u in P[1:]: b[u] = a[u] + rng.randint(1, 3 * esc)
                st["neg2: subidos"] += 1
                if not valida_cadena(b, et, ch2): st["neg2: L primera, se rompe al subir"] += 1
                b = dict(a); b[P[0]] = rng.randint(1, 3 * esc)
                if valida_cadena(b, et, ch2) != True: st["neg2: L primera, cambia al mover a(u_1)"] += 1
    st["seg"] = round(time.time() - t0, 1)
    return dict(st)

# ---------------- Lema F ----------------
def aplanar(fila, rng):
    """Abre cada clase de R en puntos sueltos (orden interno al azar); la clase de L queda en su lugar."""
    out = []
    for cl in fila:
        if cl & L_set[0]: out.append(cl)
        else:
            pts = sorted(cl); rng.shuffle(pts); out += [frozenset([x]) for x in pts]
    return out
L_set = [None]

def lema_f(rng, objetivo, masa_max_ideal=60):
    st = collections.Counter(); t0 = time.time()
    while st["casos validos"] < objetivo:
        ci = rng.randrange(len(CF)); geo = L.Geo(CF[ci])
        if len(geo.hosts) < 2: continue
        # pila de N que empieza por un punto de L: mezcla de puntos de L (el primero fijo) y de R
        Lsub = rng.sample(geo.hosts, rng.randint(1, len(geo.hosts))); R = geo.R[:]; rng.shuffle(R)
        orden = [Lsub[0]]; resto_L = Lsub[1:]; resto_R = R[:]
        while resto_L or resto_R:
            if resto_L and (not resto_R or rng.random() < 0.4): orden.append(resto_L.pop(0))
            else: orden.append(resto_R.pop(0))
        om = nombres_lugares(geo); rng.shuffle(om)
        try: et, sob = L.etapas(geo, orden, omega=om, sigma=[x for x in orden if x in geo.Rset])
        except AssertionError: st["pila mal formada"] += 1; continue
        esc = rng.choice([2, 3, 4, 6]); a = sorteo_pesos(rng, geo, esc); st["intentos"] += 1
        chs = [ch for ch in itertools.product(*[range(len(e["opts"])) for e in et]) if valida_cadena(a, et, ch)] if len(et) <= 8 else []
        if not chs: continue
        ch = rng.choice(chs); st["casos validos"] += 1
        k = rng.choice([1, 2]); geo2 = L.Geo(CF[ci], nfree_extra=k); L_set[0] = geo2.Lset
        nuevos = [f for f in geo2.free[-k:]]; a2 = dict(a)
        for f in nuevos: a2[f] = rng.randint(1, 6 * esc)
        for neg in (False, True):
            # fila de u_1 en N con la clase de L primera o ultima (segun la cadena); en el control negativo, la posicion contraria
            fila_u1 = et[0]["opts"][ch[0]]
            lcl_primera = bool(fila_u1[0] & geo.Lset)
            if neg:
                if len(et[0]["opts"]) < 2: continue
            prev = fila_u1; rows_new = []; js = []
            Qs = set(geo2.points); mal_geo = False
            for m, f in enumerate(reversed(nuevos)):          # se borra primero el ultimo nuevo
                base = aplanar(prev, rng)
                # en N^+ la clase de L es el conjunto de los puntos de L presentes menos f
                Lpres = frozenset(x for x in Qs if x in geo2.Lset and x != f)
                fila = []
                for cl in base:
                    fila.append(Lpres if cl & geo2.Lset else cl)
                if neg:                                          # mover la clase de L al otro extremo
                    li = [cl for cl in fila if cl & geo2.Lset][0]; rest = [cl for cl in fila if not (cl & geo2.Lset)]
                    fila = ([li] + rest) if not (fila[0] & geo2.Lset) else (rest + [li])
                # la geometria de N^+ debe dar estas clases
                cls = geo2.classes(Qs, f)
                if sorted(map(sorted, fila)) != sorted(map(sorted, cls)): mal_geo = True
                rows_new.append(fila); js.append(f); Qs.discard(f); prev = fila
            if mal_geo: st["FALLA: clases de f distintas de la geometria"] += 1; continue
            ets2 = [{"j": j, "opts": [r]} for j, r in zip(js, rows_new)] + [{"j": e["j"], "opts": [e["opts"][ch[s]]]} for s, e in enumerate(et)]
            rows = [e["opts"][0] for e in ets2]
            ok = all(L.l4_num(a2, rows[s], rows[s + 1], ets2[s + 1]["j"]) for s in range(len(rows) - 1))
            if neg:
                st["neg: pila con L en posicion contraria probada"] += 1; st["neg: falla Lema 4"] += (not ok)
                continue
            st["extensiones"] += 1
            if not ok: st["FALLA Lema 4 en la extension"] += 1
            if sum(a2.values()) <= masa_max_ideal:
                h = L.hvec_np(geo2, a2); err = L.controlar_ideal(a2, ets2, rows, h)
                st["ideales completos"] += 1
                if err: st["FALLA ideal completo"] += 1
    st["seg"] = round(time.time() - t0, 1)
    return dict(st)

if __name__ == "__main__":
    semilla, nM, nF = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    print("h por formula (dos implementaciones) contra fuerza bruta: casos", control_h(rng, 150), "sin diferencias", flush=True)
    print("LEMA M", json.dumps(lema_m(rng, nM)), flush=True)
    print("LEMA F", json.dumps(lema_f(rng, nF)), flush=True)
