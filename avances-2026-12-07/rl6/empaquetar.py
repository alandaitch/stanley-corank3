"""Guarda los certificados de RL6 con ternas. Ningún humano revisó este texto."""
import hashlib
import json
import lzma
from pathlib import Path
import signal
import sys


def guardar(destino, nombre, datos):
    paquete = lzma.compress(datos, preset=5)
    assert lzma.decompress(paquete) == datos
    (destino / (nombre + ".xz")).write_bytes(paquete)
    print(hashlib.sha256(datos).hexdigest(), "", nombre)
    print(hashlib.sha256(paquete).hexdigest(), "", nombre + ".xz")


if __name__ == "__main__":
    signal.alarm(90)
    origen, destino = map(Path, sys.argv[1:])
    pendientes = (origen / "colineales.pend").read_text().splitlines()
    assert len(set(pendientes)) == len(pendientes) == 1009
    grupos = {p: json.loads((origen / "nucleos" / (p + ".json")).read_text()) for p in sorted(pendientes)}
    assert all(grupos.values())
    print("construcciones", sum(map(len, grupos.values())))
    for p, cs in grupos.items():
        variables = sum("filas" in c for c in cs)
        if variables:
            print(p, "variables", variables, "de", len(cs))
    salida = json.dumps(grupos, sort_keys=True, separators=(",", ":")) + "\n"
    guardar(destino, "colineales.json", salida.encode())
    guardar(destino, "colineales.ok", (origen / "colineales.ok").read_bytes())
