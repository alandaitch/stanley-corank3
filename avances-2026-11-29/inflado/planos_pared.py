"""Pared rapida en planos completos. Uso: python3 planos_pared.py q [q ...]"""
import sys
from base import RAIZ
from pared_rapida import correr
sys.path.insert(0, RAIZ + "/avances-2026-11-29/rayos")
import grandes as GR
for q in map(int, sys.argv[1:]):
    m, R = GR.plano_proyectivo(q); correr("PG(2,%d)" % q, m, R, 0)
    m, R = GR.plano_afin(q, 0); correr("AG(2,%d)" % q, m, R, 0)
