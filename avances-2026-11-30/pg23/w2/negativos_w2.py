"""
Pruebas negativas sembradas para verificar_w2.py y control_coordinador_w2.py (modos y, x, z, wx, wz).
Introduce corrupciones puntuales y verifica que AMBOS verificadores independientes rechacen todas.

Uso: python3 negativos_w2.py certificado_valido.jsonl
"""
import copy
import json
import os
import subprocess
import sys
import tempfile

DIR = os.path.dirname(os.path.abspath(__file__))
VER_A = os.path.join(DIR, 'verificar_w2.py')
VER_B = os.path.join(DIR, 'control_coordinador_w2.py')


def buscar_hoja(nodo, quiere_modo=None, quiere_ec=False):
    if 'h' in nodo:
        return buscar_hoja(nodo['mayor'], quiere_modo, quiere_ec) or buscar_hoja(nodo['menor'], quiere_modo, quiere_ec)
    if quiere_modo and nodo.get('modo') != quiere_modo:
        return None
    if quiere_ec:
        for campo in ('testigos', 'e0_tes', 'px_tes', 'py_tes', 'pz_tes', 'u_pz_tes', 'u_px_tes'):
            if campo not in nodo:
                continue
            v = nodo[campo]
            if campo == 'testigos':
                if any(-1 in fila for fila in v):
                    return nodo
            elif isinstance(v, list):
                if -1 in v:
                    return nodo
            elif v == -1:
                return nodo
        return None
    return nodo


def buscar_h(nodo):
    if 'h' in nodo:
        return nodo
    return None


def correr(cmd, ruta):
    p = subprocess.run(cmd + [ruta], capture_output=True, text=True)
    out = p.stdout + p.stderr
    return ('errores 0' in out) and (p.returncode == 0)


def main():
    regs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    base_y = next((r for r in regs if buscar_hoja(r['arbol'], 'y') is not None), None)
    base_x = next((r for r in regs if buscar_hoja(r['arbol'], 'x') is not None), None)
    base_wx = next((r for r in regs if buscar_hoja(r['arbol'], 'wx') is not None), None)
    base_wz = next((r for r in regs if buscar_hoja(r['arbol'], 'wz') is not None), None)
    base_w3 = base_wx or base_wz
    w3_modo = 'wx' if base_wx is not None else 'wz'
    base_g3 = next((r for r in regs if buscar_hoja(r['arbol'], 'g3') is not None), None)
    base_ec = next((r for r in regs if buscar_hoja(r['arbol'], None, True) is not None), None)
    assert base_y is not None

    casos = []
    def add(nombre, reg_base, mut):
        c = copy.deepcopy(reg_base)
        mut(c)
        casos.append((nombre, c))

    add('orden_sin_0_10', base_y, lambda r: r['orden'].__setitem__(0, 1))
    add('N_equivocado', base_y, lambda r: r.__setitem__('N', 12))
    if buscar_h(base_y['arbol']):
        add('h_largo_malo', base_y, lambda r: r['arbol']['h'].pop())
        add('h_alterado', base_y, lambda r: r['arbol']['h'].__setitem__(0, 999999))
    add('modo_invalido', base_y, lambda r: buscar_hoja(r['arbol'], 'y').__setitem__('modo', 'w'))
    add('B_ord_duplicado', base_y, lambda r: buscar_hoja(r['arbol'], 'y')['B_ord'].__setitem__(1, buscar_hoja(r['arbol'], 'y')['B_ord'][0]))
    add('A_ord_duplicado', base_y, lambda r: buscar_hoja(r['arbol'], 'y')['A_ord'].__setitem__(1, buscar_hoja(r['arbol'], 'y')['A_ord'][0]))
    add('px_tes_fuera_rango', base_y, lambda r: buscar_hoja(r['arbol'], 'y')['px_tes'].__setitem__(0, 5))
    add('pz_tes_cambiado', base_y, lambda r: buscar_hoja(r['arbol'], 'y')['pz_tes'].__setitem__(0, (buscar_hoja(r['arbol'], 'y')['pz_tes'][0] + 1) % 3))
    add('mult_negativo', base_y, lambda r: buscar_hoja(r['arbol'], 'y')['px_mult'].__setitem__(0, [[[0, '-1']], []]))
    add('etapa_faltante', base_y, lambda r: buscar_hoja(r['arbol'], 'y')['tipo'].pop())
    add('hoja_pendiente', base_y, lambda r: r.__setitem__('arbol', {'pendiente': True}))

    if base_x is not None:
        add('x_e0_tes_malo', base_x, lambda r: buscar_hoja(r['arbol'], 'x')['e0_tes'].__setitem__(0, 7))
        add('x_pz_tes_malo', base_x, lambda r: buscar_hoja(r['arbol'], 'x')['pz_tes'].__setitem__(0, 7))
        add('x_cambio_a_z', base_x, lambda r: buscar_hoja(r['arbol'], 'x').__setitem__('modo', 'z'))

    if base_w3 is not None:
        add('w3_u_fuera_rango', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo).__setitem__('u', 11))
        add('w3_u_cl_duplicado', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo)['u_cl'].__setitem__(1, buscar_hoja(r['arbol'], w3_modo)['u_cl'][0]))
        add('w3_u_pz_malo', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo).__setitem__('u_pz_tes', 7))
        add('w3_u_px_malo', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo).__setitem__('u_px_tes', 7))
        add('w3_py_malo', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo)['py_tes'].__setitem__(0, 7))
        add('w3_e0_malo', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo)['e0_tes'].__setitem__(0, 7))
        otro = 'wz' if w3_modo == 'wx' else 'wx'
        add('w3_cambio_wx_wz', base_w3, lambda r: buscar_hoja(r['arbol'], w3_modo).__setitem__('modo', otro))

    if base_g3 is not None:
        add('g3_eje_invalido', base_g3, lambda r: buscar_hoja(r['arbol'], 'g3')['etapas'][0].__setitem__(0, 'w'))
        add('g3_f1_malo', base_g3, lambda r: buscar_hoja(r['arbol'], 'g3')['f1_tes'].__setitem__(0, 7))
        add('g3_f2_malo', base_g3, lambda r: buscar_hoja(r['arbol'], 'g3')['f2_tes'].__setitem__(0, 7))
        def corromper_g3_fc(r):
            h = buscar_hoja(r['arbol'], 'g3')
            for i, fila in enumerate(h['fc_tes']):
                if fila:
                    fila[0] = 7
                    return
            h['fc_tes'][0] = [0]
        add('g3_fc_malo', base_g3, corromper_g3_fc)
        add('g3_etapa_faltante', base_g3, lambda r: buscar_hoja(r['arbol'], 'g3')['etapas'].pop())

    if base_ec is not None:
        def corromper_ec(r):
            h = buscar_hoja(r['arbol'], None, True)
            for c, mc in (('u_pz_tes', 'u_pz_mult'), ('u_px_tes', 'u_px_mult')):
                if c in h and h[c] == -1:
                    h[mc]['ec'][0][0] = [0] * len(h[mc]['ec'][0][0])
                    return
            for c, mc in (('e0_tes', 'e0_mult'), ('px_tes', 'px_mult'), ('py_tes', 'py_mult'), ('pz_tes', 'pz_mult')):
                if c in h and -1 in h[c]:
                    i = h[c].index(-1)
                    h[mc][i]['ec'][0][0] = [0] * len(h[mc][i]['ec'][0][0])
                    return
            for t, fila in enumerate(h['testigos']):
                if -1 in fila:
                    i = fila.index(-1)
                    h['mult'][t][i]['ec'][0][0] = [0] * len(h['mult'][t][i]['ec'][0][0])
                    return
        add('ec_lambda_nulo', base_ec, corromper_ec)

    fallas = 0
    with tempfile.TemporaryDirectory() as td:
        for nombre, reg in casos:
            p = os.path.join(td, f'{nombre}.jsonl')
            with open(p, 'w') as fh:
                fh.write(json.dumps(reg) + '\n')
            ok_a = correr(['python3', VER_A, '--arboles'], p)
            ok_b = correr(['python3', VER_B], p)
            if ok_a or ok_b:
                print(f'FALLA NEGATIVO {nombre}: verA={ok_a} verB={ok_b}')
                fallas += 1
            else:
                print(f'OK rechazado por ambos: {nombre}')
    print(f'negativos_w2 total {len(casos)} fallas {fallas}')
    sys.exit(1 if fallas else 0)


if __name__ == '__main__':
    main()
