"""Motor incremental para c3a. Ningún humano revisó este texto.
Construye un solo contexto de búsqueda y activa las cámaras por hipótesis.
El cubrimiento de los archivos se comprueba por separado por cajas.
"""
import argparse
import gzip
import json
import random
import signal
import time
import sys
from pathlib import Path
import rapido as R

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c3a-rayos"))
from p1 import propuestas

C, U, CI, z3 = R.C, R.U, R.CI, R.z3


def generar(indice, ruta, tope):
    inicio = time.monotonic()
    signal.alarm(tope+25)
    C.os.environ["P1SEG"] = "2"
    g, posiciones, nfree = U.geo(indice, "c3a")
    k, largas, reps, ordenes = U.CRL.configuraciones("c3a")
    ordenes = ["".join(map(str, x)) for x in ordenes(reps[indice])]
    autos = U.automorfismos(g)
    v = {p: z3.Real(p) for p in g.points}
    rng = random.Random(15)
    solver = z3.SolverFor("QF_LRA")
    solver.set(timeout=int(C.os.getenv("C3A_TIMEOUT_MS", "12000")))
    solver.add(*(p >= 1 for p in v.values()))
    cons, claves, listas = [], set(), []
    previas = []
    if ruta.exists():
        with gzip.open(ruta, "rt") as entrada:
            anterior = json.load(entrada)
        previas = anterior["construcciones"]
        listas.extend(anterior["camaras_controladas"])

    def registrar(c, a, dato=None):
        if dato is None:
            dato = C.completar_serial(g, c, a)
        clave = C.clave(dato)
        if clave in claves:
            return
        claves.add(clave)
        cons.append(dato)
        falla = z3.Not(R.formula(g, c, v, a))
        solver.add(falla)

    def guardar(estado):
        datos = dict(tipo="c3a", ci=indice, k=k, largas=largas, pos=posiciones,
                     nfree=nfree, orden="libre", restriccion="cuarto", pesos_cero=True,
                     extensible=True, regla=[["sigma","primero"],["sigma","ultimo"]],
                     estado=estado, construcciones=cons, camaras_controladas=listas)
        tmp = ruta.with_suffix(".tmp")
        with gzip.open(tmp, "wt", compresslevel=2) as f:
            json.dump(datos, f)
        tmp.replace(ruta)

    def orbita(c, muestra):
        for phi in autos:
            d = U.imagen(c, phi)
            aa = {phi[p]: peso for p, peso in muestra.items()}
            registrar(d, aa)

    for dato in previas:
        c = C.medir.reconstruir(g, dato)
        registrar(c, c["muestra"], dato)
    if not previas:
        for c in C.semillas_previas(g, "c3a", indice):
            if "orden_completo" in c:
                c["regla_L"] = "todos"
            orbita(c, c["muestra"])
        guardar("semilla")

    def aviso(texto):
        print(indice, len(listas), "/", len(ordenes), len(cons), texto,
              round(time.monotonic()-inicio, 2), flush=True)

    aviso("inicio")
    prioridad = C.os.getenv("C3A_PRIORIDAD", "").split()
    if prioridad:
        ordenes.sort(key=lambda o: prioridad.index(o) if o in prioridad else len(prioridad))
    for orden in ordenes:
        if orden in listas:
            continue
        x = [v["r"+i] for i in orden]
        condiciones = [a >= b+1 for a,b in zip(x, x[1:])]
        condiciones.append(z3.Or([v[p] >= x[3] for p in g.L]))
        while time.monotonic()-inicio < tope:
            res = solver.check(*condiciones)
            if res == z3.unsat:
                listas.append(orden)
                aviso(orden)
                guardar("parcial")
                break
            if res == z3.unknown:
                aviso("tope "+orden)
                break
            a = CI.CU.entero(solver.model(), v, g.points)
            signal.alarm(max(1, int(inicio+tope+20-time.monotonic())))
            c = next((p for p in propuestas(g, a) if U.valida_num(a, *CI.etapas(g, p))), None)
            if c is None and indice in (147,148,149):
                import dos_filas
                import relevo
                c = dos_filas.propuesta(g, a)
                if c is None:
                    c = next(iter(relevo.propuestas(g, a, 1)), None)
            if c is None:
                c = C.g1_primero_L(g, a, rng, 1)
            if c is None:
                c = CI.p1_con_tope(g, a, 1)
            if c is None:
                resto = CI.con_tope(lambda: CI.candidatos(g, a, rng, 0.04), 4) or []
                candidatos = [p for p in resto if CI.extensible(p)]
                if not candidatos:
                    aviso("sin pila "+str(a))
                    break
                c = candidatos[0]
            assert CI.extensible(c) and U.valida_num(a, *CI.etapas(g, c))
            cantidad = len(cons)
            # Solo se necesitan los representantes efectivos de la cámara.
            # En las simetrías grandes agregar doce imágenes por punto
            # penaliza las búsquedas siguientes y la prueba independiente.
            if len(autos) <= 2:
                orbita(c, a)
            else:
                registrar(c, a)
            assert len(cons) > cantidad
            if len(cons) % 20 < min(2, len(autos)):
                aviso("en "+orden)
                guardar("parcial")
        if time.monotonic()-inicio >= tope:
            break
    estado = "unsat" if len(listas) == len(ordenes) else "parcial"
    guardar(estado)
    aviso(estado)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("indice", type=int)
    parser.add_argument("salida", type=Path)
    parser.add_argument("segundos", type=int)
    args = parser.parse_args()
    generar(args.indice, args.salida, args.segundos)
