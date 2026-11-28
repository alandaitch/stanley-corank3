# Lema B (balance): en toda PVE con pesos 1 y 2,
#   suma sobre partes finas de ceil((c-1)/2) = suma_{L != L0} tau(w_L) - A_T,
# con A_T el área de los pisos gruesos. Control sobre las pilas guardadas y
# conteo de la condición necesaria de la regla M (sigma <= K si H impar; sigma <= 2K si H par).
import json, glob
from perfiles import tau
from collections import Counter
st = Counter()
for f in ["reglaM_0_1700.log", "reglaM_1700_3391.log", "filas_M_0_3391.log"]:
    for l in open(f):
        o = json.loads(l)
        fl = o.get("pisos")
        if not fl: continue
        n, K, sec = o["n"], o["K"], o["sec"]
        izq = sum((c - 1 + 1)//2 for t, comp in fl if t == 1 for c in comp)
        AT = 0; tot = n
        for t, comp in fl:
            tot -= t
            assert sum(comp) == tot
            if t == 2: AT += tot
        der = sum(tau(w) for w in sec) - AT
        st["pilas"] += 1; st["igualdad"] += (izq == der)
P = json.load(open("perfiles_9.json"))
for o in P:
    if o["bp"] >= 0: continue
    n, K = o["n"], o["K"]; H = n - K
    if H % 2 == 1:
        sig = o["sigma_area"] + K          # sigma de la Prop. 9.1 con h = (H-1)/2
        st["H impar"] += 1; st["H impar con sigma>K"] += sig > K
    elif o["sigma_area"] > 0:
        st["H par, sigma>0"] += 1; st["H par con sigma>2K"] += o["sigma_area"] > 2*K
print(json.dumps(st))
