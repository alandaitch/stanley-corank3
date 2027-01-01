"""Por que fallan PC y F2 en las ternas sin certificado PC/F2 (cubre_catalogo_resto_*.json, diseno None).

Para cada terna y cada opcion (diseno PC con su L_0, o F2 con su asignacion i, j, k) clasifica la primera falla:
  'no aplica'      : (P2) o, en F2, sin lado fusionable o sin plan del bloque;
  'capacidad'      : algun H_s < 0 (o C_s < 0);
  'piso 1'         : hay demanda de cadenas pero H_1 < 2 (ninguna cadena cabe en el piso 1);
  'no cadena'      : demandas no estrictamente decrecientes (E_{i-1} <= E_i);
  'D y PLE fallan' : otras fallas de cadenas;
  'cola o union'   : hay cadenas, pero ninguna cola, orden o union cumple las ventanas.
Imprime, por terna, si todas sus opciones fallan antes de la cola (capacidad, piso 1 o no cadena)."""
import os, sys, json, pickle, itertools
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE, datos_fase_A, buscar_cadenas     # noqa: E402
from disenos import lineas_L0, nombre_diseno, conjunto_B, certificados          # noqa: E402
from fusion import datos_F2, plan_F2, perfil_C, cadenas_F2, certificados_F2     # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))


def motivo_cadenas(H1, nu, Hs):
    if min(Hs) < 0:
        return 'capacidad'
    if len(nu) > 1 and max(nu) > 0 and H1 < 2:
        return 'piso 1'
    if any(nu[i - 1] <= nu[i] for i in range(2, len(nu)) if nu[i] > 0):
        return 'no cadena'
    return 'D y PLE fallan'


if __name__ == '__main__':
    casos = []
    for f in ('cubre_catalogo_resto_4_8.json', 'cubre_catalogo_resto_9_10.json'):
        casos += [c for c in json.load(open(os.path.join(AQUI, f))) if c[3] is None]
    por_opcion, por_terna = Counter(), Counter()
    for m, ig, H, _, _ in casos:
        G = Geo(m, todas_las_rectas(m, C10[m][ig]))
        motivos = []
        for L0 in lineas_L0(G, H):
            B = conjunto_B(G, H, L0)
            fa = datos_fase_A(G, H, B)
            if fa is None:
                motivos.append('no aplica')
                continue
            ch, met = buscar_cadenas(fa, ple=True)
            if ch is None:
                Hs = fa['H'][1:] if fa['kA'] else [0]
                motivos.append(motivo_cadenas(Hs[0], fa['nu'], Hs))
            else:
                motivos.append('cola o union')
        for i, j, k in itertools.permutations(range(3)):
            d = datos_F2(G, H, i, j, k)
            if d is None:
                motivos.append('no aplica')
                continue
            plan = plan_F2(d)
            if plan is None or d['kA'] == 0:
                motivos.append('no aplica')
                continue
            C = perfil_C(d, plan)
            d['C'] = C
            ch, met = cadenas_F2(d, C, ple=True)
            if ch is None:
                motivos.append(motivo_cadenas(C[1], d['nu'], C[1:]))
            else:
                motivos.append('cola o union')
        por_opcion.update(motivos)
        antes = all(x in ('no aplica', 'capacidad', 'piso 1', 'no cadena') for x in motivos)
        por_terna['todas las opciones fallan antes de la cola' if antes else 'alguna opcion llega a la cola o a D'] += 1
        por_terna[('m', m)] += 1
    print('ternas sin PC ni F2:', len(casos))
    print('por opcion (diseno y L_0, o F2 y asignacion):')
    for k, v in sorted(por_opcion.items()):
        print('   ', k, v)
    print('por terna:')
    for k, v in sorted(por_terna.items(), key=str):
        print('   ', k, v)
