# Barrido de todas las configuraciones N = L ∪ R para un tipo de R (ver cubrir_rl.TIPOS): gp5, c3a, c3b, c4, gp4, k1.
# Un representante por orbita de los automorfismos de R y una camara por orbita del estabilizador. Guarda un certificado por camara.
# Uso: python3 barrer_rl.py TIPO TRABAJADOR CANTIDAD_DE_TRABAJADORES DIR_SALIDA [TOPE_SEG_POR_CAMARA]
import sys, os, json, time, gzip
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C
if __name__ == "__main__":
    tipo, w, nw, dirsal = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; tope = int(sys.argv[5]) if len(sys.argv) > 5 else 900
    os.makedirs(dirsal, exist_ok=True)
    k, largas, reps, camaras = C.configuraciones(tipo)
    registro = os.path.join(dirsal, "resumen_%s_%d.jsonl" % (tipo, w)); hechas = set()
    if os.path.exists(registro):
        for l in open(registro):
            d = json.loads(l); hechas.add((d["ci"], d["orden"]))
    print("tipo %s: %d configuraciones; trabajador %d de %d" % (tipo, len(reps), w, nw), flush=True)
    for ci, conf in enumerate(reps):
        if ci % nw != w: continue
        M, S = conf; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
        for o in camaras(conf):
            orden = "".join(map(str, o))
            if (ci, orden) in hechas: continue
            t0 = time.time(); msgs = []
            ok, cons = C.cubrir_config(k, largas, pos, nfree, orden, tope, log=msgs.append, nombre="%s_%d" % (tipo, ci))
            cuenta = {}
            for c in cons:
                cuenta[c["familia"]] = cuenta.get(c["familia"], 0) + 1; c.pop("muestra", None)
            with gzip.open(os.path.join(dirsal, "cert_%s_%d_%s.json.gz" % (tipo, ci, orden)), "wt") as fh:
                json.dump({"tipo": tipo, "ci": ci, "conf": conf, "pos": pos, "nfree": nfree, "orden": orden, "construcciones": cons}, fh, default=str)
            with open(registro, "a") as fh:
                fh.write(json.dumps({"ci": ci, "orden": orden, "ok": ok, "n": len(cons), "familias": cuenta, "seg": round(time.time() - t0, 1), "msg": msgs[-1] if (msgs and not ok) else ""}) + "\n")
            print("%s conf %d (%d fusiones, %d simples, %d libres) orden %s: %s, %d construcciones %s, %.1f s" % (tipo, ci, len(M), len(S), nfree, orden, "CUBIERTO" if ok else "NO CUBIERTO", len(cons), cuenta, time.time() - t0), flush=True)
    print("FIN trabajador %d" % w, flush=True)
