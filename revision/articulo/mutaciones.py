"""Mutaciones de control.py. Cada mutacion debe ser detectada por algun chequeo."""
import pathlib
import subprocess
import sys

base = pathlib.Path(__file__).with_name("control.py").read_text()
MUT = {
    "oferta + 1": ("u = [min(k, fp + p - i) for i in range(p + 1)]",
                   "u = [min(k, fp + p - i + 1) for i in range(p + 1)]"),
    "salida toma la fila mas larga": ("r = min(cand, key=lambda r: r[0])", "r = max(cand, key=lambda r: r[0])"),
    "nivel uno con una sola fila": ("for _ in range(2 if j == 1 else 1):", "for _ in range(1):"),
    "pieza (1, w-1) en vez de (w-1, 1)": ("new.append(piece)\n                    if i != last:\n                        new.append((\"u\", None, 1))",
                                          "if i != last:\n                        new.append((\"u\", None, 1))\n                    new.append(piece)"),
    "ultimo afectado tambien se parte": ("if i != last:", "if True:"),
    "piso con una sola parte permitida": ("assert len(new) >= 2", "new = [(\"u\", None, sum(x[2] for x in new))] if len(new) > 2 and s == k - 1 else new"),
}
for nombre, (a, b) in MUT.items():
    assert a in base, nombre
    src = base.replace(a, b)
    p = pathlib.Path(__file__).with_name("_mut.py")
    p.write_text(src)
    r = subprocess.run([sys.executable, str(p), "reales", "7", "60"], capture_output=True, text=True)
    det = r.returncode != 0
    ult = (r.stderr.strip().splitlines() or ["(sin error)"])[-1][:90]
    print("%-38s detectada: %s | %s" % (nombre, det, ult), flush=True)
    p.unlink()
