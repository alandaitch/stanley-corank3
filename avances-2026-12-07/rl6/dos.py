"""Dos cámaras residuales de RL6. Ningún humano revisó este texto."""
import itertools
import json
import os
from pathlib import Path
import signal
import sys

os.environ["COTA"] = "ultimo"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "avances-2026-12-05" / "recta-liviana"))
from barrer_liviano import cubrir_liviano


def resolver(patron):
    grupos = [[] for _ in sorted(set(patron))]
    for letra, arista in zip(patron, itertools.combinations(range(6), 2), strict=True):
        grupos[ord(letra) - ord("a")].append(arista)
    estado, construcciones, _ = cubrir_liviano(6, grupos, 0, "012345", 120, nombre=patron)
    if estado != "unsat":
        raise RuntimeError(estado)
    return construcciones


if __name__ == "__main__":
    signal.alarm(260)
    patrones = Path(sys.argv[1]).read_text().splitlines()
    assert patrones == ["abcdecdebeadbac", "abcdecdebeafbac"]
    salida = {patron: resolver(patron) for patron in patrones}
    Path(sys.argv[2]).write_text(json.dumps(salida, indent=2) + "\n")
