# Barrido de las camaras de gp5 donde el Teorema L5 uso 3 ejes, con cubrimiento solo de 1 eje (cubrir_ir.py),
# con la restriccion "algun anfitrion pesa al menos el tercer punto de R" (el resto es el Teorema RL5g).
# Uso: python3 barrer_uneje.py TRABAJADOR CANTIDAD DIR TOPE_SEG [LISTA.json] [PRESUPUESTO_SEG]
import sys, os, json, time
import cubrir_ir as CI
if __name__ == "__main__":
    w, nw, d, tope = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    lista = json.load(open(sys.argv[5] if len(sys.argv) > 5 else "camaras_3ejes.json"))
    pres = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
    os.makedirs(d, exist_ok=True); reg = os.path.join(d, "resumen_%d.jsonl" % w); hechas = set()
    if os.path.exists(reg):
        for l in open(reg): x = json.loads(l); hechas.add((x["ci"], x["orden"]))
    for i, (ci, orden) in enumerate(lista):
        if i % nw != w or (ci, orden) in hechas: continue
        t0 = time.time(); msgs = []
        est, cons, punto = CI.cubrir(ci, orden, tope, "tercero", pres, os.path.join(d, "cert_%d_%s.json.gz" % (ci, orden)), log=msgs.append)
        cnt = {}
        for c in cons: cnt[c["familia"]] = cnt.get(c["familia"], 0) + 1
        with open(reg, "a") as fh:
            fh.write(json.dumps({"ci": ci, "orden": orden, "estado": est, "n": len(cons), "familias": cnt, "seg": round(time.time() - t0, 1), "punto": punto}) + "\n")
        print(ci, orden, est, len(cons), cnt, round(time.time() - t0), flush=True)
    print("FIN trabajador %d" % w, flush=True)
