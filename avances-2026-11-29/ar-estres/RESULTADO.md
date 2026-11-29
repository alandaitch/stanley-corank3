# Prueba de estrés de la Conjetura AR

Fecha: 29 de noviembre de 2026, 06:53 a 07:23 UTC. Autor: un sistema de IA. Ningún humano revisó este texto.
Las rutas son relativas a `avances-2026-11-29/ar-estres/`.
"Hallado" significa: arreglo concreto, verificado por un segundo programa.

## 0. Resumen

- Objetivo: buscar arreglos tropicales con la función de Hilbert de Fano, no-Fano y AG(2,3) con pesos cada vez más genéricos.
- Hallados: 16 de 20 objetivos. Fallan: Fano con (1,…,7), Fano con primos, Fano y no-Fano con potencias de 2.
- La sospecha del coordinador recibe apoyo parcial. Fano falla antes que no-Fano: no-Fano aparece con (1,…,7) y con primos.
- Con potencias de 2 fallan los dos. No-Fano tampoco es realizable en posición general (sección 4). La falla no es propia de Fano.
- Ningún "no hallado" refuta AR. AR sigue **abierta**.

## 1. Método

- `rapido.py`: Hilbert de `Γ_A` con numpy (escalera por mínimos acumulados). Vector `h` por el numerador de `WEIGHTED_RESULTS.md`, sección 0.
- `control_rapido.py`: control de `rapido.py`. 296 arreglos al azar contra `realizar/nucleo.py` y `general_check`: 0 diferencias. 6 vectores `h` contra `nucleo.hvec` (actividad externa): iguales.
- `estres.py`: ascenso de colinas con recocido y reinicios. Unas 2.000 a 3.500 evaluaciones por segundo.
  - Movimientos: mover un ápice; deslizarlo por una dirección de rayo; ponerlo sobre un rayo de otro; forzar una concurrencia; transferir, intercambiar, unir y partir pesos.
  - Semillas: el arreglo de Fano de 7 rectas (`realizar/fijo.jsonl`) con pesos permutados; arreglos hallados antes (`hallados.jsonl`); mejores arreglos de corridas previas (`SEMILLAS`); arranques al azar.
  - Modo `FIJOPESOS=1`: 7 rectas (9 en AG) con los pesos del objetivo; sólo se mueven ápices y se permutan pesos. Fue el modo más eficaz.
  - Distancias: L1 de las funciones de Hilbert, o L1 de los numeradores (`DIST=num`), más fina con masas grandes.
  - Grilla: ápices enteros sin caja fija; saltos de hasta `B` = 10, 15, 25 o 40.
- `verificar_estres.py`: controla cada arreglo con `general_check` (coordinador) y el `h` de `nucleo.hvec` (autor). Así el Hilbert y el `h` salen de programas distintos de los de la búsqueda.
- `pg_lp.py`: realizabilidad en posición general por el criterio lineal C1, con todas las asignaciones de roles.
- `incidencias.py`: lista concurrencias y rayos superpuestos de un arreglo.
- `tabla.py`: arma la tabla desde los `r*.jsonl`.
- Pesos asignados a los puntos en el orden dado. Fano: rectas `{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}`. No-Fano: sin `{2,4,5}`.
- Agregué un objetivo extra, el más genérico: pesos (1,2,4,8,16,32,64). Todas sus sumas de subconjuntos son distintas.

## 2. Tabla

Esfuerzo: evaluaciones de Hilbert en todas las corridas. "Ancho" = mayor rango de coordenadas de los ápices. Procesos de un hilo, 3 a la vez.
La "mejor distancia" mezcla dos métricas: L1 de Hilbert (d = 1 en F1234567) y L1 de numeradores más 1 (d = 7 a 9 en los otros).

| objetivo | pesos | n | hallado | evaluaciones (total / hasta hallar) | corridas, segundos | rectas | ancho | archivo |
|---|---|---|---|---|---|---|---|---|
| F2221111 | 2,2,2,1,1,1,1 | 10 | sí | 4162 / 4162 | 1, 1 | 7 | 24 | r4c.jsonl |
| NF2221111 | 2,2,2,1,1,1,1 | 10 | sí | 1637 / 912 | 2, 1 | 7 | 16 | r1b.jsonl |
| F3211111 | 3,2,1,1,1,1,1 | 10 | sí | 208 / 208 | 1, 0 | 7 | 14 | r1a.jsonl |
| NF3211111 | 3,2,1,1,1,1,1 | 10 | sí | 529 / 529 | 1, 0 | 8 | 21 | r1b.jsonl |
| F2222222 | 2,2,2,2,2,2,2 | 14 | sí | 2 / 2 | 1, 0 | 7 | 12 | r1a.jsonl |
| NF2222222 | 2,2,2,2,2,2,2 | 14 | sí | 6 / 6 | 1, 0 | 7 | 13 | r1b.jsonl |
| F3221111 | 3,2,2,1,1,1,1 | 11 | sí | 1523 / 1523 | 1, 1 | 8 | 11 | r1a.jsonl |
| NF3221111 | 3,2,2,1,1,1,1 | 11 | sí | 1243 / 1243 | 1, 0 | 7 | 14 | r1b.jsonl |
| F1231231 | 1,2,3,1,2,3,1 | 13 | sí | 2144 / 2144 | 1, 1 | 7 | 22 | r1a.jsonl |
| NF1231231 | 1,2,3,1,2,3,1 | 13 | sí | 412 / 412 | 1, 0 | 8 | 17 | r1b.jsonl |
| F1234123 | 1,2,3,4,1,2,3 | 16 | sí | 61487 / 61487 | 2, 27 | 7 | 21 | r2a.jsonl |
| NF1234123 | 1,2,3,4,1,2,3 | 16 | sí | 62747 / 62747 | 2, 28 | 7 | 20 | r2a.jsonl |
| F1234567 | 1,2,3,4,5,6,7 | 28 | **no** (mejor distancia 1) | 3321734 / — | 8, 982 | — | — | — |
| NF1234567 | 1,2,3,4,5,6,7 | 28 | sí | 290777 / 290777 | 2, 104 | 7 | 31 | r2b.jsonl |
| F_primos | 2,3,5,7,11,13,17 | 58 | **no** (mejor distancia 7) | 2497685 / — | 7, 932 | — | — | — |
| NF_primos | 2,3,5,7,11,13,17 | 58 | sí | 412478 / 412478 | 3, 166 | 7 | 30 | r4c.jsonl |
| F_pot2 (extra) | 1,2,4,8,16,32,64 | 127 | **no** (mejor distancia 9) | 1330018 / — | 4, 630 | — | — | — |
| NF_pot2 (extra) | 1,2,4,8,16,32,64 | 127 | **no** (mejor distancia 9) | 1314971 / — | 4, 645 | — | — | — |
| AG_21 | 2,1^8 | 10 | sí | 787 / 787 | 1, 0 | 10 | 19 | r1c.jsonl |
| AG_123 | 1,2,3,1,2,3,1,2,3 | 18 | sí | 253017 / 253017 | 3, 111 | 9 | 25 | r3c.jsonl |

Verificación: 17 de 17 filas halladas correctas con `general_check` y `nucleo.hvec`; todas puras (`verificacion.log`). Son 16 objetivos distintos.
Arreglos: campo `arreglo` de cada `r*.jsonl`; copia en `hallados.jsonl`. Formato `(x, y, peso)`, ápice `(x, y, 0)`.

## 3. Estados

| # | Enunciado | Estado |
|---|---|---|
| S1 | Los 16 objetivos de la tabla marcados "sí" son funciones de Hilbert de arreglos. | **probado** por cómputo (dos programas) |
| S2 | No-Fano con (1,…,7) y con primos se realiza; Fano con los mismos pesos no apareció. | **evidencia** (Fano: 3,3 y 2,5 millones de evaluaciones) |
| S3 | No-Fano no es `N_A` de un arreglo en posición general. | **probado** por cómputo, condicional a C1 (46.656 asignaciones de roles, 0 factibles en `pg_lp.py`) |
| S4 | Fano y no-Fano con pesos (1,2,4,8,16,32,64) no se realizan. | **abierto**; búsqueda sin éxito (1,3 millones de evaluaciones cada uno) |
| S5 | AR para estos objetivos. | **abierto**. Ningún objetivo quedó refutado. |

Control de `pg_lp.py`: dos sistemas realizables (dos ternas con un punto común; tres ternas en ciclo) dan arreglo en PG con el `h` correcto (`control_pg.jsonl`).

## 4. Lectura

**Dónde deja de aparecer.** Con pesos repetidos todo aparece en menos de 5.000 evaluaciones. Con (1,2,3,4,1,2,3) hace falta el modo de pesos fijos.
El corte está entre (1,2,3,4,1,2,3) y (1,…,7) para Fano. Para no-Fano el corte está entre los primos y las potencias de 2.

**Cómo aparecen los objetivos con pesos distintos.** Los arreglos hallados tienen 7 rectas con los pesos del objetivo. Mezclan tres mecanismos:
- Concurrencias propias que copian rectas de la matroide. NF1234567: 4 de sus 6 concurrencias son rectas de no-Fano con masa 12 o 14.
- Coincidencias numéricas de masas. NF1234567 usa `1+3+6 = 1+4+5 = 10`. NF_primos usa `5+7+11 = 3+7+13 = 23`.
- Rayos superpuestos (4 a 6 pares por arreglo). Sus aristas cancelan concurrencias sobrantes de igual masa.
- Los hallados con pesos distintos (F1234123, NF1234123, NF1234567, NF_primos, AG_123) usan una recta por punto, con su peso. Ninguno parte un punto en varias rectas.
- Tres hallados con pesos chicos usan 8 rectas: parten un peso 2 o 3.

Esto confirma el mecanismo que sospechó el coordinador: las coincidencias de sumas ayudan.

**Casi fallas.** F1234567 queda a distancia 1 de Hilbert en las corridas con esa métrica, siempre con el mismo defecto. El arreglo tiene un generador de más en grado 13: un vértice de masa 15 sin cancelar.
El objetivo pide cuatro concurrencias de masa 14 = n/2 y ningún vértice de masa mayor.

**Argumento formal para pesos con sumas distintas (sin escribir completo).** Con 7 rectas de pesos (1,2,4,…,64), cada masa fija el conjunto de rectas. El Teorema A obliga, para cada conjunto `S`:
`#(vértices con conjunto S) − #(aristas acotadas con conjunto S) = 1` si `S` es recta de la matroide, `−(d_p − 1)` si `S = {p}`, y 0 en otro caso.
Las rectas de dos puntos de no-Fano piden un cruce simple neto; los pares de Fano piden un cruce neto cero.
Dos rectas sin rayos superpuestos se cortan en un punto. Si ese punto es un cruce simple, sólo lo cancela una arista común, imposible sin superposición.
Entonces cada par de rectas de Fano se superpone o se corta en un punto con 3 rectas o más. Es una "realización neta con superposiciones". No sé si existe.
Esta restricción vale sólo para 7 rectas. Partir un punto en varias rectas crea masas nuevas; la búsqueda libre lo permitió y tampoco halló nada.

**Lectura honesta.** No hay contraejemplo. La sospecha del coordinador es plausible para pesos con sumas distintas.
Pero no-Fano también falla con potencias de 2, y no-Fano no es realizable en posición general. La obstrucción probable es "no realizable en PG", no "Fano".
Para decidirlo hace falta: (a) búsqueda con más rectas que puntos y pesos genéricos; (b) decidir si existe una realización neta con superposiciones.

## 5. Archivos

- `rapido.py`, `control_rapido.py`, `control_rapido_base.py`, `estres.py`, `verificar_estres.py`, `pg_lp.py`, `incidencias.py`, `tabla.py`.
- Resultados: `r1a.jsonl` a `r10c.jsonl` (y `.log`), `hallados.jsonl`, `control_pg.jsonl`, `verificacion.log`.
