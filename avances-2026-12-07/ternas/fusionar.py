"""Unir pilotos de una misma geometría y ampliar las opciones de fila.

Ningún humano revisó este texto. El dominio de cada prueba se reconstruye
desde cero al controlar el certificado con verificar_sec9.py.
"""
import gzip
import json
import sys
from pathlib import Path
import opciones as O

I = O.I
serial_previo = I.C.completar_serial


def serial(g, c, a):
    dato = serial_previo(g, c, a)
    if dato["familia"] == "P1":
        dato["opciones"] = O.opciones(dato["filas_en_muestra"])
        c["opciones"] = dato["opciones"]
    return dato


def fusionar(salida, segundos, archivos):
    assert not salida.exists()
    conjuntos = []
    for ruta in archivos:
        with gzip.open(ruta, "rt") as f:
            conjuntos.append(json.load(f))
    datos = conjuntos[0]
    unicas = {}
    camaras = set()
    for d in conjuntos:
        for nombre in ("tipo", "ci", "pos", "nfree", "orden", "restriccion", "extensible"):
            assert datos[nombre] == d[nombre]
        camaras.update(d["camaras_controladas"])
        for c in d["construcciones"]:
            if c["familia"] in ("G1", "P1"):
                c["opciones"] = O.opciones(c["filas_en_muestra"])
            unicas[I.C.clave(c)] = c
    datos["construcciones"] = list(unicas.values())
    datos["camaras_controladas"] = sorted(camaras)
    datos["estado"] = "fusion"
    with gzip.open(salida, "wt", compresslevel=2) as f:
        json.dump(datos, f)
    print("Fusión", len(camaras), len(unicas), flush=True)
    # Con tiempo cero se prepara una instantánea solo para verificación.
    if segundos > 0:
        I.C.completar_serial = serial
        I.generar(datos["ci"], salida, segundos)


if __name__ == "__main__":
    fusionar(Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3:])
