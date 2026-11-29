# Realizar vectores h con arreglos tropicales

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA (agente "realizar"). Ningún humano revisó este texto.
Las rutas son relativas a `avances-2026-11-29/realizar/`.
"Hallado" significa: un arreglo concreto, verificado por un segundo programa.

## 0. Tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| E1 | Los controles (uniformes, recta de 3 o 4 puntos más puntos genéricos) se realizan. | **probado** por cómputo (8 de 8, arreglos verificados) |
| E2 | El vector h del plano de Fano con pesos 1, `(1,3,6,10,8)`, es la función de Hilbert de un arreglo. | **probado** por cómputo (dos arreglos; uno con 7 rectas de peso 1) |
| E3 | Fano con pesos `(2,1^6)` y `(2,2,1^5)` se realiza. | **probado** por cómputo |
| E4 | Las 38 geometrías simples de 4 a 7 puntos, con pesos 1, se realizan. | **probado** por cómputo (38 de 38) |
| E5 | Muestra con pesos hasta 3: 21 casos de 4 a 6 puntos y 46 de 7 a 8 puntos. | **probado** por cómputo (67 de 67) |
| E6 | AG(2,3) con pesos 1 y el cuadrilátero completo con 6 vectores de pesos. | **probado** por cómputo (7 de 7, más 2 en modo de peso 1) |
| E7 | Extra: las 68 geometrías de 8 puntos, las 383 de 9 puntos y 300 de 10 puntos (muestra al azar de 5249), con pesos 1. | **probado** por cómputo (751 de 751) |
| E8 | Para n = 5 a 9: todo vector h de `(N,a)` con masa n es función de Hilbert de un arreglo. | **probado** por cómputo (todos los `(N,a)`: 7, 19, 51, 128 y 317 vectores distintos) |
| E9 | La clase de los arreglos es más grande que la de las matroides: realiza O-sucesiones puras que no son vectores h de matroides. | **probado** por cómputo (ejemplo: `(1,3,3,1)`) |
| E10 | Hay O-sucesiones puras `(1,3,…)` que ningún arreglo realiza. Candidatos: `(1,3,6,3)` y 6 vectores con n = 7. | **evidencia** (búsqueda sin éxito; `(1,3,6,3)`: exhaustiva en la grilla 5 × 5, 412 640 arreglos) |
| E11 | Todo vector h de corrango 3 es función de Hilbert de un arreglo. | **abierto**; evidencia a favor (1315 objetivos más 8 controles, 0 fallas) |
| E12 | Si E11 vale y vale el Teorema A sin posición general, Stanley vale en corrango 3. | **probado** (es una implicación directa) |
| E13 | Cada arreglo hallado certifica Stanley para su vector h sin usar el Teorema A: `verificar.py` controla pureza y Hilbert directamente. | **probado** por cómputo (1323 certificados) |

Ningún objetivo quedó sin hallar. No hubo obstrucción para vectores h de matroides.

## 1. Método

- `nucleo.py`. Calcula `h` por conteo de bases con actividad externa. Calcula `Γ_A` y su función de Hilbert.
  - Vértices candidatos: los ápices y los cortes aislados de cada par de rectas.
  - Corte de `L_c` y `L_{c'}` sobre los rayos `j ≠ k`: con `d = c − c'` y `l` el tercer índice, `t = d_j − d_l ≥ 0`, `u = d_l − d_k ≥ 0`, punto `c − t e_j`.
  - Dos rayos de igual dirección se superponen en un rayo que nace en un ápice. Luego todo vértice es candidato.
  - Un candidato que no es vértice da una etiqueta múltiplo de la de un vértice (Paso 1, que no usa posición general). El ideal no cambia.
  - `Γ_A` se cuenta por la escalera `H(a,b) = min { g_3 : g generador, g_1 ≤ a, g_2 ≤ b }`.
- `busqueda.py`. Primero enumeración exhaustiva en una grilla 4 × 4 (sólo en el lote de control y en los huecos). Después arranques al azar con ascenso de colinas y recocido leve.
  - Distancia: suma de `|hil_A(d) − h(d)|`. Un arreglo no artiniano vale 1000.
  - Movimientos: mover un ápice (±1, ±2); alinear un ápice sobre un rayo de otro; forzar una concurrencia (ápice = `v + t e_j`, `v` vértice de las otras rectas); unir pesos; partir pesos.
  - Apices repetidos se unen en una recta de peso suma: dan el mismo ideal.
  - Modo `FIJO=1`: exactamente n rectas distintas de peso 1, sin unir ni partir.
  - Reinicio tras 400 pasos sin mejora. Caja inicial `[0,6]^2`.
- `verificar.py`. Segundo programa, independiente de `nucleo.py`.
  - Toma todos los puntos enteros de una caja que contiene los vértices. Con ápices enteros, los vértices son enteros.
  - Arma `Γ_A` por fuerza bruta. Controla: finito, ideal de orden, puro, grado máximo `n − 3`, Hilbert igual a `h`.
- `control_h.py`. Controla `h` por actividad externa contra la suma de rango `T_N(1,y) = Σ_{r(A)=3} (y−1)^{|A|−3}`. 58 casos, 0 diferencias (Fano, AG(2,3), catálogos de 4 a 7 puntos, pesos al azar).
- Control contra `general_check` del coordinador: 254 arreglos al azar (con y sin posición general), funciones de Hilbert iguales en todos.

## 2. Tablas

Esfuerzo: arreglos evaluados por objetivo (exhaustiva más local). `m′` = cantidad de rectas distintas del arreglo hallado. "Ancho" = mayor rango de coordenadas de los ápices.

| Lote | Objetivos | Hallados | n | m′ | Evaluados (máx. por objetivo / total) | Ancho máx. |
|---|---|---|---|---|---|---|
| control (a) | 8 | 8 | 4–6 | 4–6 | 22 795 / 106 675 | 18 |
| Fano pesos 1 (b) | 1 | 1 | 7 | 6 | 48 / 48 | 15 |
| Fano pesos 1, modo FIJO (b) | 1 | 1 | 7 | 7 | 20 / 20 | 6 |
| Fano con pesos (c) | 2 | 2 | 8–9 | 7 | 135 / 142 | 20 |
| catálogo 4–7, pesos 1 (d) | 38 | 38 | 4–7 | 4–7 | 4 613 / 7 681 | 23 |
| pesos ≤ 3, 4–6 puntos (e) | 21 | 21 | 5–12 | 4–7 | 8 025 / 22 240 | 20 |
| pesos ≤ 3, 7–8 puntos (extra) | 46 | 46 | 9–13 | 6–11 | 10 809 / 62 781 | 29 |
| AG(2,3) y cuadrilátero (f) | 7 | 7 | 6–9 | 6–8 | 356 / 703 | 18 |
| modo FIJO: Fano, AG(2,3), cuadrilátero, no-Fano | 4 | 4 | 6–9 | 6–9 | 549 / 618 | 23 |
| catálogo 8, pesos 1 (extra) | 68 | 68 | 8 | 7–8 | 5 151 / 13 039 | 28 |
| catálogo 9, pesos 1 (extra) | 383 | 383 | 9 | 8–9 | 1 382 / 41 852 | 36 |
| catálogo 10, muestra de 300, pesos 1 (extra) | 300 | 300 | 10 | 9–10 | 1 677 / 25 248 | 37 |
| todos los h de `(N,a)` con n = 8 (todos los pesos) | 128 | 128 | 8 | 4–8 | 4 420 / 43 893 | 32 |
| todos los h de `(N,a)` con n = 9 (todos los pesos) | 317 | 317 | 9 | 4–9 | 28 630 / 184 358 | 36 |

Verificación con `verificar.py`: 1323 de 1323 arreglos correctos (`verificacion.log` a `verificacion4.log`).
De los 578 arreglos de los lotes sin el catálogo 10: 577 violan la posición general y 175 usan una recta de peso ≥ 2.
Sin el lote de control: 1315 objetivos, con algunas repeticiones entre lotes (Fano y el cuadrilátero aparecen dos veces).

Vectores h de los casos clave (por actividad externa):

| Objetivo | h |
|---|---|
| Fano, pesos 1 | (1, 3, 6, 10, 8) |
| Fano, (2,1^6) | (1, 3, 6, 10, 12, 8) |
| Fano, (2,2,1^5) | (1, 3, 6, 10, 14, 14, 8) |
| AG(2,3), pesos 1 | (1, 3, 6, 10, 15, 21, 16) |
| cuadrilátero, pesos 1 | (1, 3, 6, 6) |

El cuadrilátero con pesos 1 y `U_{3,5}` con pesos (2,1,1,1,1) tienen el mismo h. El arreglo no necesita la matroide.

## 3. Arreglos hallados para Fano

Formato: `(x, y, peso)`. Ápice `(x, y, 0)` en `R^3/R(1,1,1)`. Convención max.

**Fano, pesos 1, 6 rectas** (`fano.jsonl`): `(1,9,1) (3,3,1) (9,9,1) (−2,−1,1) (6,14,2) (1,6,1)`.
- La recta de peso 2 tiene ápice `(6,14)`. Ese ápice está sobre el rayo `ρ_3` de `(1,9)`: masa 3.
- Su rayo vertical `x = 6` corta otras tres rectas en `(6,6)`, `(6,7)`, `(6,9)`, `(6,11)`. Cada corte suma 2 + 1 = 3.
- El ápice `(1,6)` está sobre el rayo vertical de `(1,9)`. Los dos rayos se superponen bajo `(1,6)`: un "rayo doble".
- El rayo doble corta otras rectas en `(1,2)` y `(1,3)`: masa 3.
- Son 7 vértices de masa 3 con etiquetas distintas: los 7 generadores de grado 4.

**Fano, pesos 1, 7 rectas distintas** (`fijo.jsonl`): `(6,−1) (3,0) (5,−1) (6,2) (0,−3) (0,2) (6,3)`, todas de peso 1.
Numerá las rectas 0 a 6 en ese orden.
- Superposición 1: `(5,−1) = (6,−1) − e_1`. Las rectas 0 y 2 comparten el rayo horizontal `y = −1` hacia la izquierda.
- Superposición 2: `(6,2) = (6,3) − e_2`. Las rectas 3 y 6 comparten el rayo vertical `x = 6` hacia abajo.
- Vértices de masa 3 (rectas que pasan):
  - sobre el rayo doble `y = −1`: `(0,−1)` {0,2,5}, `(2,−1)` {0,2,4}, `(3,−1)` {0,1,2};
  - sobre el rayo doble `x = 6`: `(6,−1)` {0,3,6}, `(6,0)` {2,3,6};
  - concurrencias propias: `(5,2)` {1,3,4}, `(6,3)` {1,4,6}.
- El par {0,2} está en tres "bloques" y el par {3,6} en dos. La estructura de concurrencias no es un espacio lineal.
- Las aristas acotadas del rayo doble tienen masa 2. Cancelan, en el numerador, los vértices dobles de la misma masa.

**Lectura.** Un rayo doble actúa como una recta de peso 2 en una región. Así se fabrican muchos vértices de masa 3 sin pedir que cada par de rectas se corte una sola vez.
La obstrucción de posición general (Fano no tiene tipo universal) no se traslada: la función de Hilbert no ve la matroide.

Los demás arreglos están en los `.jsonl` (campo `arreglo`).

## 4. Qué clase de vectores realizan los arreglos (`espectro.py`)

Para n = 5, 6, 7 comparé tres conjuntos de vectores de longitud n − 2:
- `M_n`: vectores h de todos los `(N,a)` con masa n (N simple de rango 3 con 4 a n puntos, todos los pesos).
- `P_n`: todas las O-sucesiones puras `(1,3,…)` de grado de zócalo n − 3 en 3 variables.
- `A_n`: funciones de Hilbert de arreglos vistos en un muestreo (81 316, 127 947 y 232 832 arreglos).

`M_n` incluye vectores con `h_1 < 3`: salen de `N` con un coloop (todos los puntos menos uno en una recta). Por eso separo por `h_1`.

| n | `M_n` (total / con `h_1 = 3`) | `A_n` (total / con `h_1 = 3`) | `P_n` | `M_n ⊆ A_n` | `A_n ⊆ P_n` (con `h_1 = 3`) | `P_n` sin ver en `A_n` |
|---|---|---|---|---|---|---|
| 5 | 7 / 5 | 9 / 5 | 5 | sí | sí | ninguno |
| 6 | 19 / 15 | 25 / 19 | 20 | sí | sí | (1,3,6,3) |
| 7 | 51 / 44 | 72 / 62 | 68 | sí | sí | (1,3,4,3,2), (1,3,5,4,3), (1,3,6,5,2), (1,3,6,5,4), (1,3,6,9,4), (1,3,6,10,5) |

- Arreglos con `h_1 < 3` aparecen (por ejemplo `(1,1,1)`): son arreglos degenerados, con un vértice de masa n − 1. No cuentan para corrango 3.
- `A_n` con `h_1 = 3` contiene vectores que no son de matroides. Ejemplos: `(1,3,3,1)`, `(1,3,4,3)`, `(1,3,4,5)`, `(1,3,6,4)` en n = 6.
- Todos los vectores de `A_n` con `h_1 = 3` son O-sucesiones puras. Eso concuerda con el Teorema A (pureza sin posición general).
- Los vectores de `P_n` que no aparecieron no son vectores h de matroides. La búsqueda dirigida sobre ellos está en la sección 5.
- Para n = 8 y 9 no armé `P_n`. Busqué directamente cada vector de `M_n`: 128 y 317 vectores, todos hallados (`todosM8.log`, `todosM9.log`).

## 5. Huecos: búsqueda dirigida

Objetivos: los 7 vectores de `P_n` sin ver en `A_n`. Ninguno es vector h de una matroide.

| Hueco | n | Exhaustiva (grilla 4 × 4) | Local (evaluados) | Resultado |
|---|---|---|---|---|
| (1,3,6,3) | 6 | 41 614, completa | 64 450 | no hallado |
| (1,3,6,3) | 6 | grilla 5 × 5, pesos ≤ 3, completa: 412 640 | — | no hallado |
| (1,3,4,3,2) | 7 | 92 883, parcial | 97 520 | no hallado |
| (1,3,5,4,3) | 7 | 91 727, parcial | 79 337 | no hallado |
| (1,3,6,5,2) | 7 | 90 457, parcial | 77 866 | no hallado |
| (1,3,6,5,4) | 7 | 83 448, parcial | 62 589 | no hallado |
| (1,3,6,9,4) | 7 | 96 105, parcial | 62 919 | no hallado |
| (1,3,6,10,5) | 7 | 100 604, parcial | 56 225 | no hallado |

En la grilla 5 × 5 con n = 6 aparecen `(1,3,6,k)` para k = 4, …, 10, y nunca k = 3 (`huecos_exh5.log`).

**Lema parcial para `(1,3,6,3)`** (probado, condicional al Teorema A sin posición general):
1. El zócalo son 3 cúbicos que cubren los 6 cuadráticos. Cada cúbico cubre a lo sumo un cuadrado. Luego son `x_i^2 x_{σ(i)}` con `σ` un 3-ciclo.
2. Las etiquetas de las 3 regiones acotadas son `(3,2,1), (1,3,2), (2,1,3)` o las del ciclo inverso.
3. Cruzar una arista de masa `a` cambia la etiqueta en `a(e_k − e_i)`: las rectas de la arista comparten la dirección de rayo.
4. Las diferencias entre las tres etiquetas tienen las tres coordenadas no nulas. Luego dos regiones acotadas nunca comparten una arista.
5. Además: ningún vértice tiene masa ≥ 4, y los 7 generadores de grado 3 son `(3,0,0), (0,3,0), (0,0,3), (2,0,1), (1,2,0), (0,1,2), (1,1,1)` (o los del ciclo inverso).
No completé la prueba de imposibilidad.

## 5b. Lectura

- Ningún vector h de matroide de corrango 3 resistió la búsqueda. Casi todos aparecen en menos de mil arreglos evaluados.
- Para n ≤ 9 la evidencia es completa sobre los vectores h: todos los `(N,a)` con masa n, con todos los pesos.
- Fano con pesos 1 se realiza, aunque Fano no tiene realización en posición general. La función de Hilbert no ve la matroide: rayos dobles y rectas de peso 2 fabrican vértices de masa 3.
- La clase de los arreglos realiza también O-sucesiones puras que no son vectores h de matroides.
- La clase no parece ser "todas las O-sucesiones puras": 7 vectores no aparecieron. Ninguno es vector h de una matroide.
- No hallé una obstrucción para matroides. La reducción "Stanley en corrango 3 ⇐ realizabilidad tropical de h" queda abierta, con evidencia a favor.
- La reducción depende del Teorema A sin posición general (pureza de `Γ_A`). Los 1323 arreglos verificados son controles a favor de ese teorema.

## 6. Qué queda abierto

- E11: probar que todo vector h de corrango 3 es función de Hilbert de un arreglo. Las construcciones halladas usan rayos dobles y rectas de peso 2. Una construcción general por inducción (borrado-contracción) es el paso natural.
- El Teorema A sin posición general: el coordinador lo da por probado sólo en parte; `arreglos/RESULTADO.md` lo da por probado. Este trabajo controló pureza y finitud en los 1323 arreglos hallados. Casi todos violan la posición general (577 de los primeros 578).
- E10: decidir si `(1,3,6,3)` es realizable. Numerador: `(1−y)^3 · h(y) = 1 − 7y^3 + 6y^4 + 3y^5 − 3y^6`. Con el Teorema A: 3 regiones acotadas sin aristas comunes, ningún vértice de masa ≥ 4, al menos 7 vértices de masa 3.
- Hecho general (condicional al Teorema A): `h_{n−3}` es la cantidad de regiones acotadas. Ninguna otra celda tiene etiqueta de grado n.
- Las búsquedas usan grillas y cajas chicas. Un "no hallado" no excluye arreglos con coordenadas grandes.
- Caracterizar la clase `A`: está estrictamente entre los vectores h de matroides y las O-sucesiones puras (con `h_1 = 3`), si E10 vale.

## 7. Archivos

- `nucleo.py`: vector h por actividad externa; `Γ_A` y su función de Hilbert.
- `objetivos.py`: lotes de objetivos (Fano, AG(2,3), cuadrilátero, catálogos, pesos, huecos).
- `busqueda.py`: búsqueda exhaustiva y local. Uso: `python3 busqueda.py LOTE SEG SEMILLA SALIDA.jsonl [GRILLA]`.
- `verificar.py`: verificador independiente; también `tutte_h`.
- `control_h.py`: control de `h` (actividad externa contra suma de rango).
- `espectro.py`: comparación `M_n`, `A_n`, `P_n`.
- `huecos_exh.py`: exhaustiva para `(1,3,6,3)` en la grilla G × G.
- Resultados: `control.jsonl`, `fano.jsonl`, `fano_w.jsonl`, `catalogo.jsonl`, `pesos.jsonl`, `especiales.jsonl`, `fijo.jsonl`, `catalogo8.jsonl`, `catalogo9.jsonl`, `catalogo10.jsonl`, `todosM8.jsonl`, `todosM9.jsonl`, `pesos78.jsonl`, `huecosA.jsonl`, `huecosB.jsonl` (sin hallazgos).
- Registros: `*.log`, `verificacion.log`, `verificacion2.log`, `verificacion3.log`, `verificacion4.log`, `espectro5.log`, `espectro6.log`, `espectro7.log`, `huecos_exh5.log`, `huecosA.log`, `huecosA2.log`, `huecosB.log`.
