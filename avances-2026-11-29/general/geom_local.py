"""Agrega la carpeta de estrategia al camino de importacion."""
import os
import sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-28", "estrategia")))
