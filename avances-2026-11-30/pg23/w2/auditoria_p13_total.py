#!/usr/bin/env python3
r"""
Control semántico de todos los árboles del Teorema P13-Stanley.
Auditoría hecha por una IA. Ningún humano revisó este código.

Reutiliza la lógica de auditoria_p13.py sin cambiarla: geometría propia, construcción de Gamma
desde las losas (Teorema 1' de R) y control de ideal, pureza y conteo por grado contra h.

Por cada árbol (una línea):
 - elige al azar, con semilla fija por (archivo, línea), hojas candidatas: una por modo presente
   y después hojas al azar; meta = max(3, modos presentes);
 - busca 1 vector de pesos enteros en la celda de la hoja (orden canónico + camino);
   a(11), a(12) al azar entre 1 y 4;
 - construye Gamma y lo controla;
 - sigue hasta HOJAS_OK hojas comprobadas o hasta MAX_FALLIDAS hojas sin pesos con n <= N_MAX.

Lectura sin json.loads del árbol entero: la línea se lee en bytes y se recorre con una expresión
regular sobre las marcas '{"h":[...],"mayor":', '{"modo":' y '"menor":'. El orden de las marcas
es el preorden del árbol. Solo las hojas elegidas se decodifican con json. El programa comprueba
por conteo que las claves aparecen en el orden supuesto; si no, informa el árbol y no lo saltea
en silencio.

Uso:
  python3 auditoria_p13_total.py [--log RUTA] [--max-lineas K] archivo1.jsonl archivo2.jsonl ...
"""
import json
import os
import random
import re
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import auditoria_p13 as A  # noqa: E402

HOJAS_OK = 3
MAX_FALLIDAS = 10
N_MAX = 140
PERCEPTRON_ITERS = 100000
PROGRESO_CADA = 200

PAT = re.compile(rb'\{\s*"h"\s*:\s*\[([^\]]*)\]\s*,\s*"mayor"\s*:|\{\s*"modo"\s*:\s*"([a-z0-9]+)"|"menor"\s*:')
PAT_CAB = re.compile(rb'^\{\s*"N"\s*:\s*11\s*,\s*"orden"\s*:\s*\[([0-9,\s]*)\]\s*,\s*"arbol"\s*:')
CANDS = None


class Formato(Exception):
    pass


def eventos(linea):
    """Itera (tipo, dato, inicio, fin): tipo 'h' (lista h), 'hoja' (modo) o 'menor'."""
    for m in PAT.finditer(linea):
        if m.group(1) is not None:
            yield 'h', m.group(1), m.start(), m.end()
        elif m.group(2) is not None:
            yield 'hoja', m.group(2).decode(), m.start(), m.end()
        else:
            yield 'menor', None, m.start(), m.end()


def controlar_formato(linea, n_int, n_hojas):
    if linea.count(b'"h"') != n_int or linea.count(b'"mayor"') != n_int or linea.count(b'"menor"') != n_int:
        raise Formato('claves h/mayor/menor fuera del orden supuesto')
    if linea.count(b'"modo"') != n_hojas:
        raise Formato('clave modo no es la primera de la hoja')
    if n_hojas != n_int + 1:
        raise Formato('hojas != internos + 1')


def pasada(linea, objetivos=None):
    """Pasada de preorden. Sin objetivos: cuenta hojas por modo. Con objetivos: devuelve
    {indice: (camino, inicio, fin_aprox)} para esas hojas."""
    pila = []      # elementos: [h_tuple, estado] estado 0 = mayor, 1 = menor
    idx = 0
    n_int = 0
    por_modo = {}
    encontradas = {}
    pendiente = None
    for tipo, dato, ini, fin in eventos(linea):
        if pendiente is not None:
            i0, cam, s0 = pendiente
            encontradas[i0] = (cam, s0, ini)
            pendiente = None
        if tipo == 'h':
            h = tuple(int(x) for x in dato.split(b','))
            if len(h) != 11:
                raise Formato('h de largo distinto de 11')
            pila.append([h, 0])
            n_int += 1
        elif tipo == 'hoja':
            if objetivos is None:
                por_modo.setdefault(dato, []).append(idx)
            elif idx in objetivos:
                cam = tuple(h if e == 0 else tuple(-x for x in h) for h, e in pila)
                pendiente = (idx, cam, ini)
            idx += 1
        else:
            while pila and pila[-1][1] == 1:
                pila.pop()
            if not pila:
                raise Formato('"menor" sin nodo abierto')
            pila[-1][1] = 1
    if pendiente is not None:
        i0, cam, s0 = pendiente
        encontradas[i0] = (cam, s0, len(linea))
    if any(e == 0 for _, e in pila):
        raise Formato('nodo sin rama menor')
    if objetivos is None:
        controlar_formato(linea, n_int, idx)
        return por_modo, idx
    return encontradas


def decodificar_hoja(linea, ini, fin):
    texto = linea[ini:fin].decode()
    obj, _ = json.JSONDecoder().raw_decode(texto)
    return obj


def candidatos_en_celda(camino):
    vivos = CANDS
    for h in camino:
        vivos = [c for c in vivos if A.dot(h, c) >= 0]
        if not vivos:
            break
    return vivos


def pesos_para_hoja(camino, orden, rng):
    vivos = candidatos_en_celda(camino)
    if vivos:
        lam = rng.choice(vivos)
        origen = 'chico'
    else:
        lam = A.interior_perceptron(camino, PERCEPTRON_ITERS)
        if lam is None:
            return None, 'sin_interior'
        s = sum(lam)
        lam_ok = None
        for objetivo in range(11, 4000):
            mu = [max(0, round(x * objetivo / s)) for x in lam]
            if mu[10] == 0:
                mu[10] = 1
            if A.en_celda(mu, camino):
                lam_ok = tuple(mu)
                break
        if lam_ok is None:
            lam_ok = tuple(lam)
        lam = lam_ok
        origen = 'respaldo'
    if not A.en_celda(lam, camino):
        return None, 'fuera_de_celda'
    a = A.pesos_de(lam, orden, rng.randint(1, 4), rng.randint(1, 4))
    if sum(a) > N_MAX:
        return None, 'n_grande'
    return a, origen


def auditar_arbol(linea, nombre, nl, log, tot):
    cab = PAT_CAB.match(linea)
    if not cab:
        raise Formato('cabecera N/orden/arbol no reconocida')
    orden = [int(x) for x in cab.group(1).split(b',')]
    if len(orden) != 11 or orden[:2] != [0, 10] or sorted(orden) != list(range(11)):
        raise Formato('orden inválido')
    rng = random.Random('%d:%s:%d' % (A.SEMILLA, nombre, nl))
    por_modo, n_hojas = pasada(linea)
    # prioridad: una hoja por modo presente, después hojas al azar distintas
    plan = []
    modos = sorted(por_modo)
    rng.shuffle(modos)
    for m in modos:
        plan.append(rng.choice(por_modo[m]))
    extra = rng.sample(range(n_hojas), min(n_hojas, 6 + MAX_FALLIDAS + 5))
    for i in extra:
        if i not in plan:
            plan.append(i)
    meta = max(HOJAS_OK, len(modos))
    plan = plan[:meta + MAX_FALLIDAS]
    datos = pasada(linea, set(plan))
    ok = fallidas = 0
    motivos = {}
    for i in plan:
        if ok >= meta or fallidas >= MAX_FALLIDAS:
            break
        camino, ini, fin = datos[i]
        hoja = decodificar_hoja(linea, ini, fin)
        try:
            etapas = A.etapas_de_hoja(hoja)
            A.validar_geometria(etapas)
        except A.Invalida as e:
            tot['fallas'] += 1
            log('FALLA geométrica archivo %s línea %d hoja %d modo %s: %s camino %s' % (
                nombre, nl, i, hoja.get('modo'), e, [list(h) for h in camino]))
            ok += 1
            tot['hojas'] += 1
            continue
        a, origen = pesos_para_hoja(list(camino), orden, rng)
        if a is None:
            fallidas += 1
            motivos[origen] = motivos.get(origen, 0) + 1
            continue
        G = A.construir_gamma(etapas, a)
        err = A.controlar_gamma(G, a)
        del G
        tot['hojas'] += 1
        tot['modo_' + hoja['modo']] = tot.get('modo_' + hoja['modo'], 0) + 1
        tot['respaldo'] += origen == 'respaldo'
        ok += 1
        if err:
            tot['fallas'] += 1
            log('FALLA archivo %s línea %d hoja %d modo %s pesos %s: %s camino %s' % (
                nombre, nl, i, hoja['modo'], a, err, [list(h) for h in camino]))
        else:
            tot['ok'] += 1
    tot['arboles'] += 1
    if ok:
        tot['con_control'] += 1
        if ok < meta:
            tot['incompletos'] += 1
    else:
        tot['sin_control'] += 1
        log('SIN CONTROL archivo %s línea %d orden %s hojas %d motivos %s' % (nombre, nl, orden, n_hojas, motivos))


def main():
    global CANDS
    args = sys.argv[1:]
    ruta_log = 'auditoria_p13_total.log'
    max_lineas = None
    archivos = []
    while args:
        x = args.pop(0)
        if x == '--log':
            ruta_log = args.pop(0)
        elif x == '--max-lineas':
            max_lineas = int(args.pop(0))
        else:
            archivos.append(x)
    fh_log = open(ruta_log, 'w')

    def log(s):
        fh_log.write(s + '\n')
        fh_log.flush()

    t0 = time.time()
    c0 = time.process_time()
    CANDS = A.candidatos_chicos(A.SUMA_P11_MAX)
    log('auditoria_p13_total: %d archivos, semilla %d, %d hojas por árbol, hasta %d fallidas, n <= %d' % (
        len(archivos), A.SEMILLA, HOJAS_OK, MAX_FALLIDAS, N_MAX))
    claves = ['arboles', 'con_control', 'incompletos', 'hojas', 'ok', 'fallas', 'sin_control',
              'respaldo', 'formato']
    total = dict.fromkeys(claves, 0)
    global_arboles = 0
    for ruta in archivos:
        nombre = os.path.basename(ruta)
        tot = dict.fromkeys(claves, 0)
        lmax = 0
        with open(ruta, 'rb') as fh:
            nl = 0
            while True:
                if max_lineas is not None and nl >= max_lineas:
                    break
                linea = fh.readline()
                if not linea:
                    break
                nl += 1
                lmax = max(lmax, len(linea))
                try:
                    auditar_arbol(linea, nombre, nl, log, tot)
                except (Formato, ValueError, KeyError) as e:
                    tot['formato'] += 1
                    tot['arboles'] += 1
                    tot['sin_control'] += 1
                    log('FORMATO archivo %s línea %d (%d bytes): %s %s' % (nombre, nl, len(linea), type(e).__name__, e))
                except MemoryError:
                    tot['formato'] += 1
                    tot['arboles'] += 1
                    tot['sin_control'] += 1
                    log('MEMORIA archivo %s línea %d (%d bytes)' % (nombre, nl, len(linea)))
                del linea
                global_arboles += 1
                if global_arboles % PROGRESO_CADA == 0:
                    log('PROGRESO arboles %d hojas %d fallas %d sin_control %d pared %.0f s CPU %.0f s' % (
                        global_arboles, total['hojas'] + tot['hojas'], total['fallas'] + tot['fallas'],
                        total['sin_control'] + tot['sin_control'], time.time() - t0, time.process_time() - c0))
        modos = ' '.join('%s %d' % (k, v) for k, v in sorted(tot.items()) if k.startswith('modo_'))
        log('ARCHIVO %s arboles %d con_control %d incompletos %d hojas %d ok %d fallas %d sin_control %d '
            'formato %d respaldo %d linea_max_bytes %d %s' % (
                nombre, tot['arboles'], tot['con_control'], tot['incompletos'], tot['hojas'], tot['ok'],
                tot['fallas'], tot['sin_control'], tot['formato'], tot['respaldo'], lmax, modos))
        for k in claves:
            total[k] += tot[k]
    log('CPU %.1f s pared %.1f s' % (time.process_time() - c0, time.time() - t0))
    log('TOTAL arboles %d con_control %d hojas %d fallas %d sin_control %d' % (
        total['arboles'], total['con_control'], total['hojas'], total['fallas'], total['sin_control']))
    fh_log.close()


if __name__ == '__main__':
    main()
