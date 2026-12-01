# Verificador independiente de los certificados por celdas (fase 2).
# Solo aritmética exacta (fractions). No usa z3 ni importa el constructor.
#
# Para cada certificado (espacio, orden, árbol):
#  1. Arma el espacio desde el catálogo: rectas largas más pares sueltos.
#     Controla que cada par de puntos esté en exactamente una recta.
#  2. Controla que el orden sea una permutación de los 10 puntos.
#  3. Recorre el árbol. Un nodo interno con forma h agrega "h·d >= 0" a la rama mayor
#     y "-h·d >= 0" a la rama menor. Toda d >= 0 cae en alguna hoja: las hojas cubren el cono.
#  4. En cada hoja controla que el tipo sea una pila (RESULTADO.md, sección 2):
#     centro en el conjunto actual; conjunto actual de rango 3; clases = partición del resto
#     por las rectas del centro; al menos dos clases; resto final colineal con al menos dos puntos.
#  5. Para cada etapa t >= 1 y cada corte (L', U'): el testigo (L, U) es un corte de la etapa t-1.
#     Formas en d: f = a(L) - a(L') y g = a(U) - a(U'), con a(X) = sum_k d_k |X ∩ {s_0..s_k}|.
#     Con los multiplicadores mu >= 0 del certificado (forma rala: pares índice, valor):
#     f - sum_j mu_j h_j tiene coeficientes >= 0.
#     Entonces f >= 0 en la hoja (d >= 0 y h_j·d >= 0). Lo mismo para g.
#     Por el Lema 4 de RESULTADO.md, el tipo es anidado en todo peso de la hoja.
# Además cruza la lista de certificados con las órbitas APLAZADO del verificador de dominancia.
#
# Uso: python3 verificar_conos.py catalogo_10.txt certificados.jsonl [aplazados.txt ...]
import json, sys
from fractions import Fraction
from itertools import combinations

N = 10


def cargar_espacios(nombre):
    espacios = []
    with open(nombre) as fh:
        for linea in fh:
            nums = [int(x) for x in linea.split()]
            largas = nums[2:]
            if nums[1] == 1 and largas[0] == 2 ** N - 1:
                continue  # recta única: rango 2
            espacios.append([frozenset(p for p in range(N) if H >> p & 1) for H in largas])
    return espacios


def completar(largas):
    rectas = list(largas)
    for x, y in combinations(range(N), 2):
        cuantas = sum(1 for R in largas if x in R and y in R)
        if cuantas > 1:
            raise ValueError('par en dos rectas')
        if cuantas == 0:
            rectas.append(frozenset((x, y)))
    for x, y in combinations(range(N), 2):
        if sum(1 for R in rectas if x in R and y in R) != 1:
            raise ValueError('no es espacio lineal')
    return rectas


def es_colineal(S, rectas):
    return len(S) >= 2 and any(S <= R for R in rectas)


def de_mascara(X):
    return frozenset(p for p in range(N) if X >> p & 1)


class Fallo(Exception):
    pass


def controlar_hoja(nodo, rectas, rango_de, camino):
    tipo = nodo['tipo']
    Q = frozenset(range(N))
    etapas = []
    for centro, clases in tipo:
        if centro not in Q:
            raise Fallo('centro fuera del conjunto')
        if len(Q) < 3 or es_colineal(Q, rectas):
            raise Fallo('etapa sin rango 3')
        resto = Q - {centro}
        cls = [de_mascara(c) for c in clases]
        if len(cls) < 2:
            raise Fallo('menos de dos clases')
        union = frozenset()
        for c in cls:
            if not c or (c & union) or not (c <= resto):
                raise Fallo('clases mal formadas')
            union |= c
        if union != resto:
            raise Fallo('las clases no cubren el resto')
        # partición por las rectas del centro
        for R in rectas:
            if centro in R:
                parte = R & resto
                if parte and parte not in cls:
                    raise Fallo('clase distinta de recta')
        cortes = []
        L = frozenset()
        for c in cls[:-1]:
            L = L | c
            cortes.append((L, resto - L))
        etapas.append(cortes)
        Q = resto
    if not es_colineal(Q, rectas):
        raise Fallo('resto final no colineal')

    def forma(A, B):
        # coeficiente k: |A ∩ prefijo_k| - |B ∩ prefijo_k|
        return [sum(1 for p in A if rango_de[p] <= k) - sum(1 for p in B if rango_de[p] <= k) for k in range(N)]

    testigos = nodo['testigos']
    mult = nodo['mult']
    if len(testigos) != len(etapas) - 1 or len(mult) != len(etapas) - 1:
        raise Fallo('largo de testigos')
    usadas = 0
    for t in range(1, len(etapas)):
        prev, cur = etapas[t - 1], etapas[t]
        if len(testigos[t - 1]) != len(cur) or len(mult[t - 1]) != len(cur):
            raise Fallo('testigos por corte')
        for i, (L2, U2) in enumerate(cur):
            k = testigos[t - 1][i]
            if not (0 <= k < len(prev)):
                raise Fallo('testigo fuera')
            L, U = prev[k]
            for f, mu_txt in ((forma(L, L2), mult[t - 1][i][0]), (forma(U, U2), mult[t - 1][i][1])):
                # forma rala: pares (índice del camino, valor)
                mu = [Fraction(0)] * len(camino)
                vistos = set()
                for j, x in mu_txt:
                    if not (isinstance(j, int) and 0 <= j < len(camino)) or j in vistos:
                        raise Fallo('índice de multiplicador')
                    vistos.add(j)
                    mu[j] = Fraction(x)
                if any(x < 0 for x in mu):
                    raise Fallo('multiplicador negativo')
                for c in range(N):
                    resto_c = f[c] - sum(mu[j] * camino[j][c] for j in range(len(camino)))
                    if resto_c < 0:
                        raise Fallo('Farkas no cierra')
                usadas += 1
    return usadas


def recorrer(nodo, rectas, rango_de, camino, cuenta):
    if 'tipo' in nodo:
        cuenta['hojas'] += 1
        cuenta['desigualdades'] += controlar_hoja(nodo, rectas, rango_de, camino)
        return
    h = [int(x) for x in nodo['h']]
    if len(h) != N or not any(h):
        raise Fallo('forma de corte mal')
    recorrer(nodo['mayor'], rectas, rango_de, camino + [h], cuenta)
    recorrer(nodo['menor'], rectas, rango_de, camino + [[-x for x in h]], cuenta)


def main():
    espacios = cargar_espacios(sys.argv[1])
    certificados = {}
    errores = 0
    hojas = 0
    desig = 0
    with open(sys.argv[2]) as fh:
        for linea in fh:
            if not linea.strip():
                continue
            c = json.loads(linea)
            idx, orden = c['espacio'], c['orden']
            clave = (idx, tuple(orden))
            try:
                if sorted(orden) != list(range(N)):
                    raise Fallo('orden no es permutación')
                rectas = completar(espacios[idx])
                rango_de = {p: i for i, p in enumerate(orden)}
                cuenta = {'hojas': 0, 'desigualdades': 0}
                recorrer(c['arbol'], rectas, rango_de, [], cuenta)
                certificados[clave] = cuenta
                hojas += cuenta['hojas']
                desig += cuenta['desigualdades']
            except (Fallo, ValueError, KeyError, TypeError) as e:
                errores += 1
                print('ERROR espacio %d orden %s: %s' % (idx, orden, e))
    print('certificados %d correctos %d hojas %d desigualdades %d errores %d'
          % (len(certificados) + errores, len(certificados), hojas, desig, errores))
    if len(sys.argv) > 3:
        aplazados = set()
        for nombre in sys.argv[3:]:
            with open(nombre) as fh:
                for linea in fh:
                    t = linea.split()
                    if t and t[0] == 'APLAZADO':
                        aplazados.add((int(t[2]), tuple(int(x) for x in t[4:4 + N])))
        sin = sorted(aplazados - set(certificados))
        print('aplazados %d con certificado correcto %d sin certificado %d'
              % (len(aplazados), len(aplazados) - len(sin), len(sin)))
        for s in sin[:20]:
            print('SIN CERTIFICADO', s)


if __name__ == '__main__':
    main()
