# Revision independiente, item 3: para cada certificado arma desde la geometria la region exacta de cada construccion
# (programa dinamico sobre las elecciones de la clase de L) y pide a z3 un punto de la camara, con la restriccion, fuera de todas.
# Uso: python3 revision_uneje_z3.py TRABAJADOR CANTIDAD MODO SALIDA.jsonl TOPE_SEG [FILTRO_CI_ORDEN ...]
#   MODO: ge  = restriccion del texto: algun anfitrion pesa >= que el tercer punto mas pesado de R
#         gt  = complemento exacto de RL5g: algun anfitrion pesa >  que el tercer punto mas pesado
#   Con la variable de entorno ENTEROS=1 los pesos son enteros positivos (QF_LIA) en lugar de reales.
#         none = sin restriccion (control: debe dar sat salvo camaras triviales)
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
import revision_uneje_lib as L
def main():
    w, nw, modo, salida, tope = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5])
    filtro = set(sys.argv[6:])
    cf = L.configuraciones(); certs = L.cargar_certs()
    hechos = set()
    if os.path.exists(salida):
        for l in open(salida):
            d = json.loads(l); hechos.add((d["pasada"], d["ci"], d["orden"]))
    for k, d in enumerate(certs):
        c = d["cert"]
        if k % nw != w: continue
        if filtro and ("%d:%s" % (c["ci"], c["orden"])) not in filtro: continue
        if (d["pasada"], c["ci"], c["orden"]) in hechos: continue
        t0 = time.time(); geo = L.Geo(cf[c["ci"]]); V = {p: (z3.Int(p) if os.environ.get("ENTEROS") else z3.Real(p)) for p in geo.points}
        s = z3.Solver(); s.set("timeout", tope * 1000)
        for p in geo.points: s.add(V[p] > 0)
        o = [V["r" + ch] for ch in c["orden"]]
        for i in range(4): s.add(o[i] >= o[i + 1])
        if modo == "ge": s.add(z3.Or([V[u] >= o[2] for u in geo.hosts]))
        elif modo == "gt": s.add(z3.Or([V[u] > o[2] for u in geo.hosts]))
        nloc = 0; fam = {}
        for x in c["construcciones"]:
            et, sob = L.construir(geo, x); assert not sob
            s.add(z3.Not(L.region_z3(z3, V, et))); fam[x["familia"]] = fam.get(x["familia"], 0) + 1
        t1 = time.time(); r = s.check(); t2 = time.time()
        punto = None
        if r == z3.sat:
            m = s.model(); punto = {p: str(m.eval(V[p], model_completion=True)) for p in geo.points}
        reg = {"pasada": d["pasada"], "ci": c["ci"], "orden": c["orden"], "estado_autor": c["estado"], "modo": modo, "z3": str(r),
               "construcciones": len(c["construcciones"]), "familias": fam, "seg_armado": round(t1 - t0, 2), "seg_z3": round(t2 - t1, 2), "punto": punto}
        with open(salida, "a") as fh: fh.write(json.dumps(reg) + "\n")
        print(json.dumps({k_: v for k_, v in reg.items() if k_ != "punto"}), flush=True)
main()
