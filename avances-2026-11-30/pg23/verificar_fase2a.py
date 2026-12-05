#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificador independiente de la fase 2a sobre PG(2,3).

Modos:
  archivo     Verificá un par ck.txt y pk.fallas. Guardá un resumen JSON.
  juntar      Juntá los resúmenes de un N. Corré los controles extra. Escribí el log.
  autoprueba  Compará el programa con cuentas hechas a mano.

Ejemplos:
  python3 -I verificar_fase2a.py archivo --N 11 --k 0 --c c0.txt --p p0.fallas --salida r0.json
  python3 -I verificar_fase2a.py juntar --N 11 --datos W/f11 --parciales r*.json --log v.log
  python3 -I verificar_fase2a.py autoprueba

Reglas:
- El programa no lee el constructor. No usa su código.
- El programa usa solo la biblioteca estándar.
- Los controles usan aritmética exacta con enteros. No usan flotantes.
"""

import argparse
import itertools
import json
import os
import platform
import random
import sys
import time

# ======================================================================
# Marco matemático
# ======================================================================
#
# Geometría.
# Un punto es una terna no nula sobre GF(3).
# Su primera coordenada no nula vale 1.
# El orden lexicográfico numera los 13 puntos de 0 a 12.
# Una recta es {x : u·x ≡ 0 mod 3} para una terna normalizada u.
# N=13 usa el plano completo.
# N=12 quita el punto 12.
# N=11 quita los puntos 11 y 12.
# Una recta de la geometría es una restricción con al menos 2 puntos.
#
# Pesos.
# El orden s = (s_0, ..., s_{N-1}) pone primero el punto más pesado.
# La coordenada d_k vale a(s_k) − a(s_{k+1}).
# La coordenada d_{N-1} vale a(s_{N-1}).
# Un peso de ese orden da d ≥ 0.
# Un vector d ≥ 0 da un peso de ese orden: a(s_i) = Σ_{k ≥ i} d_k.
# El vector c(X) tiene c_k(X) = |X ∩ {s_0, ..., s_k}|.
# Vale a(X) = Σ_k d_k c_k(X).
# Prueba: el punto s_i aporta d_k en cada k ≥ i.
#
# Tipo de pila.
# Q empieza con todos los puntos.
# Cada etapa tiene un centro j y una lista de clases.
# El centro está en Q.
# Q no es colineal al empezar la etapa.
# Las clases son los conjuntos no vacíos (R ∩ Q) − {j} con R recta por j.
# Cada conjunto aparece una vez.
# Al terminar la etapa, Q pierde j.
# Al final, Q es colineal.
# Una etapa con clases C_1..C_d da los cortes (L_i, U_i) con i = 1..d−1.
# L_i es C_1 ∪ ... ∪ C_i.
# U_i es (Q − {j}) − L_i.
#
# Certificados.
# Fijá una etapa t ≥ 1 y un corte nuevo (L', U') de esa etapa.
# Los testigos son los r cortes (L_w, U_w) de la etapa t−1.
# La forma f_w es c(L_w) − c(L').
# La forma g_w es c(U_w) − c(U').
# Vale f_w(d) = a(L_w) − a(L').
# Vale g_w(d) = a(U_w) − a(U').
#
# Por qué alcanza un certificado D w.
# El certificado pide f_w ≥ 0 y g_w ≥ 0 en cada coeficiente.
# Con d ≥ 0 resulta f_w(d) ≥ 0 y g_w(d) ≥ 0.
# Entonces el testigo w sirve en todo peso del orden.
#
# Por qué alcanza un certificado C.
# Suponé un d ≥ 0 sin testigo útil.
# Entonces cada w cumple f_w(d) < 0 o g_w(d) < 0.
# Poné el bit w de σ en 1 si g_w(d) < 0.
# Poné el bit w de σ en 0 en el otro caso. Ahí vale f_w(d) < 0.
# Con ese σ vale φ_w(d) < 0 para todo w.
# El grupo λ_σ es ≥ 0 y tiene un término positivo λ_σ[w0].
# El término de w0 es negativo. Los otros términos son ≤ 0.
# Entonces Σ_w λ_σ[w] φ_w(d) < 0.
# Por linealidad, ese número es el valor en d de la forma Σ_w λ_σ[w] φ_w.
# Esa forma tiene coeficientes ≥ 0. Con d ≥ 0 su valor es ≥ 0.
# La contradicción prueba que algún testigo sirve en d.
#
# Conclusión.
# En todo peso del orden, cada corte nuevo tiene un testigo w.
# Ese testigo cumple a(L_w) ≥ a(L') y a(U_w) ≥ a(U').
# El enunciado llama anidado (ventana del Lema 4) a esa propiedad.
# Revisé cada paso del argumento. El argumento es correcto.
# Los pesos con empates dan coordenadas d_k = 0. El argumento los cubre.
# El formato pide r igual a la cantidad de cortes de la etapa t−1.
# El programa controla esa igualdad.
# El bit w de σ es (σ >> w) & 1. El testigo w = 0 usa el bit menos significativo.


# ======================================================================
# Geometría de PG(2,3)
# ======================================================================

def puntos_pg23():
    """Generá las 13 ternas normalizadas en orden lexicográfico."""
    puntos = []
    for x in itertools.product(range(3), repeat=3):
        if x == (0, 0, 0):
            continue
        primera = next(v for v in x if v != 0)
        if primera == 1:
            puntos.append(x)
    return puntos


PUNTOS = puntos_pg23()


def bits(x):
    """Contá los bits en 1 de una máscara."""
    return bin(x).count("1")


def rectas_del_plano():
    """Generá las 13 rectas del plano como máscaras."""
    rectas = []
    for u in PUNTOS:
        mascara = 0
        for i, x in enumerate(PUNTOS):
            if (u[0] * x[0] + u[1] * x[1] + u[2] * x[2]) % 3 == 0:
                mascara |= 1 << i
        rectas.append(mascara)
    return rectas


def controlar_plano(rectas):
    """Comprobá los axiomas del plano proyectivo de orden 3."""
    assert len(PUNTOS) == 13
    assert PUNTOS[0] == (0, 0, 1) and PUNTOS[4] == (1, 0, 0) and PUNTOS[12] == (1, 2, 2)
    assert len(set(rectas)) == 13
    assert all(bits(m) == 4 for m in rectas)
    for p in range(13):
        assert sum(1 for m in rectas if m >> p & 1) == 4
        for q in range(p + 1, 13):
            assert sum(1 for m in rectas if m >> p & 1 and m >> q & 1) == 1


class Geometria:
    """Guardá las rectas de la geometría con puntos 0..N−1."""

    def __init__(self, N):
        if N not in (11, 12, 13):
            raise ValueError("N debe valer 11, 12 o 13")
        self.N = N
        self.U = (1 << N) - 1
        completas = rectas_del_plano()
        controlar_plano(completas)
        # Conservá las restricciones con al menos 2 puntos.
        self.rectas = [m & self.U for m in completas if bits(m & self.U) >= 2]
        self.por_punto = [[m for m in self.rectas if m >> j & 1] for j in range(N)]

    def colineal(self, Q):
        """Decidí si Q cabe en una recta o tiene a lo sumo 2 puntos."""
        if bits(Q) <= 2:
            return True
        return any(Q & ~m == 0 for m in self.rectas)

    def clases(self, Q, j):
        """Devolvé los conjuntos no vacíos (R ∩ Q) − {j} para las rectas R por j."""
        resto = Q & ~(1 << j)
        return {m & resto for m in self.por_punto[j]} - {0}


# ======================================================================
# Lectura de líneas
# ======================================================================

class ErrorFormato(Exception):
    """Señalá una línea mal formada."""


def entero(tokens, i, que):
    """Leé el token i como entero."""
    if i >= len(tokens):
        raise ErrorFormato("faltan tokens en " + que)
    try:
        return int(tokens[i])
    except ValueError:
        raise ErrorFormato("token no entero en %s: %r" % (que, tokens[i][:20])) from None


def leer_orden(tokens, inicio, N):
    """Leé N enteros desde inicio. Comprobá que forman una permutación de 0..N−1."""
    if inicio + N > len(tokens):
        raise ErrorFormato("orden incompleto")
    orden = tuple(entero(tokens, inicio + i, "orden") for i in range(N))
    if sorted(orden) != list(range(N)):
        raise ErrorFormato("el orden no es una permutación de 0..%d" % (N - 1))
    return orden


def leer_etapas(tokens, N):
    """Leé el orden y las etapas de una línea con tipo.

    Devolvé (orden, etapas, i). El token i es la palabra 'cert'.
    """
    if not tokens or tokens[0] != "orden":
        raise ErrorFormato("la línea no empieza con 'orden'")
    orden = leer_orden(tokens, 1, N)
    i = N + 1
    if i >= len(tokens) or tokens[i] != "tipo":
        raise ErrorFormato("falta la palabra 'tipo'")
    K = entero(tokens, i + 1, "K")
    if not 1 <= K <= N:
        raise ErrorFormato("K fuera de rango: %d" % K)
    i += 2
    etapas = []
    for t in range(K):
        j = entero(tokens, i, "centro de la etapa %d" % t)
        d = entero(tokens, i + 1, "d de la etapa %d" % t)
        if not 1 <= d <= N:
            raise ErrorFormato("etapa %d: d fuera de rango: %d" % (t, d))
        clases = tuple(entero(tokens, i + 2 + q, "clase de la etapa %d" % t) for q in range(d))
        etapas.append((j, clases))
        i += 2 + d
    if i >= len(tokens) or tokens[i] != "cert":
        raise ErrorFormato("falta la palabra 'cert' después de %d etapas" % K)
    return orden, etapas, i


# ======================================================================
# Controles del tipo y de los certificados
# ======================================================================

def controlar_tipo(etapas, geo):
    """Comprobá las etapas de un tipo de pila.

    Devolvé (errores, cortes). cortes[t] lista los pares (L, U) de la etapa t.
    """
    cortes = []
    Q = geo.U
    for t, (j, clases) in enumerate(etapas):
        if not 0 <= j < geo.N or not Q >> j & 1:
            return ["etapa %d: el centro %d no está en Q" % (t, j)], None
        if geo.colineal(Q):
            return ["etapa %d: Q es colineal al empezar la etapa" % t], None
        if len(set(clases)) != len(clases):
            return ["etapa %d: hay una clase repetida" % t], None
        if set(clases) != geo.clases(Q, j):
            return ["etapa %d: las clases no son los conjuntos (R ∩ Q) − {j}" % t], None
        resto = Q & ~(1 << j)
        lista = []
        acumulado = 0
        for i in range(len(clases) - 1):
            acumulado |= clases[i]
            lista.append((acumulado, resto & ~acumulado))
        cortes.append(lista)
        Q = resto
    if not geo.colineal(Q):
        return ["Q no es colineal al final"], None
    return [], cortes


def vector_c(X, orden):
    """Calculá c_k(X) = |X ∩ {s_0, ..., s_k}| para k = 0..N−1."""
    acumulado = 0
    salida = []
    for x in orden:
        acumulado += (X >> x) & 1
        salida.append(acumulado)
    return salida


def controlar_C(F, G, lam, r, N):
    """Comprobá los 2^r grupos de un certificado C.

    Devolvé None si el certificado vale. Devolvé el motivo si falla.
    """
    for sigma in range(1 << r):
        grupo = lam[sigma * r:(sigma + 1) * r]
        if any(x < 0 for x in grupo):
            return "σ=%d: λ negativo %s" % (sigma, grupo)
        if not any(grupo):
            return "σ=%d: λ nulo" % sigma
        suma = [0] * N
        for w in range(r):
            peso = grupo[w]
            if peso:
                phi = G[w] if (sigma >> w) & 1 else F[w]
                for k in range(N):
                    suma[k] += peso * phi[k]
        menor = min(suma)
        if menor < 0:
            return "σ=%d: el coeficiente %d de Σ λ φ vale %d" % (sigma, suma.index(menor), menor)
    return None


def verificar_linea(texto, geo, cache=None):
    """Verificá una línea de ck.txt.

    Devolvé un diccionario con la clase de la línea, el orden, las cuentas y los errores.
    """
    N = geo.N
    tokens = texto.split()
    res = {"clase": "rara", "orden": None, "K": None, "sin": None, "errores": [],
           "esperados": 0, "D": 0, "D_ok": 0, "C": 0, "C_ok": 0}
    errores = res["errores"]
    try:
        if not tokens:
            raise ErrorFormato("línea vacía")
        if tokens[0] == "SIN":
            res["clase"] = "SIN"
            if len(tokens) < 2 or tokens[1] != "orden":
                raise ErrorFormato("línea SIN sin la palabra 'orden'")
            res["orden"] = leer_orden(tokens, 2, N)
            if len(tokens) != N + 5:
                raise ErrorFormato("línea SIN con %d tokens; se esperan %d" % (len(tokens), N + 5))
            if tokens[N + 2] not in ("exhaustiva", "cortada"):
                raise ErrorFormato("línea SIN sin 'exhaustiva' ni 'cortada'")
            if tokens[N + 3] != "nodos":
                raise ErrorFormato("línea SIN sin la palabra 'nodos'")
            if entero(tokens, N + 4, "nodos") < 0:
                raise ErrorFormato("línea SIN con nodos negativos")
            res["sin"] = tokens[N + 2]
            return res
        if tokens[0] != "orden":
            raise ErrorFormato("la línea no empieza con 'orden' ni con 'SIN'")
        res["clase"] = "tipo"
        res["orden"] = leer_orden(tokens, 1, N)
        orden, etapas, i = leer_etapas(tokens, N)
        K = len(etapas)
        res["K"] = K
        # Guardá el control del tipo. El tipo no depende del orden.
        clave = tuple(tokens[N + 1:i])
        guardado = cache.get(clave) if cache is not None else None
        if guardado is None:
            guardado = controlar_tipo(etapas, geo)
            if cache is not None:
                if len(cache) > 200000:
                    cache.clear()
                cache[clave] = guardado
        errores_tipo, cortes = guardado
        if errores_tipo:
            errores.extend(errores_tipo)
            return res
        i += 1
        res["esperados"] = sum(len(cortes[t]) for t in range(1, K))
        vectores = {}

        def c_de(X):
            v = vectores.get(X)
            if v is None:
                v = vector_c(X, orden)
                vectores[X] = v
            return v

        for t in range(1, K):
            testigos = cortes[t - 1]
            r_esp = len(testigos)
            CL = [c_de(L) for L, _ in testigos]
            CU = [c_de(U) for _, U in testigos]
            for n_corte, (L2, U2) in enumerate(cortes[t]):
                lugar = "etapa %d corte %d" % (t, n_corte)
                cL2 = c_de(L2)
                cU2 = c_de(U2)
                if i >= len(tokens):
                    raise ErrorFormato("faltan certificados desde " + lugar)
                marca = tokens[i]
                if marca == "D":
                    res["D"] += 1
                    w = entero(tokens, i + 1, "D w")
                    i += 2
                    if not 0 <= w < r_esp:
                        errores.append("%s: D %d fuera de rango (r=%d)" % (lugar, w, r_esp))
                        continue
                    f = [a - b for a, b in zip(CL[w], cL2)]
                    g = [a - b for a, b in zip(CU[w], cU2)]
                    if min(f) < 0 or min(g) < 0:
                        errores.append("%s: D %d falla: f_w=%s g_w=%s" % (lugar, w, f, g))
                    else:
                        res["D_ok"] += 1
                elif marca == "C":
                    res["C"] += 1
                    r = entero(tokens, i + 1, "C r")
                    i += 2
                    if r != r_esp:
                        raise ErrorFormato("%s: C trae r=%d y la etapa anterior tiene %d cortes"
                                           % (lugar, r, r_esp))
                    total = r << r
                    if i + total > len(tokens):
                        raise ErrorFormato("%s: faltan λ" % lugar)
                    lam = [entero(tokens, i + q, "λ") for q in range(total)]
                    i += total
                    F = [[a - b for a, b in zip(CL[w], cL2)] for w in range(r)]
                    G = [[a - b for a, b in zip(CU[w], cU2)] for w in range(r)]
                    falla = controlar_C(F, G, lam, r, N)
                    if falla:
                        errores.append("%s: C falla: %s" % (lugar, falla))
                    else:
                        res["C_ok"] += 1
                else:
                    raise ErrorFormato("%s: certificado desconocido %r" % (lugar, marca[:20]))
        if i != len(tokens):
            errores.append("sobran %d tokens después de los certificados" % (len(tokens) - i))
    except ErrorFormato as e:
        errores.append(str(e))
    return res


# ======================================================================
# Control (2): órdenes de ck.txt contra órdenes de pk.fallas
# ======================================================================

def comparar_ordenes(lista_c, lista_p, max_ejemplos=5):
    """Compará los órdenes de ck.txt con los de pk.fallas.

    Un orden None marca una línea sin orden legible.
    """
    def contar(lista):
        vistos = set()
        repetidos = []
        sin_orden = 0
        for o in lista:
            if o is None:
                sin_orden += 1
            elif o in vistos:
                repetidos.append(o)
            else:
                vistos.add(o)
        return vistos, repetidos, sin_orden

    vc, rc, sc = contar(lista_c)
    vp, rp, sp = contar(lista_p)
    solo_c = vc - vp
    solo_p = vp - vc

    def muestra(conjunto):
        return [" ".join(map(str, o)) for o in sorted(conjunto)[:max_ejemplos]]

    return {
        "ordenes_c": len(vc), "ordenes_p": len(vp),
        "repetidos_c": len(rc), "repetidos_p": len(rp),
        "sin_orden_c": sc, "sin_orden_p": sp,
        "solo_c": len(solo_c), "solo_p": len(solo_p),
        "ej_repetidos_c": muestra(set(rc)), "ej_repetidos_p": muestra(set(rp)),
        "ej_solo_c": muestra(solo_c), "ej_solo_p": muestra(solo_p),
        "igual": not (rc or rp or sc or sp or solo_c or solo_p),
    }


def orden_de_falla(texto, N):
    """Leé el orden de una línea de pk.fallas."""
    tokens = texto.split()
    if len(tokens) < 3 or tokens[0] != "N" or tokens[2] != "orden":
        raise ErrorFormato("encabezado inválido")
    if entero(tokens, 1, "N") != N:
        raise ErrorFormato("N distinto de %d" % N)
    return leer_orden(tokens, 3, N)


# ======================================================================
# Verificación de un par de archivos
# ======================================================================

CLAVES = ["lineas_c", "lineas_tipo", "lineas_tipo_ok", "lineas_sin", "sin_exhaustiva",
          "sin_cortada", "lineas_raras", "cert_esperados", "cert_ok", "cert_D", "cert_D_ok",
          "cert_C", "cert_C_ok", "errores", "lineas_con_error", "lineas_p", "errores_p"]


def verificar_lineas(lineas_c, lineas_p, N, max_ejemplos=25):
    """Verificá las líneas de ck.txt y compará sus órdenes con pk.fallas."""
    geo = Geometria(N)
    cuentas = dict.fromkeys(CLAVES, 0)
    histo_K = {}
    ejemplos = []
    lista_c = []
    cache = {}
    for nro, texto in enumerate(lineas_c, 1):
        cuentas["lineas_c"] += 1
        res = verificar_linea(texto, geo, cache)
        lista_c.append(res["orden"])
        if res["clase"] == "tipo":
            cuentas["lineas_tipo"] += 1
            clave_K = str(res["K"])
            histo_K[clave_K] = histo_K.get(clave_K, 0) + 1
            cuentas["cert_esperados"] += res["esperados"]
            cuentas["cert_D"] += res["D"]
            cuentas["cert_D_ok"] += res["D_ok"]
            cuentas["cert_C"] += res["C"]
            cuentas["cert_C_ok"] += res["C_ok"]
            cuentas["cert_ok"] += res["D_ok"] + res["C_ok"]
            if not res["errores"]:
                cuentas["lineas_tipo_ok"] += 1
        elif res["clase"] == "SIN":
            cuentas["lineas_sin"] += 1
            if res["sin"] == "exhaustiva":
                cuentas["sin_exhaustiva"] += 1
            elif res["sin"] == "cortada":
                cuentas["sin_cortada"] += 1
        else:
            cuentas["lineas_raras"] += 1
        if res["errores"]:
            cuentas["errores"] += len(res["errores"])
            cuentas["lineas_con_error"] += 1
            if len(ejemplos) < max_ejemplos:
                ejemplos.append("ck.txt línea %d: %s | %s"
                                % (nro, "; ".join(res["errores"][:3]), texto.strip()[:100]))
    lista_p = []
    for nro, texto in enumerate(lineas_p, 1):
        cuentas["lineas_p"] += 1
        try:
            lista_p.append(orden_de_falla(texto, N))
        except ErrorFormato as e:
            lista_p.append(None)
            cuentas["errores_p"] += 1
            if len(ejemplos) < max_ejemplos:
                ejemplos.append("pk.fallas línea %d: %s" % (nro, e))
    comp = comparar_ordenes(lista_c, lista_p)
    ok1 = (cuentas["lineas_con_error"] == 0 and cuentas["lineas_raras"] == 0
           and cuentas["cert_ok"] == cuentas["cert_esperados"])
    return {"N": N, "cuentas": cuentas, "histo_K": histo_K, "ejemplos": ejemplos,
            "comp": comp, "ok1": ok1, "ok2": comp["igual"]}


def modo_archivo(args):
    """Verificá un par de archivos. Guardá el resumen JSON."""
    t0 = time.time()
    with open(args.c, encoding="utf-8", errors="replace") as fc, \
            open(args.p, encoding="utf-8", errors="replace") as fp:
        res = verificar_lineas(fc, fp, args.N)
    res["k"] = args.k
    res["archivo_c"] = args.c
    res["archivo_p"] = args.p
    res["segundos"] = round(time.time() - t0, 1)
    temporal = args.salida + ".parcial"
    with open(temporal, "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)
    os.replace(temporal, args.salida)
    c = res["cuentas"]
    print("N=%d k=%d líneas=%d con_tipo=%d ok=%d SIN=%d cert_ok=%d/%d errores=%d control2=%s seg=%.1f"
          % (args.N, args.k, c["lineas_c"], c["lineas_tipo"], c["lineas_tipo_ok"], c["lineas_sin"],
             c["cert_ok"], c["cert_esperados"], c["errores"], res["ok2"], res["segundos"]))


# ======================================================================
# Herramientas independientes para las pruebas extra
# ======================================================================
# Estas funciones recalculan cortes y formas con conjuntos de Python.
# No usan vector_c ni controlar_tipo.

def estructura(tokens, N):
    """Ubicá los tokens de etapas y certificados de una línea con tipo correcta."""
    i = N + 1
    K = int(tokens[i + 1])
    i += 2
    etapas = []
    for _ in range(K):
        d = int(tokens[i + 1])
        etapas.append({"j": i, "clases": list(range(i + 2, i + 2 + d))})
        i += 2 + d
    i += 1
    certs = []
    for t in range(1, K):
        r = len(etapas[t - 1]["clases"]) - 1
        for n_corte in range(len(etapas[t]["clases"]) - 1):
            if tokens[i] == "D":
                certs.append({"t": t, "corte": n_corte, "tipo": "D", "pos": i, "r": r})
                i += 2
            else:
                certs.append({"t": t, "corte": n_corte, "tipo": "C", "pos": i, "r": r})
                i += 2 + r * (1 << r)
    return {"K": K, "etapas": etapas, "certs": certs}


def cortes_por_conjuntos(tokens, est, N):
    """Recalculá los cortes con conjuntos de Python."""
    Q = set(range(N))
    todos = []
    for e in est["etapas"]:
        j = int(tokens[e["j"]])
        clases = [{x for x in range(N) if int(tokens[p]) >> x & 1} for p in e["clases"]]
        resto = Q - {j}
        lista = []
        acumulado = set()
        for c in clases[:-1]:
            acumulado |= c
            lista.append((frozenset(acumulado), frozenset(resto - acumulado)))
        todos.append(lista)
        Q = resto
    return todos


def formas_por_conjuntos(cortes, orden, t, n_corte, N):
    """Recalculá f_w y g_w contando puntos en cada prefijo del orden."""
    prefijos = [set(orden[:k + 1]) for k in range(N)]
    L2, U2 = cortes[t][n_corte]
    F, G = [], []
    for L, U in cortes[t - 1]:
        F.append([len(L & p) - len(L2 & p) for p in prefijos])
        G.append([len(U & p) - len(U2 & p) for p in prefijos])
    return F, G


def comprobar_semantica(texto, N, rng, n_azar=20):
    """Evaluá la conclusión en pesos concretos.

    Usá los N rayos extremos de d ≥ 0 y n_azar vectores al azar.
    Calculá a(X) como suma de pesos de puntos.
    Devolvé (evaluaciones, fallas).
    """
    tokens = texto.split()
    est = estructura(tokens, N)
    orden = tuple(int(v) for v in tokens[1:N + 1])
    cortes = cortes_por_conjuntos(tokens, est, N)
    vectores_d = [[1 if k == q else 0 for k in range(N)] for q in range(N)]
    for _ in range(n_azar):
        vectores_d.append([rng.choice((0, 0, 0, 1, 1, 2, 3, 5, 8, 40)) for _ in range(N)])
    evaluaciones = fallas = 0
    for d in vectores_d:
        a = {}
        acumulado = 0
        for i in range(N - 1, -1, -1):
            acumulado += d[i]
            a[orden[i]] = acumulado
        for t in range(1, len(cortes)):
            for L2, U2 in cortes[t]:
                evaluaciones += 1
                aL2 = sum(a[x] for x in L2)
                aU2 = sum(a[x] for x in U2)
                if not any(sum(a[x] for x in L) >= aL2 and sum(a[x] for x in U) >= aU2
                           for L, U in cortes[t - 1]):
                    fallas += 1
    return evaluaciones, fallas


# ======================================================================
# Errores sembrados
# ======================================================================
# Cada mutación cambia una línea correcta.
# Cada mutación garantiza una línea incorrecta.
# El verificador debe detectar cada mutación.

def mutar_lambda_coeficiente(tokens, est, orden, N, rng):
    """Subí un λ hasta volver negativo un coeficiente de Σ λ φ."""
    cortes = cortes_por_conjuntos(tokens, est, N)
    certs = [c for c in est["certs"] if c["tipo"] == "C"]
    rng.shuffle(certs)
    for c in certs:
        F, G = formas_por_conjuntos(cortes, orden, c["t"], c["corte"], N)
        r = c["r"]
        base = c["pos"] + 2
        opciones = [(s, w, k) for s in range(1 << r) for w in range(r) for k in range(N)
                    if (G[w] if s >> w & 1 else F[w])[k] < 0]
        if not opciones:
            continue
        s, w, k = rng.choice(opciones)
        grupo = [int(tokens[base + s * r + q]) for q in range(r)]
        # El coeficiente k queda en resto + nuevo · φ_w[k] ≤ resto − nuevo < 0.
        resto = sum(grupo[q] * (G[q] if s >> q & 1 else F[q])[k] for q in range(r) if q != w)
        nuevo = 1 + max(0, resto)
        salida = list(tokens)
        salida[base + s * r + w] = str(nuevo)
        return salida, ("etapa %d corte %d, σ=%d w=%d: λ %s → %d"
                        % (c["t"], c["corte"], s, w, tokens[base + s * r + w], nuevo))
    return None


def mutar_lambda_nulo(tokens, est, orden, N, rng):
    """Anulá el único λ positivo de un grupo."""
    certs = [c for c in est["certs"] if c["tipo"] == "C"]
    rng.shuffle(certs)
    for c in certs:
        r = c["r"]
        base = c["pos"] + 2
        grupos = list(range(1 << r))
        rng.shuffle(grupos)
        for s in grupos:
            grupo = [int(tokens[base + s * r + q]) for q in range(r)]
            positivos = [q for q in range(r) if grupo[q] != 0]
            if len(positivos) == 1:
                salida = list(tokens)
                salida[base + s * r + positivos[0]] = "0"
                return salida, ("etapa %d corte %d, σ=%d w=%d: λ %d → 0"
                                % (c["t"], c["corte"], s, positivos[0], grupo[positivos[0]]))
    return None


def mutar_lambda_negativo(tokens, est, orden, N, rng):
    """Cambiá un λ por −1."""
    certs = [c for c in est["certs"] if c["tipo"] == "C"]
    if not certs:
        return None
    c = rng.choice(certs)
    r = c["r"]
    base = c["pos"] + 2
    s = rng.randrange(1 << r)
    w = rng.randrange(r)
    salida = list(tokens)
    salida[base + s * r + w] = "-1"
    return salida, ("etapa %d corte %d, σ=%d w=%d: λ %s → -1"
                    % (c["t"], c["corte"], s, w, tokens[base + s * r + w]))


def mutar_mascara(tokens, est, orden, N, rng):
    """Cambiá un bit de la máscara de una clase."""
    t = rng.randrange(len(est["etapas"]))
    p = rng.choice(est["etapas"][t]["clases"])
    x = rng.randrange(N)
    salida = list(tokens)
    salida[p] = str(int(tokens[p]) ^ (1 << x))
    return salida, "etapa %d: máscara %s → %s (bit %d)" % (t, tokens[p], salida[p], x)


def mutar_centro(tokens, est, orden, N, rng):
    """Cambiá el centro de una etapa por otro punto."""
    t = rng.randrange(len(est["etapas"]))
    p = est["etapas"][t]["j"]
    viejo = int(tokens[p])
    nuevo = rng.choice([x for x in range(N) if x != viejo])
    salida = list(tokens)
    salida[p] = str(nuevo)
    return salida, "etapa %d: centro %d → %d" % (t, viejo, nuevo)


def mutar_D(tokens, est, orden, N, rng):
    """Cambiá D w por un testigo que no domina."""
    cortes = cortes_por_conjuntos(tokens, est, N)
    certs = [c for c in est["certs"] if c["tipo"] == "D"]
    rng.shuffle(certs)
    for c in certs:
        F, G = formas_por_conjuntos(cortes, orden, c["t"], c["corte"], N)
        w = int(tokens[c["pos"] + 1])
        malos = [v for v in range(len(F)) if v != w and (min(F[v]) < 0 or min(G[v]) < 0)]
        if malos:
            v = rng.choice(malos)
            salida = list(tokens)
            salida[c["pos"] + 1] = str(v)
            return salida, "etapa %d corte %d: D %d → D %d" % (c["t"], c["corte"], w, v)
    return None


def mutar_D_fuera(tokens, est, orden, N, rng):
    """Cambiá D w por un índice fuera de rango."""
    certs = [c for c in est["certs"] if c["tipo"] == "D"]
    if not certs:
        return None
    c = rng.choice(certs)
    salida = list(tokens)
    salida[c["pos"] + 1] = str(c["r"])
    return salida, ("etapa %d corte %d: D %s → D %d"
                    % (c["t"], c["corte"], tokens[c["pos"] + 1], c["r"]))


def mutar_quitar(tokens, est, orden, N, rng):
    """Quitá el último certificado."""
    if not est["certs"]:
        return None
    c = est["certs"][-1]
    return tokens[:c["pos"]], "quité el certificado de la etapa %d corte %d" % (c["t"], c["corte"])


MUTACIONES = [
    ("λ cambiado: coeficiente negativo en Σ λ φ", mutar_lambda_coeficiente),
    ("λ cambiado: grupo nulo", mutar_lambda_nulo),
    ("λ cambiado: valor −1", mutar_lambda_negativo),
    ("máscara de una clase cambiada en un bit", mutar_mascara),
    ("centro de una etapa cambiado", mutar_centro),
    ("D w cambiado por un testigo que no domina", mutar_D),
    ("D w fuera de rango", mutar_D_fuera),
    ("último certificado quitado", mutar_quitar),
]


def pruebas_sembradas(N, ruta_c, ruta_p, semilla, casos=25):
    """Sembrá errores en líneas correctas. Contá cuántos detecta el verificador."""
    geo = Geometria(N)
    rng = random.Random(semilla)
    with open(ruta_c, encoding="utf-8", errors="replace") as fh:
        lineas_c = fh.read().splitlines()
    with open(ruta_p, encoding="utf-8", errors="replace") as fh:
        lineas_p = fh.read().splitlines()
    tipadas = [x for x, t in enumerate(lineas_c) if t.startswith("orden")]
    sin = [x for x, t in enumerate(lineas_c) if t.startswith("SIN")]
    rng.shuffle(tipadas)
    base = []
    probadas = 0
    for x in tipadas[:400]:
        probadas += 1
        if not verificar_linea(lineas_c[x], geo)["errores"]:
            base.append(x)
    informe = {"archivo": ruta_c, "semilla": semilla, "base_probadas": probadas,
               "base_aceptadas": len(base), "lineas": [], "e2e": []}
    # Probá cada mutación sobre líneas sueltas.
    for nombre, funcion in MUTACIONES:
        hechos = detectados = 0
        ejemplo = None
        perdidos = []
        for x in base:
            if hechos >= casos:
                break
            tokens = lineas_c[x].split()
            est = estructura(tokens, N)
            orden = tuple(int(v) for v in tokens[1:N + 1])
            m = funcion(tokens, est, orden, N, rng)
            if m is None:
                continue
            nuevos, desc = m
            res = verificar_linea(" ".join(nuevos), geo)
            hechos += 1
            if res["errores"]:
                detectados += 1
                if ejemplo is None:
                    ejemplo = "línea %d, %s ⇒ %s" % (x + 1, desc, res["errores"][0][:150])
            else:
                perdidos.append("línea %d, %s" % (x + 1, desc))
        informe["lineas"].append({"nombre": nombre, "hechos": hechos, "detectados": detectados,
                                  "ejemplo": ejemplo, "perdidos": perdidos[:5]})
    # Armá un archivo chico en memoria. Probá el camino completo.
    sub = sorted(base[:100] + rng.sample(sin, min(100, len(sin))))
    sub_c = [lineas_c[x] for x in sub]
    ordenes_sub = set()
    for texto in sub_c:
        tokens = texto.split()
        inicio = 2 if tokens[0] == "SIN" else 1
        ordenes_sub.add(tuple(int(v) for v in tokens[inicio:inicio + N]))
    sub_p = []
    for texto in lineas_p:
        try:
            if orden_de_falla(texto, N) in ordenes_sub:
                sub_p.append(texto)
        except ErrorFormato:
            pass
    r0 = verificar_lineas(sub_c, sub_p, N)
    informe["e2e_base"] = {"lineas_c": len(sub_c), "lineas_p": len(sub_p),
                           "ok1": r0["ok1"], "ok2": r0["ok2"]}
    tipadas_sub = [q for q, t in enumerate(sub_c) if t.startswith("orden")]
    for nombre, funcion in MUTACIONES:
        detectado = None
        desc = "sin línea apta"
        for q in rng.sample(tipadas_sub, len(tipadas_sub)):
            tokens = sub_c[q].split()
            m = funcion(tokens, estructura(tokens, N),
                        tuple(int(v) for v in tokens[1:N + 1]), N, rng)
            if m is None:
                continue
            copia = list(sub_c)
            copia[q] = " ".join(m[0])
            r = verificar_lineas(copia, sub_p, N)
            detectado = not r["ok1"]
            desc = m[1]
            break
        informe["e2e"].append({"nombre": nombre, "detectado": detectado, "desc": desc})
    # Probá el control (2) con órdenes repetidos, faltantes y ajenos.
    q = rng.randrange(len(sub_c))
    r = verificar_lineas(sub_c + [sub_c[q]], sub_p, N)
    informe["e2e"].append({"nombre": "orden repetido en ck.txt", "detectado": not r["ok2"],
                           "desc": "repetidos=%d" % r["comp"]["repetidos_c"]})
    q = rng.randrange(len(sub_c))
    r = verificar_lineas(sub_c[:q] + sub_c[q + 1:], sub_p, N)
    informe["e2e"].append({"nombre": "orden faltante en ck.txt", "detectado": not r["ok2"],
                           "desc": "solo en pk.fallas=%d" % r["comp"]["solo_p"]})
    # Elegí un orden ajeno: no aparece en ningún renglón de pk.fallas.
    todos_p = set()
    for texto in lineas_p:
        try:
            todos_p.add(orden_de_falla(texto, N))
        except ErrorFormato:
            pass
    sin_sub = [q for q, t in enumerate(sub_c) if t.startswith("SIN")]
    for _ in range(1000):
        if not sin_sub:
            break
        q = rng.choice(sin_sub)
        tokens = sub_c[q].split()
        a, b = rng.sample(range(2, 2 + N), 2)
        tokens[a], tokens[b] = tokens[b], tokens[a]
        if tuple(int(v) for v in tokens[2:2 + N]) in todos_p:
            continue
        copia = list(sub_c)
        copia[q] = " ".join(tokens)
        r = verificar_lineas(copia, sub_p, N)
        informe["e2e"].append({"nombre": "orden ajeno en una línea SIN", "detectado": not r["ok2"],
                               "desc": "solo en ck.txt=%d, solo en pk.fallas=%d"
                                       % (r["comp"]["solo_c"], r["comp"]["solo_p"])})
        break
    return informe


# ======================================================================
# Autoprueba con cuentas hechas a mano
# ======================================================================

EJEMPLO = ("orden 0 1 2 3 4 5 8 10 6 7 9 tipo 9 0 4 112 896 1024 14 2 4 272 1568 192 10 "
           "3 4 528 1344 160 2 1 3 576 288 1168 4 4 512 96 256 1152 6 4 512 32 128 1280 "
           "10 3 544 128 256 9 2 32 384 7 2 32 256 cert D 0 C 3 0 0 1 1 0 0 0 1 0 1 0 0 "
           "0 1 1 1 0 0 0 1 0 1 0 0 D 2 D 0 D 1 D 2 D 0 D 1 D 0 D 1 D 1 D 0 D 1 D 1 D 1 "
           "D 2 D 0 D 0")

# Formas de la etapa 1, corte 1, calculadas a mano.
F_MANO = [[0, 0, 0, 0, 0, 0, -1, -2, -1, -1, -2],
          [0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 1],
          [0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2]]
G_MANO = [[0, 0, 1, 1, 1, 1, 2, 3, 2, 2, 3],
          [0, 0, 1, 1, 1, 1, 1, 2, 1, 0, 0],
          [0, 0, 1, 1, 1, 1, 1, 1, 0, -1, -1]]


def autoprueba():
    """Compará el programa con cuentas hechas a mano. Devolvé la lista de fallas."""
    fallas = []
    geo = Geometria(11)
    # Rectas por el punto 0 con N=11: {0,4,5,6}, {0,1,2,3}, {0,7,8,9} y {0,10}.
    if set(geo.por_punto[0]) != {113, 15, 897, 1025}:
        fallas.append("rectas por el punto 0")
    if len(geo.rectas) != 13 or len(Geometria(12).rectas) != 13 or len(Geometria(13).rectas) != 13:
        fallas.append("cantidad de rectas")
    tokens = EJEMPLO.split()
    orden, etapas, _ = leer_etapas(tokens, 11)
    errores, cortes = controlar_tipo(etapas, geo)
    if errores:
        fallas.append("tipo del ejemplo: %s" % errores)
    else:
        L2, U2 = cortes[1][1]
        F = [[a - b for a, b in zip(vector_c(L, orden), vector_c(L2, orden))] for L, _ in cortes[0]]
        G = [[a - b for a, b in zip(vector_c(U, orden), vector_c(U2, orden))] for _, U in cortes[0]]
        if F != F_MANO or G != G_MANO:
            fallas.append("formas f y g del ejemplo")
        est = estructura(tokens, 11)
        F2, G2 = formas_por_conjuntos(cortes_por_conjuntos(tokens, est, 11), orden, 1, 1, 11)
        if F2 != F_MANO or G2 != G_MANO:
            fallas.append("formas por conjuntos del ejemplo")
    res = verificar_linea(EJEMPLO, geo)
    if res["errores"] or (res["D_ok"], res["C_ok"], res["esperados"]) != (17, 1, 18):
        fallas.append("verificación del ejemplo: %s" % res)
    # Errores calculados a mano. Cada uno debe fallar.
    malos = {
        "λ_0 = (0,1,0)": EJEMPLO.replace("C 3 0 0 1 ", "C 3 0 1 0 ", 1),
        "centro 2 → 3": EJEMPLO.replace(" 14 2 4 272", " 14 3 4 272", 1),
        "D 0 → D 2": EJEMPLO.replace("cert D 0", "cert D 2", 1),
        "máscara 112 → 113": EJEMPLO.replace("tipo 9 0 4 112", "tipo 9 0 4 113", 1),
    }
    for nombre, texto in malos.items():
        if texto == EJEMPLO or not verificar_linea(texto, geo)["errores"]:
            fallas.append("no detecta: " + nombre)
    return fallas


# ======================================================================
# Juntar resultados y escribir el log
# ======================================================================

def clave_orden(tokens, origen, N):
    """Devolvé el orden de una línea como bytes. Devolvé None si falta."""
    try:
        if origen == "p":
            inicio = 3
        elif tokens[0] == "SIN":
            inicio = 2
        else:
            inicio = 1
        orden = tokens[inicio:inicio + N]
        if len(orden) != N:
            return None
        return bytes(int(x) for x in orden)
    except (ValueError, IndexError):
        return None


def leer_resumen_constructor(ruta):
    """Leé la línea 'N n casos ...' de cubrir_k.out. Devolvé un diccionario o None."""
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding="utf-8", errors="replace") as fh:
        for texto in fh:
            tokens = texto.split()
            if len(tokens) >= 4 and tokens[0] == "N" and tokens[2] == "casos":
                return {tokens[q]: tokens[q + 1] for q in range(0, len(tokens) - 1, 2)}
    return None


def modo_juntar(args):
    """Juntá los resúmenes. Corré los controles extra. Escribí el log."""
    t0 = time.time()
    N = args.N
    rng = random.Random(args.semilla)
    parciales = {}
    for ruta in args.parciales:
        with open(ruta, encoding="utf-8") as fh:
            r = json.load(fh)
        if r.get("N") != N:
            raise SystemExit("el resumen %s no es de N=%d" % (ruta, N))
        parciales[r["k"]] = r
    ks = list(range(10))
    faltantes = [k for k in ks if k not in parciales]

    # Sumá las cuentas.
    total = dict.fromkeys(CLAVES, 0)
    histo_K = {}
    for k in sorted(parciales):
        for clave in CLAVES:
            total[clave] += parciales[k]["cuentas"][clave]
        for clave, valor in parciales[k]["histo_K"].items():
            histo_K[clave] = histo_K.get(clave, 0) + valor
    comp_total = {x: sum(parciales[k]["comp"][x] for k in parciales)
                  for x in ("ordenes_c", "ordenes_p", "repetidos_c", "repetidos_p",
                            "sin_orden_c", "sin_orden_p", "solo_c", "solo_p")}

    # Leé otra vez los órdenes de todos los archivos. Buscá repetidos entre archivos.
    # Tomá una muestra de líneas con tipo para el muestreo de pesos.
    union_c, union_p = set(), set()
    lineas_u_c = lineas_u_p = 0
    muestras = []
    for k in ks:
        ruta_c = os.path.join(args.datos, "c%d.txt" % k)
        ruta_p = os.path.join(args.datos, "p%d.fallas" % k)
        if not (os.path.exists(ruta_c) and os.path.exists(ruta_p)):
            continue
        reservorio = []
        vistas = 0
        with open(ruta_c, encoding="utf-8", errors="replace") as fh:
            for texto in fh:
                tokens = texto.split()
                if not tokens:
                    continue
                clave = clave_orden(tokens, "c", N)
                if clave is not None:
                    lineas_u_c += 1
                    union_c.add(clave)
                if tokens[0] == "orden":
                    vistas += 1
                    if len(reservorio) < args.muestra:
                        reservorio.append(texto)
                    else:
                        q = rng.randrange(vistas)
                        if q < args.muestra:
                            reservorio[q] = texto
        muestras.extend(reservorio)
        with open(ruta_p, encoding="utf-8", errors="replace") as fh:
            for texto in fh:
                tokens = texto.split()
                clave = clave_orden(tokens, "p", N) if tokens else None
                if clave is not None:
                    lineas_u_p += 1
                    union_p.add(clave)
    cruce = {"lineas_c": lineas_u_c, "distintos_c": len(union_c),
             "lineas_p": lineas_u_p, "distintos_p": len(union_p),
             "iguales": union_c == union_p}
    del union_c, union_p

    # Evaluá la conclusión en pesos concretos.
    geo = Geometria(N)
    sem_lineas = sem_eval = sem_fallas = sem_rechazadas = 0
    for texto in muestras:
        if verificar_linea(texto, geo)["errores"]:
            sem_rechazadas += 1
            continue
        e, f = comprobar_semantica(texto, N, rng)
        sem_lineas += 1
        sem_eval += e
        sem_fallas += f

    # Corré la autoprueba y los errores sembrados.
    fallas_auto = autoprueba()
    k_s = args.k_sembrado
    sembrado = pruebas_sembradas(N, os.path.join(args.datos, "c%d.txt" % k_s),
                                 os.path.join(args.datos, "p%d.fallas" % k_s), args.semilla)

    # Compará con el resumen del constructor.
    constructor = {}
    for k in ks:
        constructor[k] = leer_resumen_constructor(os.path.join(args.datos, "cubrir_%d.out" % k))

    # Decidí el veredicto.
    ok1 = all(parciales[k]["ok1"] for k in parciales) and not faltantes
    ok2 = all(parciales[k]["ok2"] for k in parciales) and not faltantes
    ok_cruce = (cruce["iguales"] and cruce["lineas_c"] == cruce["distintos_c"]
                and cruce["lineas_p"] == cruce["distintos_p"])
    ok_sem = sem_fallas == 0 and sem_rechazadas == 0 and sem_lineas > 0
    ok_semb = (sembrado["base_aceptadas"] == sembrado["base_probadas"]
               and all(m["hechos"] > 0 and m["detectados"] == m["hechos"] for m in sembrado["lineas"])
               and sembrado["e2e_base"]["ok1"] and sembrado["e2e_base"]["ok2"]
               and all(e["detectado"] for e in sembrado["e2e"]))
    ok_auto = not fallas_auto

    # Escribí el log.
    L = []
    L.append("Verificación independiente de la fase 2a. N=%d." % N)
    L.append("Fecha: %s." % time.strftime("%Y-%m-%d %H:%M:%S"))
    L.append("Programa: verificar_fase2a.py. Python %s. Solo biblioteca estándar."
             % platform.python_version())
    L.append("Aritmética: enteros exactos. Sin flotantes.")
    L.append("Datos: %s" % args.datos)
    L.append("Archivos: c0.txt..c9.txt y p0.fallas..p9.fallas.")
    L.append("El programa no leyó el constructor.")
    L.append("")
    L.append("QUÉ CONTROLA")
    L.append("- (1) Cada línea con tipo: orden, etapas, Q final colineal y un certificado correcto por corte.")
    L.append("- (2) Los órdenes de ck.txt son los órdenes de pk.fallas, sin repetidos.")
    L.append("- (3) Cuenta certificados correctos, cortes D, cortes C, errores y líneas SIN.")
    L.append("- Extra: autoprueba, órdenes entre archivos, resumen del constructor,")
    L.append("  muestreo de pesos y errores sembrados.")
    L.append("- El argumento matemático está en el comentario inicial del programa.")
    L.append("")
    L.append("RESULTADOS POR ARCHIVO")
    L.append("%2s %8s %8s %8s %8s %8s %10s %10s %9s %9s %7s %4s %4s %6s"
             % ("k", "líneas", "c/tipo", "tipo_ok", "SIN", "SIN_cort", "cert_ok", "esperados",
                "D", "C", "errores", "(1)", "(2)", "seg"))
    for k in ks:
        if k not in parciales:
            L.append("%2d  SIN RESULTADO" % k)
            continue
        c = parciales[k]["cuentas"]
        L.append("%2d %8d %8d %8d %8d %8d %10d %10d %9d %9d %7d %4s %4s %6.1f"
                 % (k, c["lineas_c"], c["lineas_tipo"], c["lineas_tipo_ok"], c["lineas_sin"],
                    c["sin_cortada"], c["cert_ok"], c["cert_esperados"], c["cert_D"], c["cert_C"],
                    c["errores"], "sí" if parciales[k]["ok1"] else "NO",
                    "sí" if parciales[k]["ok2"] else "NO", parciales[k]["segundos"]))
    L.append("")
    L.append("TOTALES")
    L.append("- Líneas de ck.txt: %d." % total["lineas_c"])
    L.append("- Líneas con tipo: %d. Correctas: %d. Con error: %d."
             % (total["lineas_tipo"], total["lineas_tipo_ok"], total["lineas_con_error"]))
    L.append("- Líneas SIN: %d. Exhaustivas: %d. Cortadas: %d."
             % (total["lineas_sin"], total["sin_exhaustiva"], total["sin_cortada"]))
    L.append("- Líneas sin formato reconocido: %d." % total["lineas_raras"])
    L.append("- Certificados esperados: %d. Certificados correctos: %d."
             % (total["cert_esperados"], total["cert_ok"]))
    L.append("- Cortes D: %d. Correctos: %d." % (total["cert_D"], total["cert_D_ok"]))
    L.append("- Cortes C: %d. Correctos: %d." % (total["cert_C"], total["cert_C_ok"]))
    L.append("- Errores: %d." % total["errores"])
    L.append("- Etapas por tipo (K: líneas): %s."
             % ", ".join("%s: %d" % (x, histo_K[x]) for x in sorted(histo_K, key=int)))
    L.append("")
    L.append("CONTROL (2)")
    L.append("- Líneas de pk.fallas: %d. Líneas ilegibles: %d." % (total["lineas_p"], total["errores_p"]))
    L.append("- Órdenes distintos en ck.txt: %d. En pk.fallas: %d."
             % (comp_total["ordenes_c"], comp_total["ordenes_p"]))
    L.append("- Repetidos en ck.txt: %d. Repetidos en pk.fallas: %d."
             % (comp_total["repetidos_c"], comp_total["repetidos_p"]))
    L.append("- Órdenes solo en ck.txt: %d. Órdenes solo en pk.fallas: %d."
             % (comp_total["solo_c"], comp_total["solo_p"]))
    L.append("- Líneas de ck.txt sin orden legible: %d." % comp_total["sin_orden_c"])
    L.append("- Control (2) por archivo: %s." % ("cumple en los 10" if ok2 else "FALLA"))
    for k in sorted(parciales):
        comp = parciales[k]["comp"]
        for x in ("ej_repetidos_c", "ej_repetidos_p", "ej_solo_c", "ej_solo_p"):
            for o in comp[x]:
                L.append("  k=%d %s: %s" % (k, x, o))
    L.append("")
    L.append("ÓRDENES ENTRE ARCHIVOS")
    L.append("- Unión de ck.txt: %d líneas, %d órdenes distintos."
             % (cruce["lineas_c"], cruce["distintos_c"]))
    L.append("- Unión de pk.fallas: %d líneas, %d órdenes distintos."
             % (cruce["lineas_p"], cruce["distintos_p"]))
    L.append("- Las dos uniones coinciden: %s." % ("sí" if cruce["iguales"] else "NO"))
    L.append("")
    L.append("RESUMEN DEL CONSTRUCTOR (cubrir_k.out)")
    L.append("- Compara casos, con_tipo y sin_tipo con las cuentas del verificador.")
    coinciden = 0
    for k in ks:
        r = constructor[k]
        if r is None or k not in parciales:
            L.append("  k=%d: sin resumen" % k)
            continue
        c = parciales[k]["cuentas"]
        par = (r.get("casos") == str(c["lineas_c"]) and r.get("con_tipo") == str(c["lineas_tipo"])
               and r.get("sin_tipo") == str(c["lineas_sin"]))
        coinciden += par
        L.append("  k=%d: casos %s, con_tipo %s, sin_tipo %s, cortadas %s. Coincide: %s."
                 % (k, r.get("casos"), r.get("con_tipo"), r.get("sin_tipo"), r.get("cortadas"),
                    "sí" if par else "NO"))
    L.append("- Archivos que coinciden: %d de 10." % coinciden)
    L.append("")
    L.append("MUESTREO DE PESOS")
    L.append("- Toma hasta %d líneas con tipo por archivo." % args.muestra)
    L.append("- Evalúa a(X) en los N rayos extremos de d ≥ 0 y en 20 vectores al azar.")
    L.append("- Busca un testigo con a(L_w) ≥ a(L') y a(U_w) ≥ a(U') para cada corte nuevo.")
    L.append("- Usa cortes recalculados con conjuntos. No usa vector_c.")
    L.append("- Líneas: %d. Rechazadas por el verificador: %d. Evaluaciones: %d. Fallas: %d."
             % (sem_lineas, sem_rechazadas, sem_eval, sem_fallas))
    L.append("")
    L.append("AUTOPRUEBA")
    L.append("- Compara rectas, formas f y g y cuatro errores calculados a mano.")
    L.append("- Resultado: %s." % ("correcta" if ok_auto else "FALLA: " + "; ".join(fallas_auto)))
    L.append("")
    L.append("ERRORES SEMBRADOS")
    L.append("- Archivo: %s. Semilla: %d." % (os.path.basename(sembrado["archivo"]), sembrado["semilla"]))
    L.append("- Líneas base sin cambios: %d aceptadas de %d."
             % (sembrado["base_aceptadas"], sembrado["base_probadas"]))
    L.append("- Cada mutación garantiza una línea incorrecta.")
    for m in sembrado["lineas"]:
        L.append("- %s: %d detectados de %d." % (m["nombre"], m["detectados"], m["hechos"]))
        if m["ejemplo"]:
            L.append("  Ejemplo: %s" % m["ejemplo"])
        for p in m["perdidos"]:
            L.append("  NO DETECTADO: %s" % p)
    b = sembrado["e2e_base"]
    L.append("- Camino completo en memoria: %d líneas de ck.txt y %d de pk.fallas."
             % (b["lineas_c"], b["lineas_p"]))
    L.append("  Base sin cambios: (1) %s, (2) %s." % ("cumple" if b["ok1"] else "FALLA",
                                                     "cumple" if b["ok2"] else "FALLA"))
    for e in sembrado["e2e"]:
        L.append("  %s: %s (%s)." % (e["nombre"], "detectado" if e["detectado"] else "NO DETECTADO",
                                     e["desc"]))
    L.append("")
    L.append("EJEMPLOS DE ERRORES EN LOS DATOS")
    hay = False
    for k in sorted(parciales):
        for x in parciales[k]["ejemplos"][:10]:
            L.append("  k=%d %s" % (k, x[:300]))
            hay = True
    if not hay:
        L.append("  Ninguno.")
    L.append("")
    L.append("VEREDICTO")
    L.append("- (1) Líneas con tipo: %s." % ("todas correctas" if ok1 else "HAY ERRORES O FALTAN ARCHIVOS"))
    L.append("- (2) Órdenes: %s." % ("cumple" if ok2 else "FALLA"))
    L.append("- Órdenes entre archivos: %s." % ("sin repetidos" if ok_cruce else "FALLA"))
    L.append("- Muestreo de pesos: %s." % ("sin fallas" if ok_sem else "FALLA"))
    L.append("- Autoprueba: %s." % ("correcta" if ok_auto else "FALLA"))
    L.append("- Errores sembrados: %s." % ("todos detectados" if ok_semb else "FALLA"))
    todo = ok1 and ok2 and ok_cruce and ok_sem and ok_auto and ok_semb
    L.append("- Resultado final N=%d: %s." % (N, "CORRECTO" if todo else "CON PROBLEMAS"))
    L.append("- Tiempo del paso juntar: %.1f s." % (time.time() - t0))
    texto = "\n".join(L) + "\n"
    temporal = args.log + ".parcial"
    with open(temporal, "w", encoding="utf-8") as fh:
        fh.write(texto)
    os.replace(temporal, args.log)
    print("N=%d: %s. Líneas con tipo %d, correctas %d. SIN %d. Certificados %d/%d. D %d. C %d. Errores %d."
          % (N, "CORRECTO" if todo else "CON PROBLEMAS", total["lineas_tipo"], total["lineas_tipo_ok"],
             total["lineas_sin"], total["cert_ok"], total["cert_esperados"], total["cert_D"],
             total["cert_C"], total["errores"]))
    return 0 if todo else 1


def main():
    ap = argparse.ArgumentParser(description="Verificador independiente de la fase 2a sobre PG(2,3).")
    sub = ap.add_subparsers(dest="modo", required=True)
    a = sub.add_parser("archivo", help="verificá un par ck.txt y pk.fallas")
    a.add_argument("--N", type=int, required=True)
    a.add_argument("--k", type=int, required=True)
    a.add_argument("--c", required=True)
    a.add_argument("--p", required=True)
    a.add_argument("--salida", required=True)
    j = sub.add_parser("juntar", help="juntá los resúmenes y escribí el log")
    j.add_argument("--N", type=int, required=True)
    j.add_argument("--datos", required=True)
    j.add_argument("--parciales", nargs="+", required=True)
    j.add_argument("--log", required=True)
    j.add_argument("--semilla", type=int, default=20261130)
    j.add_argument("--k-sembrado", type=int, default=0)
    j.add_argument("--muestra", type=int, default=30)
    sub.add_parser("autoprueba", help="compará con cuentas hechas a mano")
    args = ap.parse_args()
    if args.modo == "archivo":
        modo_archivo(args)
        return 0
    if args.modo == "juntar":
        return modo_juntar(args)
    fallas = autoprueba()
    print("autoprueba: %s" % ("correcta" if not fallas else "FALLA: " + "; ".join(fallas)))
    return 0 if not fallas else 1


if __name__ == "__main__":
    sys.exit(main())
