# Revision independiente, item 4: control directo por puntos enteros al azar.
# Para cada punto de la camara con la restriccion: alguna construccion del certificado da una pila anidada (Lema 4 propio,
# con programa dinamico y, aparte, con la pila explicita) y, con masa chica, el multicomplejo completo cumple ideal de orden,
# pureza y conteo por grado igual a h (calculado con formula de Tutte propia).
# Uso: python3 revision_uneje_puntos.py SEMILLA POR_CAMARA MASA_MAX_IDEAL [SALIDA_PUNTOS_SIN_CUBRIR.json]
import sys, os, json, random, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
import gzip

MODO = os.environ.get("MODO", "normal")
def sorteo_borde(rng, geo, orden):
    """Pesos grandes (hasta 10^6) con empates y casi empates entre pesos de R y entre anfitriones y el tercer punto."""
    while True:
        base = rng.choice([10, 1000, 10**6]); r = [rng.randint(base // 2, base)]
        for _ in range(4): r.append(max(1, r[-1] - rng.choice([0, 0, 1, 2, rng.randint(0, base // 3)])))
        a = {}
        for ch, v in zip(orden, r): a["r" + ch] = v
        t = r[2]
        for u in geo.hosts: a[u] = max(1, t + rng.choice([-1, 0, 0, 1, 2, rng.randint(-base // 2, base)]))
        for f in geo.free: a[f] = rng.randint(1, 2 * base)
        if L.restr_ge(geo, a, orden): return a, base

def sorteo(rng, geo, orden):
    if MODO == "borde": return sorteo_borde(rng, geo, orden)
    esc = rng.choice([2, 3, 4, 6, 10, 20, 60])
    while True:
        r = sorted((rng.randint(1, esc) for _ in range(5)), reverse=True)
        a = {}
        for ch, v in zip(orden, r): a["r" + ch] = v
        for u in geo.hosts: a[u] = rng.randint(1, max(1, int(esc * rng.choice([1, 1, 2, 3]))))
        for f in geo.free: a[f] = rng.randint(1, 2 * esc)
        if L.restr_ge(geo, a, orden): return a, esc

def main():
    semilla, por_cam, masa_max = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla); cf = L.configuraciones()
    finales = {}
    for d in L.cargar_certs():
        k = (d["cert"]["ci"], d["cert"]["orden"])
        if d["pasada"] == 2 or k not in finales: finales[k] = d["cert"]
    # certificado de 175 / 40123
    c175 = json.load(gzip.open(os.path.join(L.AQUI, "pruebas", "ir_40123.json.gz"), "rt")); finales[(175, "40123")] = c175
    stats = collections.Counter(); porfam = collections.Counter(); malos = []; sin_cubrir = []; por_camara = collections.Counter()
    t0 = time.time(); cache = {}
    for k in sorted(finales):
        c = finales[k]; geo = L.Geo(cf[k[0]])
        ets = [L.construir(geo, x)[0] for x in c["construcciones"]]; fams = [x["familia"] for x in c["construcciones"]]
        n_pts = por_cam if k != (175, "40123") else 60
        for _ in range(n_pts):
            a, esc = sorteo(rng, geo, k[1]); stats["puntos"] += 1; por_camara[k] += 1
            assert L.camara_ok(a, k[1]) and L.restr_ge(geo, a, k[1])
            estricta = L.restr_gt(geo, a, k[1]); stats["con restriccion estricta"] += estricta
            assert estricta == L.complemento_RL5g(geo, a, k[1])
            # pila por programa dinamico y por pila explicita
            hall = None
            for i, et in enumerate(ets):
                if L.region_num(a, et):
                    ch = L.region_num_explicita(a, et)
                    if ch is None: stats["DP dice si, explicita dice no"] += 1; malos.append(("DP/explicita", k, a)); continue
                    hall = (i, et, ch); break
            if hall is None:
                stats["punto sin construccion"] += 1; sin_cubrir.append({"ci": k[0], "orden": k[1], "a": a}); continue
            i, et, ch = hall; porfam[fams[i]] += 1; stats["con pila anidada (Lema 4)"] += 1
            # ningun otro: contar tambien cuantas construcciones validas hay
            rows = [et[s]["opts"][ch[s]] for s in range(len(et))]
            # control: Lema 4 en cada transicion con la fila elegida
            assert all(L.l4_num(a, rows[s], rows[s + 1], et[s + 1]["j"]) for s in range(len(et) - 1))
            masa = sum(a.values())
            if masa <= masa_max:
                h = L.hvec_np(geo, a); err = L.controlar_ideal(a, et, rows, h)
                stats["ideales completos"] += 1
                if err: stats["ideal con falla"] += 1; malos.append((err, k, a))
                # h basico
                assert h[0] == 1
        if len(por_camara) % 50 == 0: print("camaras", len(por_camara), dict(stats), "%.0f s" % (time.time() - t0), flush=True)
    print(json.dumps({"stats": dict(stats), "por_familia_de_la_primera_valida": dict(porfam), "camaras": len(por_camara), "seg": round(time.time() - t0, 1)}))
    print("malos:", malos[:5])
    if len(sys.argv) > 4: json.dump(sin_cubrir, open(sys.argv[4], "w"))
main()
