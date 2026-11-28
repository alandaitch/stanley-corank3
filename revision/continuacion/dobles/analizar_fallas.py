"""Control 5: analiza los fallos de D' en geometrías auténticas.

Para cada fallo:
  - histograma real n_3..n_{J+2} de secundarias y colinealidad c;
  - J=7..10: pertenencia a alguna caja archivada (seis proyecciones);
  - todos: corre el buscador de anticipos del material (profundidad 2) y, si da cadenas,
    las verifica, construye el ideal con código propio y lo compara con h por conteo;
  - si el buscador no cobra, busca el perfil entre los ideales directos archivados.
Uso: python3 analizar_fallas.py BINARIO_ANTICIPADAS archivo1.jsonl [archivo2 ...]
"""
import sys, os, json, subprocess, collections
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *
from reverificar_certificados import h_histograma

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..', '..', '..', 'continuacion-ponderada', 'raiz')
CAJAS = {7: ['cajas_amplias_7.dat'], 8: ['cajas_cronologicas_8.dat'], 9: ['proyeccion_9.dat'],
         10: ['proyeccion_10_alta.dat', 'proyeccion_10_baja.dat']}


def cargar_cajas():
    out = collections.defaultdict(list)
    for J, fs in CAJAS.items():
        for f in fs:
            for ln in open(os.path.join(RAIZ, f)):
                v = ln.split()
                if not v or not v[0].isdigit():
                    continue
                v = list(map(int, v))
                if v[0] != J:
                    continue
                out[tuple(v[:5])].append(v[5:])
    return out


def proyecciones(J, ns):
    masses = list(range(3, J + 3))
    nd = dict(zip(masses, ns))
    vals = []
    for m in masses:
        vals.append(nd[m])
        vals.append(sum(nd[s] for s in masses if s <= m))
        vals.append(sum((s - 2) * nd[s] for s in masses if s <= m))
        vals.append(sum((comb(s, 2) - 1) * nd[s] for s in masses if s <= m))
        vals.append(sum(nd[s] for s in masses if s >= m))
        vals.append(sum((s - m + 1) * nd[s] for s in masses if s >= m))
    return vals


def en_caja(cajas, clave, vals):
    for b in cajas.get(clave, []):
        if all(b[2 * i] <= x <= b[2 * i + 1] for i, x in enumerate(vals)):
            return True
    return False


def directos():
    s = set()
    for J in (4, 5, 6):
        for ln in open(os.path.join(RAIZ, 'ideales_directos_bruto_%d.dat' % J)):
            rec = ln.split('|')[0].split()
            s.add(tuple(map(int, rec[1:])))
    return s


def main():
    binario = sys.argv[1]
    cajas = cargar_cajas()
    DIR = directos()
    est = collections.Counter()
    vistos = set()
    problemas = []
    for f in sys.argv[2:]:
        for ln in open(f):
            d = json.loads(ln)
            pts = d['pts']; D = set(d['D'])
            P3 = [frozenset(L) for L in d['lines']]
            # reconstruir rectas de dos puntos
            cub = set()
            for L in P3:
                for a in L:
                    for b in L:
                        if a < b:
                            cub.add((a, b))
            lines = P3 + [frozenset((a, b)) for i, a in enumerate(pts) for b in pts[i + 1:] if (a, b) not in cub]
            w = {p: (2 if p in D else 1) for p in pts}
            P = parametros(pts, lines, w)
            J, k, K = P['J'], P['k'], P['K']
            mass = lambda L: sum(w[p] for p in L)
            sec = [L for L in lines if L != P['A']]
            ns = [sum(1 for L in sec if mass(L) == m) for m in range(3, J + 3)]
            e = sum(1 for L in lines if not (L & D))
            c = int(any(D <= L for L in lines)) if len(D) == 3 else 0
            clave = (J, k, K, e, c, *ns)
            cl = d['clase']
            if (cl, clave) in vistos:
                est['repetido'] += 1
                continue
            vistos.add((cl, clave))
            est['perfil_' + cl] += 1
            if 7 <= J <= 10 and cl.startswith('residual'):
                ok = en_caja(cajas, (J, k, K, e, c), proyecciones(J, ns))
                est['caja_%s_J%d' % ('si' if ok else 'NO', J)] += 1
                if not ok:
                    problemas.append(('fuera de cajas', d['nombre'], clave))
            linea = 'f ' + ' '.join(map(str, clave)) + '\n'
            # el buscador del material omite e<=1 y (J=4,K<=7); lo ejecutamos con e ficticio sólo para obtener cadenas
            ef = max(e, 2)
            Kf = K
            linea2 = 'f ' + ' '.join(map(str, (J, k, K, ef, c, *ns))) + '\n'
            if J == 4 and K <= 7:
                est['anticipos_omitido_J4K7'] += 1
                r = None
            else:
                r = subprocess.run([binario, '/dev/stdin', '2', 'x'], input=linea2, capture_output=True, text=True).stdout
            if r and r.startswith('ok'):
                cadenas = [list(map(int, x.split())) for x in r.split('|')[1].split('/') if x.strip()]
                R = P['R']
                chk = chequear_cadenas(K, k, R, cadenas)
                if chk != 'ok':
                    problemas.append(('cadenas del material inválidas', clave, chk)); continue
                I = ideal_desde_cadenas(P['n'], k, cadenas)
                v = verificar_ideal(I, h_por_conteo(pts, lines, w))
                est['ideal_por_anticipos_' + v] += 1
                if v != 'ok':
                    problemas.append(('ideal inválido', clave, v))
            elif r is not None:
                est['anticipos_no_cobra_' + cl] += 1
                if cl.startswith('residual') and J <= 6:
                    if clave in DIR:
                        est['en_ideales_directos'] += 1
                    else:
                        problemas.append(('sin certificado directo', d['nombre'], clave))
    for a in sorted(est):
        print(a, est[a])
    print('PROBLEMAS', len(problemas))
    for p in problemas[:40]:
        print(' ', p)


if __name__ == '__main__':
    main()
