# Punto 2 de la revisión (BANDAS §2, Lema F).
#  a) Identidad h_i(Q) = (i+1) + h_{i-1}(Q - e) para un punto bueno e (caso 2) y
#     h_i(Q) = i + 1 (caso 1), con conteo directo de subconjuntos.
#  b) Construcción explícita G_Q^0 = F ∪ (G' + e_z): G' sale de una búsqueda propia
#     (programación lineal entera) con el vector de (Q - e)*. Se verifica cierre,
#     pureza y vector contra el conteo directo de Q.
#  c) Contraste: con un punto malo, la misma identidad falla en general.
# Uso: python3 lema_f.py NESPACIOS NMAX SEMILLA NCONSTRUYE
import sys, time, random
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *

NESP = int(sys.argv[1]) if len(sys.argv) > 1 else 800
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 11
SEM = int(sys.argv[3]) if len(sys.argv) > 3 else 7
NCONS = int(sys.argv[4]) if len(sys.argv) > 4 else 150
rng = random.Random(SEM)
t0 = time.time()

cnt = Counter()
construidos = Counter()
contraste = Counter()
for it in range(NESP):
    n = rng.randint(3, NMAX)
    grandes = espacio_azar(n, rng)
    rectas = completa(n, grandes)
    pr = recta_de(rectas)
    if rango(range(n), pr) < 3:
        continue
    buenos = puntos_buenos(range(n), rectas)
    malos = [x for x in range(n) if x not in buenos]
    hQ = h_dual_directo(range(n), rectas)
    cnt['espacios'] += 1
    for e in buenos:
        resto = [x for x in range(n) if x != e]
        prr = recta_de(restringe(rectas, resto))
        colineal = rango(resto, prr) < 3
        if colineal:
            ok = hQ == [i + 1 for i in range(n - 2)]
            cnt['caso1_ok' if ok else 'caso1_FALLA'] += 1
            if not ok:
                print('  FALLA caso 1', n, grandes, e, hQ)
            continue
        hR = h_dual_directo(resto, rectas)
        pred = [(i + 1) + (hR[i - 1] if 1 <= i <= len(hR) else 0) for i in range(n - 2)]
        ok = (pred == hQ) and len(hR) == n - 3
        cnt['caso2_ok' if ok else 'caso2_FALLA'] += 1
        if not ok:
            print('  FALLA caso 2', n, grandes, e, hQ, hR)
        # b) construcción explícita
        if ok and construidos['intentos'] < NCONS:
            construidos['intentos'] += 1
            Gp = busca_ideal(n - 4, hR, tiempo=60)
            if not isinstance(Gp, set):
                construidos['G_prima_' + Gp] += 1
                continue
            okp, _ = verifica_ideal_unitario(Gp, n - 4, hR)
            assert okp
            GQ = set(cara(n)) | {(x, y, z + 1) for (x, y, z) in Gp}
            okq, info = verifica_ideal_unitario(GQ, n - 3, hQ)
            construidos['ok' if okq else 'FALLA'] += 1
            if not okq:
                print('  FALLA construcción', n, grandes, e, info)
            # las unidades están todas
            assert all(unidad(n, j) in GQ for j in range(n - 2))
    # c) contraste con un punto malo
    for e in malos[:1]:
        resto = [x for x in range(n) if x != e]
        prr = recta_de(restringe(rectas, resto))
        if rango(resto, prr) < 3:
            continue
        hR = h_dual_directo(resto, rectas)
        pred = [(i + 1) + (hR[i - 1] if 1 <= i <= len(hR) else 0) for i in range(n - 2)]
        contraste['coincide' if pred == hQ else 'difiere'] += 1
print('a) identidad:', dict(cnt))
print('b) construcciones:', dict(construidos))
print('c) contraste con puntos malos:', dict(contraste))
print('FIN %.0fs' % (time.time() - t0))
