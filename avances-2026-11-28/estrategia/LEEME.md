# Estrategia para el corrango tres ponderado

- `MAPA.md`: familias de método, alcance, obstrucciones y estado de las conjeturas A, B, C, S.
- `PROPUESTA.md`: conjetura propuesta, evidencia, intentos de refutación y plan.
- `registros/`: salidas JSON de cada corrida.

## Programas

| Archivo | Qué hace |
|---|---|
| `geom.py` | Geometrías, grupos, vector $h$ por generadores y por borrado-contracción. |
| `pilas.py` | Pilas reales en un eje con reglas; construcción y verificación del ideal. |
| `milp.py` | Ideales puros por programación entera: libre, secciones puras, pila virtual con espesores. |
| `pve_directo.py` | Pila virtual con espesores sin programación entera (segundo método). |
| `exp_reglas.py` | Experimento 1: reglas de pila en todas las geometrías chicas. |
| `exp_adversario.py` | Experimento 2: ascenso de colinas sobre pesos contra la Conjetura A. |
| `exp_muestras.py` | Experimento 3: reglas sobre muestras de 9 a 13 puntos. |
| `exp_pve.py` | Experimento 4: PVE para cada orden con recta final fija. |
| `exp_ordenes.py` | Experimento 5: familias de órdenes, real contra virtual. |
| `exp_fano_resto.py` | Experimento 6: la obstrucción de `RESTO_FANO`. |
| `exp_palomar.py` | Experimento 7: la obstrucción de `PALOMAR_CONJETURA_C`. |
| `palomar.py` | Construye la instancia racional de `PALOMAR_CONJETURA_C`. |

Requisitos: Python 3.9 o posterior, NumPy y SciPy 1.9 o posterior (HiGHS).
Las corridas largas se lanzaron con la cola de la Mac.
