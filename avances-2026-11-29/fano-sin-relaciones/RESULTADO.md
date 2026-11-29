# Fano con pesos sin relaciones aritméticas

Fecha: 29 de noviembre de 2026, 07:43 a 08:14 UTC. Autor: un sistema de IA. Ningún humano revisó este texto.
Las rutas son relativas a `avances-2026-11-29/fano-sin-relaciones/`.

## 0. Resumen

- Pregunta: ¿los hallazgos de `fano-generico` dependen de relaciones a_i = a_j + a_k?
- Objetivo 1, Fano (1,2,4,…,64), n = 127: **no hallado**. Mejor distancia 8.
- Objetivo 2, Fano con pesos sin relaciones: **no hallado**. Mejor distancia 8.
- Objetivo 3, no-Fano: **no corrido**. La condición era que saliera el 2.
- Control intermedio, Fano (1,3,5,…,13), n = 49, sin a_i = a_j + a_k: **no hallado**. Mejor distancia 6.
- Un "no hallado" no refuta nada. AR sigue **abierta**.

## 1. Vector del objetivo 2

- El vector sugerido (20,21,23,27,35,51,83) **no sirve**. No tiene a_i = a_j + a_k. Tiene 17 sumas de subconjuntos repetidas.
  - Ejemplo: 83 = 21 + 27 + 35.
- `elegir.py`: DFS sobre conjuntos crecientes con máximo ≤ 60. Exige sumas de subconjuntos distintas y ninguna a_i = a_j + a_k (j = k incluido).
- Elegido: **(1,4,6,24,44,52,60)**, n = 191. Es el de menor suma que halló el DFS en 40 s.
- `relaciones.py` lo confirma: 0 relaciones, 0 sumas repetidas.
- Asignación: pesos a los puntos 0..6 de `rapido.FANO` en el orden dado. Igual criterio que `fano-generico`.

## 2. Método

- `rapido.py`: copia de `fano-generico/rapido.py`. Evaluador de búsqueda (numpy, escalera).
- `busca.py`: copia de `fano-generico/busca.py` con cambios:
  - Partir una recta: parte igual al peso de otra recta (35 %), mitades (20 %), al azar (45 %).
  - Mover 1 a 3 unidades entre rectas (movimiento nuevo), además de pasar peso al azar.
  - Semillas: los dos arreglos hallados en `fano-generico`, re-escalados, con pesos asignados por rango.
  - Objetivo por `OBJ` (FANO o NOFANO). Parámetros `MMIN`, `MMAX`, `B`, `T`, `SIN`.
  - Distancia: L1 entre numeradores.
- `evaluador2.py`: segundo evaluador, independiente. Python puro, sin numpy.
  - Geometría propia: rayos como segmentos, cruces con fracciones exactas, extremos de solapes.
  - Hilbert por tabla c_min(a,b). Numerador por (1−y)^3.
  - K_N por la fórmula directa de la matroide. No usa `hvec_num`.
  - Control positivo: confirma los dos hallados de `fano-generico` (K_A = K_N).
  - Control negativo: rechaza el hallado de (1,…,7) contra no-Fano y un arreglo con d = 6.
- `verifica_gc.py`: `general_check` de `arreglos/control_coordinador2.py` contra K_N de `evaluador2.py`. Confirma los dos hallados previos; los dos son puros.
- `tabla.py`: tabla de corridas.

## 3. Tabla de esfuerzo

Procesos de un hilo, 3 a la vez, 170 s cada uno.

| objetivo | semillas | rectas | B | T / SIN | evaluaciones | mejor d |
|---|---|---|---|---|---|---|
| 1: (1,2,…,64), n = 127 | 41, 42, 43, 46, 47 | 8–9 a 8–12 | 20–70 | 1,5 / 800 | 2.396.520 | 8 |
| | 44 | 9–14 | 40 | 1,5 / 800 | 460.221 | 8 |
| | 45 | 8 | 60 | 2,5 / 3000 | 483.127 | 12 |
| 2: (1,4,6,24,44,52,60), n = 191 | 51, 52, 55, 57, 58, 59 | 8–9 a 8–12 | 15–80 | 1,5 / 800 | 1.730.226 | 8 |
| | 53, 54 | 8 y 8–9 | 60, 120 | 2,5 / 3000 | 587.062 | 12, 18 |
| control: (1,3,…,13), n = 49 | 61–66 | 8 a 8–12 | 10–25 | 1,5 / 800 | 4.386.435 | 6 (5 de 6 corridas) |

Totales: 3.339.868 evaluaciones (objetivo 1); 2.317.288 (objetivo 2); 4.386.435 (control). Detalle en `tabla.log`.
- Con T = 2,5 y SIN = 3000 la búsqueda empeora en los dos objetivos.

## 4. Mejores arreglos no hallados

Defecto K_A − K_N por masa (masa = n − exponente).

- Objetivo 1, semillas 41 y 42: rectas (1,2,2,2,8,16,32,64). Parte 4 = 2 + 2.
  - −1 en 114, 65, 35, 20; +1 en 97, 82, 52, 3. Las masas 97, 82 y 52 son rectas de Fano.
- Objetivo 1, semilla 43: rectas (1,1,2,3,8,16,32,64). Parte 4 = 1 + 3 y 2 = 1 + 1.
  - Pares vecinos: ±1 en 82/81, 66/65, 26/25, 10/9.
- Objetivo 2, semilla 52: rectas (1,4,6,10,14,44,52,60). Parte 24 = 10 + 14.
  - −1 en 116, 104, 76, 72; +1 en 112, 108, 80, 68.
- Objetivo 2, semilla 51: rectas (1,1,4,6,23,44,52,60). Parte 24 = 1 + 23.
- Impares, semilla 61: rectas (1,3,3,5,7,9,10,11). Parte 13 = 3 + 10.
  - −1 en 32, +2 en 25, −2 en 11, +1 en 4. Distancia 6.

## 5. Lectura

- El piso de las corridas sube con la masa. (1,…,7) y primos: d = 6. Aquí: d = 8 con n = 127 y n = 191.
- Con n = 49 (impares) el piso vuelve a d = 6, sin hallazgo.
- Los defectos d = 8 hallados tienen 4 términos de cada signo. Hipótesis no probada: con masas grandes hay más defectos de ese tipo, y el recocido queda atrapado en ellos.
- Los mejores arreglos parten un punto. Las partes no siempre son pesos de otros puntos (24 = 10 + 14).
- No hay evidencia a favor ni en contra de que la conjetura dependa de relaciones entre pesos.
  - El esfuerzo por evaluación crece con n² y el espacio crece con B². Las corridas son cortas.
- Sugerencia: corridas largas (> 30 min) del objetivo 2; semillas con dos puntos partidos; más rectas (10 a 14) con B chico.

## 6. Estados

| # | Enunciado | Estado |
|---|---|---|
| T4 | Fano con (1,2,4,…,64) es la función de Hilbert de un arreglo de 8 a 14 rectas. | **abierto**; no hallado |
| T5 | Fano con (1,4,6,24,44,52,60) es la función de Hilbert de un arreglo de 8 a 12 rectas. | **abierto**; no hallado |
| T6 | Fano con (1,3,5,…,13) es la función de Hilbert de un arreglo de 8 a 12 rectas. | **abierto**; no hallado |
| — | No-Fano con los pesos del objetivo 2. | no corrido |

## 7. Archivos

- Programas: `relaciones.py`, `elegir.py`, `rapido.py`, `busca.py`, `evaluador2.py`, `verifica_gc.py`, `tabla.py`.
- Resultados: `o1.jsonl`, `o2.jsonl`, `impares.jsonl`; logs `o1_*.log`, `o2_*.log`, `imp_*.log`, `elegir.log`.
