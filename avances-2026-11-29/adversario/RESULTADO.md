# Adversario contra A y A_L: resultado final

Fecha: 29 de noviembre de 2026. Cerrado a las 05:05 UTC por cambio de objetivo del coordinador.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-29/adversario`.

## 0. Resumen

- No apareció ninguna falla de `A_L` ni de `A`.
- Ninguna holgura llegó a 0. El paso del MILP no se activó.
- La cola de la Mac estuvo saturada. Corrieron 6 de 19 trabajos. El exhaustivo nunca arrancó.
- Ningún negativo quedó probado. Ninguna zona quedó cubierta por búsqueda completa del espacio de pesos.

## 1. Programas

| Programa | Función |
|---|---|
| `nucleo.py` | Geometrías, modelos de pesos y holgura. Usa `buscador.py` de casi-iguales. |
| `adv.py` | Ascenso de colinas sobre los pesos, por zona. |
| `exh.py` | Exhaustivo de pesos en {1..K} sobre geometrías de 10 puntos, módulo automorfismos. |
| `candidato.py` | Tubería para un caso sin pila: segundo programa, `h` por dos métodos, MILP `secz` y `puro`. |
| `resumen.py`, `rectas_min.py` | Tablas de esta nota. |
| `correr1.sh`, `correr2.sh`, `correr_exh.sh`, `correr_super.sh` | Lanzadores por la cola. |

Holgura fina con prefijos de largo `k`: cantidad de pares `(L, prefijo)` con pila.
`L` es la recta final. El prefijo fija los primeros `k` centros, fuera de `L`.
Largo 0 cuenta rectas finales con pila. `A_L` falla si y solo si la holgura de largo 0 es 0.
Cada prefijo se decide con el buscador completo y un plazo de 0,2 s.
Un plazo agotado cuenta como prefijo sin pila. Entonces la holgura es una cota inferior.
Toda holgura 0 dispara un reexamen sin plazo corto, en los modos L y A.

## 2. Primera tanda (02:30 a 04:50 UTC)

Objetivo: fracción de holgura con prefijos de largo 2 (largo 1 desde 12 puntos).

| Corrida | Arranques | Fracción mínima | h / máximo | Plazos | Mínimo sin plazos | Ceros |
|---|---:|---:|---:|---:|---:|---:|
| c10k3_L1_8 | 403 | 0.882 (azar, m=10) | 149 / 169 | 0 | 0.882 (azar, m=10) | 0 |
| c10k3_L2_1 | 10 | 0.621 (azar, m=10) | 872 / 1404 | 27 | 0.660 (azar, m=10) | 0 |
| c10k4_L2_2 | 2 | 0.614 (azar, m=10) | 939 / 1530 | 0 | 0.614 (azar, m=10) | 0 |
| e11k4_L2_4 | 6 | 0.541 (azar, m=11) | 914 / 1690 | 2 | 0.585 (azar, m=11) | 0 |
| escalas_L2_6 | 4 | 0.359 (pg4, m=10) | 304 / 846 | 0 | 0.359 (pg4, m=10) | 0 |
| familias_L2_7 | 3 | 0.559 (adv_p4_cat7.json#1, m=7) | 47 / 84 | 0 | 0.559 (adv_p4_cat7.json#1, m=7) | 0 |

Lectura de la tabla:

- "Fracción mínima" usa prefijos de largo 2. Cuenta los plazos agotados como fallas.
- La zona más dura fue `escalas`: 0,359 en una restricción de 10 puntos de PG(2,4).
- Pesos de esa instancia: `(76, 1, 1, 38, 93, 14, 156, 2, 11, 5)`.
- `c10k3_L1_8` usó prefijos de largo 1. Quedó en 0,88 tras 403 arranques. La corté a las 03:55 para liberar la cola.
- `c10k3_L2_1` y `familias_L2_7` también los corté antes de hora, por el mismo motivo.

Holgura real de `A_L` (rectas finales con pila), en los 428 arranques registrados (`registros/rectas_min_0455.txt`):

- En todos, cada recta de `N` sirve como resto final. La fracción de rectas es 1.
- En el mínimo de cada corrida, cada punto sirve como primer centro de una pila de `A`. Solo medí ese mínimo.
- La búsqueda de cada recta fue completa: plazo de 20 s, ningún plazo agotado.

Consecuencia: el ascenso de colinas con prefijos de largo 2 baja la holgura fina.
No acerca a una falla de `A_L`. Por eso la segunda tanda usa una clave lexicográfica que empieza por las rectas.

## 3. Lo que no corrió

Cancelé estos trabajos a las 05:05 UTC. Nunca salieron de la cola:

- Segunda tanda con clave lexicográfica (`correr2.sh`): rectas primero, prefijos de largo 1 después.
- Zona de pesos superconvexos `B^k` (`correr_super.sh`).
- Exhaustivo de pesos en {1,2,3} y {1,2,3,4} (`correr_exh.sh`, `exh.py`).

Prueba corta fuera de la cola: con pesos superconvexos en 11 puntos, 493 de 1970 prefijos de largo 2 agotaron 0,2 s.
Con prefijos de largo 1 y plazo de 1 s, los 258 prefijos tuvieron pila. Las 30 rectas tuvieron pila.

## 4. Holgura mínima por zona

| Zona | Estado | Holgura fina mínima | Rectas con pila en el mínimo |
|---|---|---|---|
| 10 puntos, pesos {1,2,3} | corrió | 0,621 (largo 2) | todas |
| 10 puntos, pesos {1,2,3,4} | corrió | 0,614 (largo 2) | todas |
| 11 puntos, pesos {1,2,3} | no corrió | - | - |
| 11 puntos, pesos {1,2,3,4} | corrió | 0,541 (largo 2) | todas |
| Planos con pesados y casi iguales | no corrió | - | - |
| Tres escalas | corrió | 0,359 (largo 2), restricción de PG(2,4) de 10 puntos | todas |
| Familias (R1, RESTO_FANO, PALOMAR, fallas de reglas) | corrió | 0,559 (largo 2) | todas |

Ninguna búsqueda del espacio de pesos fue completa. Cada decisión por instancia sí fue completa.
Ningún negativo existe. No hizo falta el segundo programa ni el MILP.

## 5. Veredicto

`A` y `A_L` siguen en pie en lo explorado. La evidencia nueva es chica por la cola saturada.
Observación firme: en los 428 arranques, toda recta de `N` sirve como resto final.
