# Estrategia para el corrango tres ponderado

- `MAPA.md`: familias de método, alcance, obstrucciones y estado de las conjeturas A, B, C, S.
- `PROPUESTA.md`: conjeturas $A_L$ y $V_L$, evidencia, refutaciones de reglas y plan.
- `registros/`: salidas JSON de cada corrida. Los archivos `cola_*.txt` son mensajes de la cola.

## Programas

| Archivo | Qué hace |
|---|---|
| `geom.py` | Geometrías, grupos, vector $h$ por generadores y por borrado-contracción. |
| `pilas.py` | Pilas reales en un eje con reglas; construcción y verificación del ideal. |
| `milp.py` | Ideales puros por programación entera (HiGHS): libre, secciones puras y PVE (`buscar_pve`). |
| `pve_directo.py` | PVE sin programación entera: particiones y órdenes (segundo método). |
| `palomar.py` | Instancia racional de `PALOMAR_CONJETURA_C`. |
| `exp_reglas.py` | Exp. 1: reglas de pila en todas las geometrías chicas. |
| `exp_adversario.py` | Exp. 2: ascenso de colinas contra la Conjetura A. |
| `exp_muestras.py` | Exp. 3: reglas sobre muestras de 9 a 13 puntos. |
| `exp_pve.py` | Exp. 4: PVE para cada orden con recta final fija. |
| `exp_ordenes.py` | Exp. 5, 12 y 13: familias de órdenes (P, P2, R), real contra virtual. `SOLO_REAL=1` omite la PVE. |
| `exp_fano_resto.py`, `exp_fano_bandas.py` | Exp. 6: la obstrucción de `RESTO_FANO`. |
| `exp_palomar.py`, `exp_palomar_chico.py` | Exp. 7 y 8: la obstrucción de PALOMAR; contraejemplo de P. |
| `exp_refutar_p.py` | Exp. 9: intentos de refutar P al azar (corrida interrumpida al refutarse P). |
| `exp_un_pesado.py` | Exp. 10: un solo punto pesado fuera de la recta final. |
| `exp_adv_reglas.py` | Exp. 11 y 16: ascenso de colinas contra reglas reales y contra $A_L$. |
| `exp_p4_real.py` | Exp. 12: todas las reglas en las 39 instancias duras. |
| `exp_reducir_r.py` | Exp. 14: reduce los pesos de una falla de R. |
| `exp_v_fano.py` | Exp. 15: $V$ en la falla mínima de R. |
| `correr_*.sh` | Lanzadores de las corridas largas (se usaron con la cola de la Mac). |

Requisitos: Python 3.9 o posterior, NumPy y SciPy 1.9 o posterior.
Algunas corridas se interrumpieron para liberar la máquina. Sus registros quedaron vacíos o parciales.
