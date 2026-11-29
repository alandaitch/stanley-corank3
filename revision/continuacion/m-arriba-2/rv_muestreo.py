# Muestreo de la evidencia: el algoritmo del autor produce la pila; el veredicto lo da el verificador propio.
# Uso: python3 rv_muestreo.py semilla cantidad9 cantidad10
import sys, os, json, random, pickle, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from rv_nucleo import completar_rectas, h_conteo, h_formula, verificar_pila
AUT = os.path.abspath(os.path.join(AQUI, '../../../avances-2026-11-28/m-arriba'))
os.chdir(AUT)
sys.path.insert(0, AUT); sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo as GeoA
from perfiles import lineas
from control_final import resolver
from control_todo import pila_fina
sem, c9, c10 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(sem)
out = open(os.path.join(AQUI, 'rv_muestreo_%d.log' % sem), 'w')
st = {}
def anota(k):
    st[k] = st.get(k, 0) + 1
t0 = time.time()
P9 = json.load(open("../dprima-grueso/perfiles_9.json"))
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
for o in rng.sample(P9, c9):
    n, K, sec = o["n"], o["K"], o["sec"]
    m, gi, bits = o["ej"]
    w = [1 + ((bits >> p) & 1) for p in range(m)]
    rect = completar_rectas(m, cat[m][gi])
    h = h_conteo(m, rect, w)
    masas = sorted((sum(w[p] for p in L) for L in rect), reverse=True)
    if masas[0] != K or sorted([v for v in masas[1:] if v >= 3], reverse=True) != sorted(sec, reverse=True):
        anota('9: perfil no coincide'); continue
    if n - 3 < 1:
        continue
    pisos = pila_fina(n, K, sec) if o["bp"] >= 0 else None
    met = 'fina'
    if pisos is None or not verificar_pila(pisos, h)[0]:
        Ls = lineas(m, cat[m][gi])
        G = GeoA(range(m), [set(x) for x in Ls], {p: w[p] for p in range(m)})
        try:
            met, pisos = resolver(n, K, sec, G)
        except Exception as e:
            met, pisos = 'excepcion', None
    if pisos is None:
        anota('9: sin pila (%s)' % met); out.write(json.dumps(dict(n=n, K=K, sec=sec, met=met)) + "\n"); continue
    r = verificar_pila(pisos, h)
    anota('9: %s %s' % (met, 'ok' if r[0] else 'RECHAZADA ' + r[1]))
P10 = pickle.load(open("perfiles_10.pkl", "rb"))
for n, K, sec in rng.sample(P10, c10):
    if time.time() - t0 > 160: break
    sec = list(sec)
    from perfiles import bprima
    h = h_formula(n, sec + [K])
    pisos = pila_fina(n, K, sec) if bprima(n, K, sec) >= 0 else None
    met = 'fina'
    if pisos is None or not verificar_pila(pisos, h)[0]:
        try:
            met, pisos = resolver(n, K, sec, None)
        except Exception as e:
            met, pisos = 'excepcion', None
    if pisos is None:
        anota('10: sin pila (%s)' % met); out.write(json.dumps(dict(n=n, K=K, sec=sec, met=met)) + "\n"); continue
    r = verificar_pila(pisos, h)
    anota('10: %s %s' % (met, 'ok' if r[0] else 'RECHAZADA ' + r[1]))
st['seg'] = round(time.time() - t0)
out.write(json.dumps(st, sort_keys=True) + "\n")
print(json.dumps(st, sort_keys=True))
