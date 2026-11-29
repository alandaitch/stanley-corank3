"""Certificados TP/TL (programa del autor, solo numeros) para grillas m x n de r3_t5; verificacion propia.
Uso: python3 r3_t6_grillas_tp.py smax tiempo pesos mxn,mxn,... [amax]"""
import sys, time
sys.path.insert(0, '.')
from r3_run import *  # noqa
from r3_t5_grillas import perfil_grilla  # noqa
smax, tiempo = int(sys.argv[1]), int(sys.argv[2])
amax = int(sys.argv[5]) if len(sys.argv) > 5 else None
pesos = tuple(int(x) for x in sys.argv[3].split(","))
for par in sys.argv[4].split(","):
    m, n = map(int, par.split("x"))
    r, e = perfil_grilla(m, n)
    t0 = time.time()
    o, s = certificado(r, e, smax, tiempo=tiempo, tope=1, amax=amax)
    t1 = time.time()
    v = chequear(r, e, o, s, pesos) if s else "sin certificado"
    print("grilla%dx%d" % (m, n), "W", sum(r), "smax", smax, v,
          [k[1] for k in (s or {}) if k[0] == "z"], round(t1 - t0, 1), round(time.time() - t1, 1), flush=True)
