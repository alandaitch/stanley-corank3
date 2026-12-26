# Barrido general (version 2). Lista: entradas [tipo, ci, orden, restriccion].
# Si SEMILLAS tiene un certificado viejo de la misma camara, se copia como punto de partida: cubrir_ir.py lo reanuda
# (en modo EXTENSIBLE=1 descarta las construcciones que no se extienden a puntos libres).
# Uso: python3 barrer2.py TRABAJADOR CANTIDAD DIR TOPE_SEG LISTA.json [PRESUPUESTO_SEG] [DIR_SEMILLAS]
import sys, os, json, time, shutil
import cubrir_ir as CI
if __name__ == "__main__":
    w, nw, d, tope, lista = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.load(open(sys.argv[5]))
    pres = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0; sem = sys.argv[7] if len(sys.argv) > 7 else None
    os.makedirs(d, exist_ok=True); reg = os.path.join(d, "resumen_%d.jsonl" % w); hechas = set()
    if os.path.exists(reg):
        for l in open(reg): x = json.loads(l); hechas.add((x["tipo"], x["ci"], x["orden"]))
    for i, (tipo, ci, orden, res) in enumerate(lista):
        if i % nw != w or (tipo, ci, orden) in hechas: continue
        nombre = "cert_%s_%d_%s.json.gz" % (tipo, ci, orden); sal = os.path.join(d, nombre)
        if sem and not os.path.exists(sal):
            for cand in (nombre, "cert_%d_%s.json.gz" % (ci, orden)):
                if os.path.exists(os.path.join(sem, cand)): shutil.copy(os.path.join(sem, cand), sal); break
        t0 = time.time(); msgs = []
        est, cons, punto = CI.cubrir(ci, orden, tope, res, pres, sal, log=msgs.append, tipo=tipo)
        cnt = {}
        for c in cons: cnt[c["familia"]] = cnt.get(c["familia"], 0) + 1
        with open(reg, "a") as fh:
            fh.write(json.dumps({"tipo": tipo, "ci": ci, "orden": orden, "estado": est, "n": len(cons), "familias": cnt, "seg": round(time.time() - t0, 1), "punto": punto}) + "\n")
        print(tipo, ci, orden, est, len(cons), cnt, round(time.time() - t0), flush=True)
    print("FIN trabajador %d" % w, flush=True)
