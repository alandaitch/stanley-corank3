# T3: rectas de tres puntos con orden de borrado libre

Fecha: 29 de noviembre de 2026. Estado final de las 05:10 UTC.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-29/t3`.
`R3` abrevia `avances-2026-11-28/rectas-de-tres`. `R3B` abrevia `avances-2026-11-28/rectas-de-tres-2`.
Los registros están en `AQUI/registros/`. La notación es la de `R3/RESULTADO.md`, sección 1.

## 0. Resumen

T3 queda sin demostración. No apareció ningún contraejemplo.
Hay dos avances principales.

- Teorema 7: T3 vale con pesos casi iguales de desvíos superincrecientes. Pide un primer centro sin terna dañina.
  Vale en toda geometría con rectas de 3 puntos como máximo. La pila es explícita.
- Hipótesis UC de cadenas universales: un enunciado inductivo nuevo. Habla de cuatro pisos como máximo.
  Implica T3 por el Lema 6. Tiene dos casos probados.

| Enunciado | Estado |
|---|---|
| T3: rectas ≤ 3, pesos arbitrarios, orden de borrado libre | Abierto. Sin contraejemplo. |
| Teorema 7: T3 en el régimen lexicográfico sin terna dañina | Probado. Verificado en 253.484 pilas, sin fallas. |
| Ampliación del Teorema 7 a ternas con piso superior sin pares | Probado salvo detalles. Verificado en 121.128 pilas. |
| Lema 3c: forma lexicográfica del Lema R | Probado. |
| Régimen lexicográfico: toda instancia tiene un primer centro sin terna dañina | Falso. Lo tiene 80 % a 97 % de las instancias. |
| Régimen lexicográfico: la Regla A anida con algún primer centro | Falso. Falla en 3 de 1.500 instancias de STS(13). |
| FC: todo punto sirve de primer centro | Evidencia. 0 fallas en 119.097 pares y en 250.700 evaluaciones dirigidas. |
| UC: desde todo primer centro hay una cadena universal de nivel ≤ 3 (sección 4.1) | Evidencia. 0 fallas en 80.495 primeros centros y en 74.820 evaluaciones dirigidas. |
| Lema 6: UC implica FC, y FC implica T3 | Probado. |
| Lema 1: cadena universal de nivel 1 con un par | Probado. Verificado en 3.892 transiciones. |
| Lema 1′: cadena universal de nivel 1 con dos pares | Probado. Verificado en 1.056 transiciones. |
| Corolarios 1, 2 y 3: puntos colgantes | Probado. Amplían poco la clase conocida. |
| Lema 2: cubrimiento fino. Lema 2b: orden maestro | Probado. |
| Lema 3: forma de banda y de déficit del Lema R | Probado. |
| Proposición 4: recta primero con pesos casi iguales | Probado. |
| Lema 5: criterio de anidamiento de una pila de líder | Probado. |
| V2: el centro siguiente está siempre en el primer bloque | Evidencia. 0 fallas en 49.906 pares. |
| L: existe una pila de líder; una permutación codifica toda la pila | Evidencia. Hallada en 12.790 de 12.800 instancias. Sin falla probada. |
| L con primer centro prescrito | Falso. 6 fallas en 31.571 pares. |
| TB sin (H): todo orden con los bloques pesados en las puntas está vivo | Evidencia. 0 muertos en 549.606 órdenes. |
| "Vivo equivale a admite" con orden libre | Falso. Excepciones raras. |
| E1: bloque del punto más pesado en una punta implica vivo | Falso. Contraejemplo en AG(2,3). Dos programas. |
| Em: bloque de mayor masa en una punta implica vivo | Falso. Contraejemplo en AG(2,3). Dos programas. |
| E2m: los dos bloques de mayor masa en las puntas implica vivo | Falso. 9 muertos en 324.000 órdenes de AG(2,3). |
| Cierre en un paso de E1, Em, E2m, TB, A1 y sus uniones | Falso. |
| Con pesos casi iguales, todo orden del primer piso está vivo | Falso en el catálogo. 0 muertos en Fano y AG(2,3). |
| Segundo centro de peso máximo, con primer centro libre | Falso. 168 fallas en 14.000 pares de Fano. |
| Cadena universal de nivel 1 para todo primer centro | Falso. Falla en 2,8 % a 5,7 % de los primeros centros. |
| Nivel 1 con tres pares por una condición de rangos de pesos | Falso. Ningún patrón de rangos alcanza. |
| Puntas prescritas del primer piso | Falso. |
| Regla fija para la permutación: resto decreciente con 1, 2 o 3 puntos libres | Falso. |
| Regla voraz sin retroceso para la permutación | Falso. 1 falla en 300 instancias de AG(2,3). |
| Órdenes semiordenados con R1 | Falso. |
| Propiedad de inserción de un punto en una permutación buena | Falso. |
| Normalización: un orden de borrado con pila tiene pila de líder | Falso. |

Vocabulario de la tabla:

- Un orden de un piso está *vivo* si admite pisos siguientes anidados hasta el final. El orden de borrado es libre.
- Un orden *admite* si tiene un piso siguiente anidado, con centro libre.
- *Muerto* es no vivo. Los programas deciden "vivo" por búsqueda completa.

Estados usados: probado, probado salvo detalles, evidencia, falso y abierto.
El caso abierto exacto está en la sección 8. La hipótesis UC completa está en la sección 4.1. Sus casos probados están en la sección 5.1.

## 1. Marco

Uso las definiciones de `R3/RESULTADO.md`, sección 1: pila real, piso, bloque, corte y anidamiento.
En la transición `s`: `p = p_s`, `q = p_(s+1)` y `τ = a_q`. `G` es el bloque inferior que contiene a `q`.
Si `G` tiene dos puntos, `x_0` es el otro punto de `G`. `{x_0}` es un bloque del piso superior.
`Q″ = Q_(s+2)` es el conjunto de puntos del piso superior.
Un bloque de dos puntos es un *par*. Un bloque de un punto es un *suelto*.

**Diferencia con las notas previas.** Aquí el orden de borrado es libre en todos los pisos.
Las notas previas fijaban R1: después del primer centro, borrar siempre un punto de peso máximo.
Varios hechos cambian con el orden libre. La sección 3 los mide.

**Forma residual (repaso del Lema Z).** Suponé que el orden inferior empieza con `G`: `(G, D_2, …, D_d)`.
Sea `R_1 = G − q` y `R_j = R_1 ∪ D_2 ∪ … ∪ D_j`. Los `R_j` con `1 ≤ j ≤ d − 1` son los *prefijos residuales*.
Un prefijo superior `S` cae en ventana si y solo si `a(R_j) ≤ a(S) ≤ a(R_j) + τ` para algún `j`.
Razón: el corte inferior `j` vale `a(R_j) + τ`.

## 2. Programas

| Programa | Función |
|---|---|
| `base.py` | Geometrías, modos de pesos e importación de los buscadores previos. |
| `pisos.py` | Pisos con identidad de bloques. Calcula "vivo" y "admite" por enumeración con memoria. |
| `lider.py`, `lider_rapido.py` | Pilas de líder. Búsqueda completa desde la cola, y búsqueda con límite y reinicios. |
| `exp_fc.py`, `colinas_fc.py`, `exp_fc2.py` | Hipótesis FC y segundo centro. |
| `exp_uc_k.py`, `exp_uc_sts.py`, `caso_uc.py`, `colinas_uc.py` | Hipótesis UC: niveles de cadena universal. |
| `exp_cubrimiento_universal.py`, `exp_uc_rasgos.py`, `exp_uc_puntual.py`, `ver_cadenas.py` | Estructura del nivel 1 y del nivel 2. |
| `verif_lemas.py`, `exp_tres_pares.py`, `cruce_uc.py` | Fuerza bruta de los Lemas 1 y 1′, tres pares, y cruce de dos programas. |
| `exp_todo_orden.py`, `exp_muertos.py`, `exp_centros.py` | Órdenes vivos del primer piso y centros siguientes. |
| `exp_cierre_E.py`, `exp_cierre_k.py`, `exp_clases.py`, `exp_union.py`, `exp_A1.py` | Clases de órdenes y su cierre. |
| `exp_e1_grande.py`, `exp_valle.py`, `exp_e2m.py`, `contraejemplo_E1.py` | Clases E1, Em, E2m y Valle. |
| `exp_tb.py`, `exp_tb_cierre.py`, `exp_puntas_libres.py` | Clase TB y puntas prescritas. |
| `exp_variantes.py`, `exp_v2_rasgos.py`, `ver_v2.py` | Variantes V2, V3 y V4. |
| `exp_lider.py`, `exp_lider_grande.py`, `exp_lider_libre.py`, `caso_completo.py`, `caso_limite_libre.py` | Existencia de pilas de líder. |
| `exp_lider_r1.py`, `exp_lider_reglas.py`, `exp_voraz_cola.py`, `exp_semi.py`, `exp_insercion.py`, `exp_normal.py`, `exp_colas.py`, `exp_colas2.py`, `exp_r1_transiciones.py` | Reglas para la permutación y estructura de las colas. |
| `verif_h.py` | Verificación de ideales contra `h`. |
| `ver_*.py` | Programas de inspección de casos. |

`pisos.py` y `lider.py` no comparten código de búsqueda con los buscadores previos.
`exp_fc.py`, `exp_e1_grande.py`, `exp_valle.py` y `exp_tb.py` usan el buscador completo de `avances-2026-11-28/casi-iguales/buscador.py`.
Las pilas de líder de geometrías grandes pasan por `verificar_pila` de ese archivo.
Ese verificador recalcula bloques, rango y ventanas sin usar la clase del buscador.

**Verificación contra h.** `verif_h.py` armó 460 pilas de líder. Usó pesos de 1 a 5 y pesos casi iguales chicos.
Las 460 pasaron cierre por divisores, pureza y conteo por grado (`registros/verif_h_1.json`, `registros/verif_h_2.json`).
Geometrías: catálogo de 5 a 8 puntos, Fano y AG(2,3).

**Modos de pesos.** `uno`, `casi`, `casi2`, `perm`, `ancho`, `geo`, `u5`, `u12` y `pocos`.
`casi` da pesos casi iguales genéricos y cumple (CI) de `R3B`. `casi2` da pesos casi iguales con empates.

**Familias.** `cat`: catálogo de 5 a 8 puntos con rectas ≤ 3 (55 geometrías). `cat9` y `cat10`: catálogo de 9 y de 10 puntos.
`fano`, `ag23`, `sts13`, `sts15`. `sub`: restricciones al azar de sistemas de Steiner. `azar`: espacios al azar.

## 3. Hipótesis reforzadas medidas (tarea 1)

### 3.1 Qué puntos pueden ser primer centro

**Hipótesis FC.** Sea `p` un punto con `N − p` de rango 3. Entonces existe una pila real anidada con `p_1 = p`.

`exp_fc.py` usa el buscador completo con orden de borrado libre. Cada par es (instancia, primer centro).

| Familia | Instancias | Pares | Sin pila | Límite |
|---|---:|---:|---:|---:|
| Catálogo de 5 a 9 puntos | 6.000 | 51.529 | 0 | 0 |
| Fano | 6.000 | 42.000 | 0 | 0 |
| AG(2,3) | 1.500 | 13.500 | 0 | 0 |
| Restricciones de 6 a 11 puntos | 1.500 | 12.068 | 0 | 0 |

`colinas_fc.py` minimiza la cantidad de órdenes vivos del piso de un primer centro fijo. Un 0 refutaría FC.

| Geometría | Evaluaciones | Mínimo de órdenes vivos | Total de órdenes del piso |
|---|---:|---:|---:|
| Fano | 160.400 | 4 | 6 |
| AG(2,3) | 45.150 | 8 | 24 |
| Catálogo de 8 puntos | 45.150 | 12 | varía |

Contraste con R1: con R1 después del primer centro, algunos primeros centros fallan (`R3/RESULTADO.md`, sección 7).
Con orden libre no falló ninguno. FC es la forma fuerte natural de T3.

**Segundo centro.** `exp_fc2.py` prescribe los dos primeros centros `(p, q)`.
Con `q` de peso máximo en `N − p` fallan 168 de 14.000 pares en Fano. En el catálogo fallan 0 de 2.954.
Con `q` de peso mínimo fallan 4.842 de 14.000 en Fano.
Conclusión: el primer centro es libre. El segundo no lo es.

### 3.2 Qué órdenes del primer piso admiten continuación

`exp_todo_orden.py` enumera todos los órdenes del primer piso de cada primer centro.

| Familia | Órdenes | Vivos | Admiten | Admiten y están muertos |
|---|---:|---:|---:|---:|
| Catálogo de 5 a 8, todos los modos | 1.148.626 | 1.148.278 | 1.148.278 | 0 |
| Catálogo de 5 a 8, modo `casi` | 1.775.784 | 1.775.634 | 1.775.638 | 4 |
| Catálogo de 9 puntos | 1.421.400 | 1.420.772 | 1.420.820 | 48 |
| Fano, todos los modos | 16.800 | 16.548 | 16.584 | 36 |
| Restricciones | 261.072 | 260.892 | 260.900 | 8 |

Lectura:

- Más de 98 % de los órdenes del primer piso están vivos.
- "Vivo" casi coincide con "admite". La diferencia es real: el cierre de "admite" es falso.
- Ejemplo de la diferencia: Fano con rectas de `nucleo.fano()` y pesos `(21, 34, 13, 1, 21, 3, 13)`.
  Primer centro 2. Orden `{3,5}, {1,4}, {0,6}`. El orden admite solo el centro 3, de peso 1. El piso que sigue queda muerto.

**Dependencia de los pesos** (`exp_todo_orden.py` por modo, 400 instancias de Fano y 150 de AG(2,3)):

| Modo | Fano: muertos de 16.800 | AG(2,3): muertos de 32.400 |
|---|---:|---:|
| `uno` | 0 | — |
| `casi` | 0 | 0 |
| `casi2` | 0 | — |
| `u5` | 48 | — |
| `pocos` | 170 | 208 |
| `u12` | 264 | — |
| `geo` | 354 | 438 |
| `perm` | 526 | — |
| `ancho` | 656 | 476 |

- Con pesos casi iguales no hubo órdenes muertos en Fano ni en AG(2,3).
- Eso no vale en general: el catálogo tiene 150 órdenes muertos en modo `casi`.
  Ejemplo: 6 puntos, rectas `{0,2,5}`, `{1,4,5}`, `{2,3,4}` y pesos `(99, 102, 97, 98, 101, 100)`.
  Primer centro 1. Orden `{0}, {3}, {4,5}, {2}`.
- Los órdenes muertos tienen un bloque de masa grande en el medio. Ningún rasgo simple los caracteriza (sección 3.3).

### 3.3 Clases de órdenes: cuáles están siempre vivas

Sea `O = (B_1, …, B_d)` un orden del primer piso. Sea `q*` un punto de peso máximo entre sus puntos.

| Clase | Definición | Muertos hallados |
|---|---|---|
| E1 | El bloque de `q*` está en una punta. | Sí. AG(2,3): 2 en 15.480 con `q*` único. |
| Em | Un bloque de masa máxima está en una punta. | Sí. AG(2,3): 3 en 21.600. |
| E2m | Los dos bloques de mayor masa están en las dos puntas. | Sí. AG(2,3): 9 en 324.000. |
| Valle | Las masas bajan desde las dos puntas hacia el medio. | Sí. AG(2,3): 32 en 324.000. Catálogo de 10: 3 en 180.000. |
| TB | Todo bloque del medio tiene masa `≤ a(q*) + 1`. | No. 0 en 549.606. |

Las muestras chicas engañan. E1, Em y E2m no tuvieron muertos en Fano. Tampoco en el catálogo de 5 a 8 puntos.
Las fallas aparecen en AG(2,3) con pesos dispares y son raras.

**Contraejemplo E1** (`contraejemplo_E1.py`, `registros/contraejemplo_E1.log`). AG(2,3) con las rectas de `nucleo.ag23()`.
Pesos `(72, 1328, 584, 1384, 351, 43, 1080, 1672, 138)`. Primer centro 8. Orden `{6,7}, {1,3}, {0,4}, {2,5}`.
El punto más pesado es 7 y está en el primer bloque. El orden está muerto. Dos programas lo deciden.
Otros 20 órdenes de ese piso están vivos. FC no cae.

**Contraejemplo Em.** AG(2,3). Pesos `(3, 25, 15, 1, 23, 8, 6, 26, 19)`. Primer centro 0. Orden `{3,6}, {5,7}, {1,2}, {4,8}`.
Las masas son 7, 34, 40 y 42. El bloque de mayor masa está último. El orden está muerto. Dos programas.

**Clase TB.** TB es el invariante `I_s` del Teorema B de `R3`. Aquí no pido la hipótesis (H) en los pisos siguientes.
`exp_tb.py` armó órdenes TB al azar del primer piso con seis modos de pesos dispares.

| Familia | Primeros centros con orden TB | Órdenes TB | Muertos |
|---|---:|---:|---:|
| AG(2,3) | 40.762 de 54.000 | 244.572 | 0 |
| Catálogo de 10 puntos | 27.815 de 30.000 | 166.890 | 0 |
| Restricciones de 9 a 12 puntos | 17.450 de 20.965 | 104.700 | 0 |
| STS(13) | 5.574 de 10.400 | 33.444 | 0 |

`exp_tb_cierre.py` enumeró 27.540 órdenes TB de AG(2,3). Todos tienen una continuación viva con `q = q*`.
28 órdenes TB no tienen ninguna continuación TB. TB no es cerrada en un paso.

**Conjetura TB.** Suponé que cada bloque del medio de un orden tiene masa `≤ a(q*) + 1`. Entonces el orden está vivo.
Sería el Teorema B sin la hipótesis (H) sobre los pisos siguientes. El orden de borrado es libre.
No da T3: con pesos casi iguales un piso con tres pares no tiene órdenes TB.

**Cierre en un paso.** Tomá una clase de órdenes. Es *cerrada* si cada orden suyo tiene un piso siguiente anidado en ella. Un piso terminal también sirve.
Ninguna clase medida es cerrada con centro siguiente libre:

| Clase | Fano: órdenes sin continuación en la clase | Otra familia |
|---|---:|---:|
| E1 | 744 de 91.446 | Catálogo: 52 de 238.316 |
| Em | 678 de 73.226 | Catálogo: 4 de 117.820 |
| E2m | 438 de 46.788 | AG(2,3): 234 de 12.856 |
| E1 o Em o TB | 652 de 85.184 | — |
| TB | 0 de 44.344 | AG(2,3): 28 de 27.540 |
| A1: admite un centro de peso máximo | 103 de 110.268 | Catálogo: 0 de 467.238 |

A1 tampoco está contenida en "vivo": 21 órdenes de A1 están muertos en Fano.
E1 no se cierra en dos pasos: hay órdenes de nivel 3 en el catálogo (`exp_cierre_k.py`).

**Centros que sirven** (`exp_centros.py`). Para un orden vivo, ninguna regla fija elige el centro siguiente.
El centro de peso máximo sirve en 93,6 % de los órdenes vivos de Fano. Uno de los tres más pesados sirve en 99,6 %.
Un centro de un bloque de punta sirve en 96,6 %.

**Puntas prescritas** (`exp_puntas_libres.py`). Prescribí el primer y el último bloque del primer piso.
Tomé primer centro de peso máximo. Hay orden vivo en 23.788 de 24.096 casos de Fano.
En AG(2,3) hay orden vivo en 6.904 de 6.912 casos. La hipótesis "puntas libres" es falsa.

### 3.4 Variante V2: el centro siguiente en el primer bloque

- V2: en cada piso, el centro siguiente pertenece al primer bloque. El orden de borrado sigue libre.
- V3: el centro siguiente pertenece al primer o al último bloque.
- V4: el centro siguiente tiene peso máximo y pertenece al primer bloque.

`exp_variantes.py` decide por enumeración completa.

| Familia | Pares (instancia, primer centro) | Con pila V2 | Con pila V4 |
|---|---:|---:|---:|
| Fano | 42.000 | 42.000 | 39.251 |
| AG(2,3) | 2.700 | 2.700 | 2.471 |
| Restricciones | 3.003 | 3.003 | 2.977 |
| Catálogo de 5 a 8 | 1.483 | 1.483 | 1.477 |
| Catálogo de 9 | 720 | 720 | 716 |

V2 no perdió ningún par. Por el Lema S de `R3B`, vale lo mismo con "último bloque".
En una pila V2 todas las transiciones tienen la forma residual de la sección 1.
V4 falla: una instancia de AG(2,3) no tiene pila V4 con ningún primer centro.
En varias pilas V2 el centro siguiente es `x_0`: la pila borra una recta entera (`ver_v2.py`).

### 3.5 Pilas de líder

**Definición.** Sea `σ = (z_1, …, z_m)` una permutación de los puntos. La *pila de líder* de `σ` es esta:

- el orden de borrado es `σ`: `p_s = z_s` mientras `Q_s` tenga rango 3;
- el piso de centro `z_s` ordena sus bloques por su primer punto en `(z_(s+1), …, z_m)`.

El primer bloque de cada piso contiene al centro siguiente. Una pila de líder es una pila V2.
`σ` es *buena* si su pila de líder está anidada. Una sola permutación codifica toda la pila.

**Hipótesis L.** Suponé rectas de 3 puntos como máximo. Entonces `N` tiene una permutación buena, para todo vector de pesos.
L implica T3.

`exp_lider.py` busca con retroceso completo. `exp_lider_libre.py` usa límite de nodos y reinicios.

| Familia | Instancias | Con permutación buena | Programa |
|---|---:|---:|---|
| Fano | 3.000 | 3.000 | `exp_lider.py` |
| Catálogo de 5 a 8 | 400 | 400 | `exp_lider.py` |
| Catálogo de 9 | 300 | 300 | `exp_lider.py` |
| AG(2,3) | 300 | 300 | `exp_lider.py` |
| Restricciones de 6 a 9 puntos | 300 | 300 | `exp_lider.py` |
| STS(13) | 3.000 | 3.000 | `exp_lider_libre.py` |
| STS(15) | 1.500 | 1.500 | `exp_lider_libre.py` |
| Restricciones de 9 a 18 puntos | 2.000 | 2.000 | `exp_lider_libre.py`, `caso_limite_libre.py` |
| Espacios al azar de 8 a 20 puntos | 2.000 | 1.990 | `exp_lider_libre.py` |

En las restricciones, un caso de 18 puntos agotó el límite. `caso_limite_libre.py` halló su permutación con más nodos.
Las corridas de STS(19) y STS(21) no terminaron a tiempo. En los espacios al azar, 10 casos agotaron el límite. No son fallas probadas.

**Primer centro prescrito.** L con `z_1` prescrito es falsa:

| Familia | Pares | Con permutación buena |
|---|---:|---:|
| Fano | 21.000 | 20.999 |
| Catálogo de 5 a 8 | 2.921 | 2.921 |
| Catálogo de 9 | 2.700 | 2.699 |
| AG(2,3) | 2.700 | 2.698 |
| Restricciones de 6 a 9 puntos | 2.250 | 2.248 |

Ejemplo: Fano con pesos `(941, 1365, 463, 400, 1748, 69, 1509)` no tiene permutación buena con `z_1 = 0`.
La forma de líder es más rígida que V2: V2 no perdió ningún primer centro.

**Abundancia.** `ver_lider.py` contó las permutaciones buenas de una instancia de Fano con pesos casi iguales.
Hay 201 de 5.040. Cada primer centro tiene entre 14 y 34.

**Forma de las permutaciones buenas.** Con pesos casi iguales, la cola de `σ` va por peso decreciente (`ver_g1.py`).
La cabeza, cerca de la mitad de los puntos, no sigue ninguna regla fija.
Lectura: los pisos altos tienen muchos sueltos y R1 anida solo. Los pisos bajos necesitan un orden a medida.
`exp_r1_transiciones.py` lo confirma en STS(13) con `σ` decreciente. Una transición sin pares inferiores anida siempre.
Con seis pares inferiores anida en 28 % de los casos.

**Reglas que fallan.**

| Regla para `σ` | Instancias sin permutación buena |
|---|---|
| `(p, resto decreciente)`, `p` libre | Fano 52 de 3.000. AG(2,3) 100 de 1.000. Catálogo 15 de 3.000. |
| `(p, q, resto decreciente)` | Fano 5 de 2.000. AG(2,3) 41 de 600. |
| `(p, q, r, resto decreciente)` | AG(2,3) 1 de 600. |
| `(p, resto creciente)` | Fano 1.981 de 2.000. |
| Voraz desde la cola: anteponer el punto más liviano que anida, sin retroceso | AG(2,3) 1 de 300. Fano 0 de 1.500. Catálogo 0 de 800. |
| Pisos semiordenados con R1 y primer centro libre | Fano 11 de 2.000. AG(2,3) 8 de 500. |

- La regla voraz acepta cualquier cola inicial. Con la cola inicial de los puntos más livianos falla en 13 % de Fano.
- Muchas colas buenas son callejones (`exp_colas.py`). En Fano, 58.524 de 89.157 colas buenas de 6 puntos no admiten el séptimo.
- Una cola cuya cabeza es su punto más pesado se extiende mejor (`exp_colas2.py`). Con pares: 39 % a 92 % contra 4 % a 58 %.
- Inserción (`exp_insercion.py`). Tomá una permutación buena de `N − x` e insertá `x`. Sale una permutación buena en 63 % a 75 % de los casos.
- Normalización (`exp_normal.py`). En Fano hay 35.017 órdenes de borrado con pila. De ellos, 11.778 tienen pila V2 y 4.398 tienen pila de líder.

## 4. Cadenas universales: el enunciado inductivo propuesto

### 4.1 Definiciones

Fijá una sucesión de centros `c = (p_1, …, p_j)` con `Q_i` de rango 3 para `i ≤ j`.
Tomá un orden del piso `j`. Está *sostenido* si existen órdenes de los pisos de abajo con todas las transiciones anidadas.
Todo orden del piso 1 está sostenido. `Sost(c)` es el conjunto de órdenes sostenidos del piso `j`.

Sea `c = (p_1, …, p_(k+1))`. Es una *cadena universal de nivel `k`* si todo orden del último piso está sostenido.
La cadena *termina* si `Q_(k+2)` es colineal y algún orden del piso `k + 1` está sostenido. Ahí la pila ya está completa.

**Hipótesis UC.** Suponé rectas de 3 puntos como máximo y pesos arbitrarios. Sea `p` un punto con `N − p` de rango 3.
Entonces existe una cadena con `p_1 = p` y nivel 3 como máximo. La cadena es universal o termina.

Sin la cota de nivel, UC equivale a FC: una pila completa es una cadena que termina.
El contenido de UC es la cota. La cota 3 es la medida. No tengo razón para que sea 3 en toda geometría.

### 4.2 Lema 6: UC implica FC

**Lema 6.** Sea `(p_1, …, p_(k+1))` una cadena universal. Sea `N′ = N − {p_1, …, p_k}`.
Suponé que `N′` admite una pila real anidada con primer centro `p_(k+1)`. Entonces `N` admite una con primer centro `p_1`.
En consecuencia, UC para toda geometría implica FC. FC implica T3.

*Prueba.* Sea `O` el orden del primer piso de la pila de `N′`. `O` es un orden del piso `k + 1` de `N`.
`O` está sostenido: los pisos `1, …, k` tienen órdenes con todas las transiciones anidadas.
Esos pisos y la pila de `N′` forman una pila real anidada de `N`. Los rangos valen por definición de cadena.
Ahora la inducción sobre la cantidad de puntos. Si `N − p` es colineal, el piso de `p` solo es una pila.
Si no, UC da una cadena desde `p`. Si termina, hay pila. Si es universal, `N′` tiene menos puntos y rango 3.
Por inducción `p_(k+1)` sirve de primer centro de `N′`. El primer párrafo da la pila de `N`. ∎

El Lema 6 separa el problema. FC habla de toda la pila. UC habla solo de los `k + 1` pisos de abajo.
La cadena universal no depende de lo que pase arriba: sirve para cualquier pila de `N′`.

**Forma numérica.** `Sost` depende solo de masas. Sea `c′ = (c, q)` y sea `O′` un orden del piso de `q`.
`O′` está sostenido si y solo si algún orden `O` de `Sost(c)` lo anida.
Uso el Lema Z de `R3`. `O` anida a `O′` cuando ningún corte de `O′` cae en una zona de `O`.
La geometría entra solo por los multiconjuntos de masas de bloques.

### 4.3 Evidencia para UC

`exp_uc_k.py` calcula `Sost` por niveles con enumeración completa de órdenes. El nivel es el menor `k` con cadena universal.

| Familia | Primeros centros | Nivel 1 | Nivel 2 | Nivel 3 | Sin cadena |
|---|---:|---:|---:|---:|---:|
| Fano | 52.500 | 51.054 | 1.446 | 0 | 0 |
| AG(2,3) | 24.300 | 23.332 | 945 | 23 | 0 |
| Catálogo de 5 a 8 | 742 | 717 | 25 | 0 | 0 |
| Catálogo de 9 | 720 | 691 | 29 | 0 | 0 |
| Restricciones de 6 a 9 puntos | 1.103 | 1.066 | 37 | 0 | 0 |
| Restricciones de 10 a 12 puntos | 275 | 266 | 9 | 0 | 0 |
| Espacios al azar de 9 a 11 puntos | 407 | 384 | 23 | 0 | 0 |
| STS(13) | 432 | 412 | 19 | 1 | 0 |
| STS(15), solo nivel 1 | 16 | 16 | — | — | — |

- El nivel 1 alcanza en 94,3 % a 97,2 % de los casos. Ahí un solo segundo centro `q` cubre todos los órdenes de su piso.
- El `q` de peso máximo sirve en la mayoría: 9.681 de 10.197 casos de nivel 1 en Fano (`exp_cubrimiento_universal.py`).
- Los casos de nivel 3 aparecen en AG(2,3) y en STS(13). Sus pesos son casi iguales o del modo `perm`.
- En Fano y AG(2,3) el nivel medido no es una terminación: la pila tiene más pisos que el nivel.
- En STS(13), un caso quedó sin nivel con tope 2. `caso_uc.py` halló nivel 3 con tope 4.

**Búsqueda dirigida.** `colinas_uc.py` maximiza el nivel con ascenso de colinas sobre los pesos. Un caso sin cadena refutaría UC.

| Geometría | Evaluaciones | Nivel máximo |
|---|---:|---:|
| Fano | 60.300 | 2 |
| AG(2,3) | 7.260 | 3 |
| Catálogo de 8 puntos | 7.260 | 3 |

**Cruce de programas.** `cruce_uc.py` compara el nivel 1 de `exp_uc_k.py` con una fuerza bruta independiente.
Hubo 2.903 comparaciones y 0 discrepancias (`registros/cruce_uc_*.json`).

**Estructura del nivel 2** (`ver_cadenas.py`, 366 casos de Fano sin nivel 1). Alguna cadena `(p, q, r)` universal tiene estos rasgos:

- `r` es el punto más pesado que queda: 366 de 366 casos;
- `{p, q, r}` es una recta: 364 de 366 casos;
- `q` es el punto más pesado de `N − p` y `{p, q, r}` es una recta: 314 de 366 casos.

Lectura: el nivel 1 suele fallar si los dos puntos más pesados comparten recta con `p`. Ahí conviene borrar esa recta.

UC es una afirmación sobre pocos pisos. Los casos probados están en la sección 5.1.

## 5. Enunciados probados (tarea 2)

### 5.1 Lemas 1 y 1′: cadenas universales de nivel 1

**Lema 1 (un par).** Fijá una transición. Suponé que el piso inferior tiene un par como máximo.
Suponé que ese par, si existe, contiene a `q`. Entonces todo orden superior está anidado en algún orden inferior.
El lema no pide nada de los pesos. En el primer piso, `(p, q)` es una cadena universal de nivel 1.

*Prueba.* Los bloques inferiores son `G` y sueltos. Sea `C_1, …, C_e` el orden superior. Sea `S_i = C_1 ∪ … ∪ C_i`.

Caso `G = {q}`. Orden inferior: `G` y después los puntos de `C_1`, los de `C_2`, y así.
Para `1 ≤ i ≤ e − 1`, `T = {q} ∪ S_i` es un prefijo inferior y `a(T) = a(S_i) + τ`.
`T` es propio porque `S_i ≠ Q″`.

Caso `G = {q, x_0}`. La recta por `q` y `x_0` contiene a `p`, ya borrado. Entonces `{x_0}` es un bloque superior, `C_(i_0)`.
Orden inferior: los puntos de `C_1, …, C_(i_0 − 1)`, después `G`, después los puntos de `C_(i_0 + 1), …, C_e`.
Para `i < i_0`, `T = S_i` es un prefijo inferior y `a(T) = a(S_i)`.
Para `i ≥ i_0`, `T = S_i ∪ {q}` es un prefijo inferior y `a(T) = a(S_i) + τ`. `T` es propio.
En todos los casos `a(S_i) ≤ a(T) ≤ a(S_i) + τ`. ∎

**Lema 1′ (dos pares).** Fijá una transición. Suponé que el piso inferior tiene exactamente dos pares: `P_1 = {x_1, y_1}` y `P_2 = {x_2, y_2}`.
Suponé `a(x_1) ≥ a(x_2)`, `a(x_1) ≥ a(y_2)` y `a(y_1) ≤ max(a(x_2), a(y_2))`. Tomá `q = x_1`.
Entonces todo orden superior está anidado en algún orden inferior.

En palabras: `x_1` es el más pesado de los cuatro puntos. Su compañero `y_1` no supera a los dos puntos del otro par.
La hipótesis falla en un solo caso: un par contiene a los dos puntos estrictamente más pesados de los cuatro.

*Prueba.* `G = P_1`, `τ = a(x_1)` y `{y_1}` es un bloque superior. Los puntos de `P_2` están en bloques superiores distintos.
Sea `i_0` el índice del bloque `{y_1}`. Sea `u` el punto de `P_2` que entra primero, en el bloque `C_a`.
Sea `v` el otro punto de `P_2`, en el bloque `C_b`, con `a < b`. Los tres índices son distintos.
En el orden inferior, cada suelto va en el momento en que entra su punto. Falta decir cuándo van `G` y `P_2`.
Escribo `T_i` para el prefijo inferior que cubre a `S_i`.

- Caso `i_0 < a`. `G` va en el tiempo `i_0` y `P_2` en el tiempo `b`.
  `T_i = S_i` si `i < i_0`. `T_i = S_i ∪ {q}` si `i_0 ≤ i < a` o `i ≥ b`. `T_i = (S_i − u) ∪ {q}` si `a ≤ i < b`.
  Las diferencias `a(T_i) − a(S_i)` valen 0, `τ` y `τ − a(u)`.
- Caso `b < i_0`. `P_2` va en el tiempo `a` y `G` en el tiempo `i_0`.
  `T_i = S_i` si `i < a` o `b ≤ i < i_0`. `T_i = S_i ∪ {v}` si `a ≤ i < b`. `T_i = S_i ∪ {q}` si `i ≥ i_0`.
  Las diferencias valen 0, `a(v)` y `τ`.
- Caso `a < i_0 < b` y `a(v) ≥ a(y_1)`. `P_2` va en el tiempo `a` y `G` en el tiempo `b`.
  `T_i = S_i` si `i < a`. `T_i = S_i ∪ {v}` si `a ≤ i < i_0`. `T_i = (S_i − y_1) ∪ {v}` si `i_0 ≤ i < b`. `T_i = S_i ∪ {q}` si `i ≥ b`.
  Las diferencias valen 0, `a(v)`, `a(v) − a(y_1)` y `τ`.
- Caso `a < i_0 < b` y `a(u) ≥ a(y_1)`. `G` va en el tiempo `a` y `P_2` en el tiempo `b`.
  `T_i = S_i` si `i < a`. `T_i = (S_i − u) ∪ {q, y_1}` si `a ≤ i < i_0`. `T_i = (S_i − u) ∪ {q}` si `i_0 ≤ i < b`. `T_i = S_i ∪ {q}` si `i ≥ b`.
  Las diferencias valen 0, `τ + a(y_1) − a(u)`, `τ − a(u)` y `τ`.

Por hipótesis `a(u) ≤ τ`, `a(v) ≤ τ` y `max(a(u), a(v)) ≥ a(y_1)`. Entonces toda diferencia está en `[0, τ]`.
En cada caso los `T_i` crecen con `i` y son uniones de bloques inferiores.
Ningún `T_i` es todo el piso: le falta un punto de `Q″` o le falta `q`. ∎

*Verificación.* `verif_lemas.py` arma transiciones abstractas al azar, con particiones superiores arbitrarias.
Enumera todos los órdenes superiores y todos los inferiores. Lema 1: 3.892 de 3.892. Lema 1′: 1.056 de 1.056.
Sin esa hipótesis, la conclusión del Lema 1′ falla en 1.878 de 2.944 casos. La hipótesis no sobra.
Registro: `registros/verif_lemas_1.json`.

**Tres pares.** Con tres pares inferiores no hallé una condición de pesos válida para toda partición superior.
`exp_tres_pares.py` probó los 15 patrones de rangos con `q` más pesado. Ninguno da cubrimiento universal siempre.
Con tres pares cuenta la partición superior, no solo los rangos de los pesos.

**Corolario 1 (punto colgante).** Sea `p` un punto de `N` con `N − p` de rango 3.
Suponé que `p` está en una sola recta de 3 puntos, `{p, q, x_0}`, o en ninguna.
Suponé que `N − p` admite una pila real anidada con primer centro `q`. Sin recta de 3 puntos por `p`, `q` es cualquiera.
Entonces `N` admite una pila real anidada con primer centro `p`.

*Prueba.* Los pares del piso de `p` vienen de rectas de 3 puntos por `p`. Hay uno como máximo y contiene a `q`.
Por el Lema 1, `(p, q)` es universal. El Lema 6 da la pila. ∎

**Corolario 2.** Suponé rectas de 3 puntos como máximo. Sea `p` un punto en una sola recta de 3 puntos, `{p, q, x_0}`.
Suponé que `N − p` cumple (H) de `R3` para un orden R1 con primer centro `q`. Entonces `N` cumple T3.

*Prueba.* El Teorema B de `R3` da una pila de `N − p` con primer centro `q`. El Corolario 1 agrega a `p`. ∎

Alcance. Si (H) vale para `N` con primer centro `p`, alcanza el Teorema B.
El Corolario 2 agrega otros casos: (H) vale con segundo centro `q` y falla con el segundo centro de peso máximo.
El Corolario 1 se itera: una cadena de puntos colgantes `p_1, p_2, …` con `p_(i+1)` en la recta de `p_i`.

**Corolario 3 (dos rectas).** Sea `p` un punto en exactamente dos rectas de 3 puntos: `{p, x_1, y_1}` y `{p, x_2, y_2}`.
Suponé la hipótesis de pesos del Lema 1′. Suponé que `N − p` admite una pila real anidada con primer centro `x_1`.
Entonces `N` admite una pila real anidada con primer centro `p`.

*Prueba.* El piso de `p` tiene exactamente los pares `{x_1, y_1}` y `{x_2, y_2}`. El Lema 1′ da la cadena universal `(p, x_1)`. El Lema 6 da la pila. ∎

### 5.2 Lema 2: cubrimiento fino y orden maestro

Sea `M` el conjunto de pares inferiores sin `q`. Sea `S ⊆ Q″`. `∂S` es el conjunto de pares de `M` con un solo punto en `S`.

**Lema 2.** Fijá una transición y un orden superior `C_1, …, C_e`. Suponé:

1. todo punto de `Q″` pesa `τ` como máximo;
2. `|∂S_i| ≤ 1` para todo prefijo superior `S_i`;
3. si `G = {q, x_0}`, entonces `C_1 = {x_0}`.

Entonces existe un orden inferior, con `G` primero, que anida al orden superior.

*Prueba.* Si `∂S_i` tiene un par, sea `e_i` su punto en `S_i` y sea `R_i = S_i − e_i`. Si no, sea `R_i = S_i`.
Tomá un punto de `R_i` distinto de `x_0`. Es un suelto inferior, o está en un par de `M` contenido en `S_i`.
Por 3, `x_0` está en `R_i` cuando `G` es un par. Entonces `T_i = R_i ∪ {q}` es unión de `G` y de otros bloques inferiores.
Vale `R_i ⊆ R_(i+1)`. Tomá `z` en `R_i`. Si `z` no está en `R_(i+1)`, entonces `z = e_(i+1)` y su pareja no está en `S_(i+1)`.
Esa pareja tampoco está en `S_i`. Entonces `z = e_i` y `z` no está en `R_i`. Contradicción.
Elegí un orden inferior con `G` primero en el que cada `T_i` es un prefijo.
Vale `a(T_i) = a(S_i) − a(e_i) + τ`. Por 1, `a(S_i) ≤ a(T_i) ≤ a(S_i) + τ`. `T_i` es propio porque `R_i ⊆ S_i ≠ Q″`. ∎

El Lema 2 es la regla (i) del Lema T de `R3`. Aquí el orden superior está dado.
Si `M` tiene un solo par, la condición 2 vale para todo orden superior.
Los ciclos del grafo `M ∪ M′` violan la condición 2. Ahí hace falta comparar pesos.

**Lema 2b (orden maestro).** Fijá una transición y un orden lineal de los puntos del piso inferior.
Suponé que cada bloque inferior es un intervalo de ese orden. Suponé que cada bloque superior es un intervalo del orden sin `q`.
Ordená los bloques de cada piso según ese orden. Suponé la condición 1. Entonces el piso superior está anidado.

*Prueba.* Sea `w_1, w_2, …` la sucesión inferior. La sucesión superior es la misma sin `q`. Sea `S` el conjunto de sus primeros `k` puntos.
Si `q` está en una posición mayor que `k`: `S = {w_1, …, w_k}`. Tomá `T = S`, o `T = S ∪ {w_(k+1)}`, el que sea prefijo inferior.
Si `q` está en una posición `≤ k`: `S ∪ {q} = {w_1, …, w_(k+1)}`. Tomá `T = S ∪ {q}`, o `T = (S ∪ {q}) − w_(k+1)`, el que sea prefijo.
Uno de los dos es prefijo porque los bloques tienen dos puntos como máximo.
`a(T) − a(S)` vale 0, `a(w_(k+1))`, `τ`, o `τ − a(w_(k+1))`. Todos están en `[0, τ]` por 1. ∎

### 5.3 Lema 3: forma de banda y de déficit con pesos casi iguales

Hipótesis (CI) de `R3B`, sección 2: `a_x = w_0 + ε_x` con `w_0 > (m − 2) D`. Notación del Lema R.

Escribí el piso inferior como sucesión de puntos `w_1, w_2, …` con sus bloques contiguos. Escribí el superior como `u_1, u_2, …`.
Sea `W_k = ε(w_1) + … + ε(w_k)` y `U_k = ε(u_1) + … + ε(u_k)`. `U` es el conjunto de tamaños de prefijos inferiores.

**Lema 3a (banda).** Suponé (CI). El prefijo superior de tamaño `k` cae en ventana exactamente cuando vale una de estas:

- `k ∈ U` y `U_k ≤ W_k`;
- `k + 1 ∈ U` y `U_k ≥ W_(k+1) − ε_q`.

Vale para cualquier centro `q`. Si `q` tiene peso máximo, la banda `[W_(k+1) − ε_q, W_k]` no es vacía.

*Prueba.* Es el Lema R: `ε(S) = U_k`, `ε(T_k) = W_k` y `ε(T_(k+1)) = W_(k+1)`.
Los casos (b) y (c) de esa prueba usan solo (CI) y `τ ≤ w_0 + D`.
El caso (a) usa que `q` tiene peso máximo. ∎

**Lectura con `G` primero.** Ahí `w_1 = q`. Las dos condiciones dicen:

- en fase (`k + 1 ∈ U`): los primeros `k` puntos superiores pesan al menos lo que `w_2, …, w_(k+1)`;
- fuera de fase (`k ∈ U`): los primeros `k` puntos superiores pesan a lo sumo lo que `w_1, …, w_k`.

Mirá un corte superior en una posición donde el piso inferior tiene un suelto. Ahí valen `k ∈ U` y `k + 1 ∈ U`.
Si `q` tiene peso máximo, ese corte no impone nada. Los sueltos sirven para cambiar la fase.

**Lema 3b (déficit).** Suponé (CI). Sea `X` el conjunto de puntos del piso inferior. Suponé que `q` tiene peso máximo en `X`.
Sea `I(k)` la suma de los `k` desvíos mayores de `X`. Sea `Δ(k) = I(k) − W_k ≥ 0` el *déficit* inferior.
Sea `Δ′(k)` el déficit superior, sobre `X − q`. Sea `h_j` el `j`-ésimo punto más pesado de `X`.
El prefijo superior de tamaño `k` cae en ventana exactamente cuando vale una de estas:

- `k + 1 ∈ U` y `Δ′(k) ≤ Δ(k + 1)`;
- `k ∈ U` y `Δ(k) ≤ Δ′(k) + ε(h_1) − ε(h_(k+1))`.

*Prueba.* `q = h_1`. La suma de los `k` desvíos mayores de `X − q` es `I(k + 1) − ε(h_1)`.
Entonces `U_k = I(k + 1) − ε(h_1) − Δ′(k)`. Reemplazá en el Lema 3a.
La condición con `k + 1 ∈ U` da `Δ′(k) ≤ Δ(k + 1)`. La condición con `k ∈ U` usa `I(k + 1) − I(k) = ε(h_(k+1))`. ∎

Lectura. Un piso ordenado por peso decreciente tiene déficit 0. Los pares obligan a un déficit positivo.
En fase, el déficit baja al subir de piso. Fuera de fase, el déficit inferior supera al superior en una brecha como máximo.
La brecha `ε(h_1) − ε(h_(k+1))` es chica al principio del piso y grande al final.
Consecuencia: la dificultad está al principio de cada piso, entre los puntos más pesados.
Los pisos bajos, con más pares, cargan más déficit. Coincide con lo medido en la sección 3.5.

### 5.4 Teorema 7: el régimen lexicográfico

**Régimen lexicográfico.** Suponé (CI). Suponé que los desvíos son *superincrecientes*: cada desvío supera a la suma de los desvíos menores.
Ejemplo: `a_x = (m + 1) · 3^m + 3^(r(x))`, con `r` una biyección de los puntos en `{0, …, m − 1}`.
Sean `A` y `B` conjuntos distintos del mismo tamaño. Entonces `ε(A) > ε(B)` exactamente cuando el punto más pesado de `A △ B` está en `A`.
Razón: ese punto supera a la suma de todos los desvíos menores.
Tomá conjuntos del mismo tamaño. Escribo `A ≤_lex B` si `A = B`, o si el punto más pesado de `A △ B` está en `B`.

**Lema 3c (forma lexicográfica).** Suponé el régimen lexicográfico. Suponé que `q` tiene peso máximo en el piso inferior.
Sea `S` el prefijo superior de tamaño `l`. `S` cae en ventana exactamente cuando vale una de estas:

- (i) `l ∈ U` y `q ∈ T_l`;
- (ii) `l + 1 ∈ U` y `q ∉ T_(l+1)`;
- (iii) `l ∈ U`, `q ∉ T_l` y `S ≤_lex T_l`;
- (iv) `l + 1 ∈ U`, `q ∈ T_(l+1)` y `T_(l+1) − q ≤_lex S`.

*Prueba.* Uso el Lema 3a. Caso `l ∈ U`: la condición es `ε(S) ≤ ε(T_l)`.
Si `q ∈ T_l`: `q` no está en `S`. El punto más pesado de `S △ T_l` es `q`. La condición vale.
Si `q ∉ T_l`, la condición es `S ≤_lex T_l`.
Caso `l + 1 ∈ U`: la condición es `ε(T_(l+1)) ≤ ε(S ∪ {q})`.
Si `q ∉ T_(l+1)`, el punto más pesado de la diferencia simétrica es `q`. La condición vale.
Si `q ∈ T_(l+1)`, la condición es `T_(l+1) − q ≤_lex S`. ∎

Lectura: antes de `G` solo puede fallar (iii). Después de `G` solo puede fallar (iv).

**Regla del teorema.** Orden de borrado: un primer centro `p` y después R1.
Sea `q_s` el punto más pesado de `Q_(s+1)`. Con R1, `q_s` es el centro siguiente mientras haya piso siguiente.
En el piso `s`: primero el bloque `G_s` de `q_s`. Último, el bloque del punto más pesado fuera de `G_s`.
Los demás bloques van en cualquier orden. La *Regla A* es un caso: los demás bloques por punto más pesado creciente.

**Terna dañina.** Sea `h′_s` el punto más pesado de `Q_(s+2)`. La transición `s` tiene una *terna* si `h′_s` está en `G_s`.
Ahí los centros `p_s`, `p_(s+1)` y el punto `h′_s` son colineales. La terna es *dañina* si además el piso `s` tiene otro par.

**Teorema 7.** Suponé rectas de 3 puntos como máximo y el régimen lexicográfico. Sea `p` un punto con `N − p` de rango 3.
Tomá la pila con primer centro `p` y R1. Suponé que ninguna transición suya tiene una terna dañina.
Entonces la regla del teorema da una pila real anidada. Vale para todo orden de los bloques del medio.

*Prueba.* Fijá la transición `s`. Sea `q = q_s` y `h′ = h′_s`. `q` tiene peso máximo en `Q_(s+1)`.
`G_s` va primero: todo prefijo inferior contiene a `q`. El primer bloque superior es el de `h′`: todo prefijo superior contiene a `h′`.
Sea `S` un prefijo superior de tamaño `l`. Por el Lema R, `l ∈ U` o `l + 1 ∈ U`.
Si `l ∈ U`, vale (i) del Lema 3c. Si no, `l + 1 ∈ U` y falta (iv): `T_(l+1) − q ≤_lex S`.

Caso sin terna: `h′` no está en `G_s`. Entonces `h′` es el punto más pesado fuera de `G_s` y su bloque va último.
`T_(l+1)` es un prefijo propio: no contiene a `h′`. `S` contiene a `h′`, que es el punto más pesado de `Q_(s+2)`.
El punto más pesado de la diferencia simétrica es `h′` y está en `S`. Vale (iv).

Caso con terna no dañina: `G_s = {q, h′}` y los demás bloques inferiores son sueltos.
Los tamaños inferiores son `2, 3, …, |Q_(s+1)| − 1`. Un prefijo superior de tamaño `l ≥ 2` cumple `l ∈ U`.
`{h′}` es un bloque superior y va primero. El prefijo superior de tamaño 1 es `{h′}`. Vale `T_2 − q = {h′} = S`. ∎

**Ampliación (probado salvo detalles).** Una terna tampoco daña si el piso superior no tiene pares.
Regla ampliada: un piso sin pares ordena sus sueltos por peso decreciente.
Razón: el prefijo superior de tamaño `n` reúne los `n` puntos más pesados. Gana toda comparación lexicográfica.
Un piso inferior sin pares tiene todos los tamaños en `U`: no impone nada.
`exp_teo7b.py` probó la regla ampliada en 121.128 pilas sin terna dañina. Todas anidaron. No escribí la prueba completa.

**Corolario 7.1.** En el régimen lexicográfico, T3 vale si algún primer centro `p` no tiene terna dañina.
La condición depende solo del orden de los pesos y de la geometría.

**Verificación.** `exp_regla_lex.py` aplica la Regla A. `exp_teo7.py` baraja el medio de cada piso.

| Familia | Regla A: pilas sin terna dañina | Medio al azar: pilas sin terna dañina | Anidadas |
|---|---:|---:|---|
| Fano | 12.625 | 25.347 | todas |
| AG(2,3) | 9.321 | 21.078 | todas |
| Catálogo de 5 a 8 | 12.554 | 28.560 | todas |
| Catálogo de 9 | 10.758 | 21.066 | todas |
| Restricciones de 10 a 12 puntos | 10.641 | 21.159 | todas |
| Espacios al azar de 9 a 11 puntos | 10.457 | 20.802 | todas |
| STS(13) | 9.116 | 19.962 | todas |
| STS(15) | 7.243 | 12.795 | todas |

Son 82.715 y 170.769 pilas. `verificar_pila` revisó aparte 24.392 de las segundas.
`verif_regla_lex.py` revisó aparte otras 4.097 pilas de la Regla A. Verificó contra `h` el ideal de 31 de ellas.
Esos ideales usan 5 puntos, base 25 y desvíos 0, 1, 2, 4 y 8.

**Alcance** (`exp_regla_lex.py`, semilla 3). La columna central cuenta las instancias con algún primer centro sin terna dañina.

| Familia | Instancias | Con primer centro sin terna dañina | Regla A anida con algún primer centro |
|---|---:|---:|---:|
| Fano | 3.000 | 2.407 | 3.000 |
| AG(2,3) | 2.000 | 1.705 | 2.000 |
| Catálogo de 5 a 8 | 2.000 | 1.936 | 2.000 |
| Catálogo de 9 | 1.500 | 1.429 | 1.500 |
| Restricciones de 10 a 12 puntos | 1.500 | 1.372 | 1.500 |
| Espacios al azar de 9 a 11 puntos | 1.500 | 1.393 | 1.500 |
| STS(13) | 1.500 | 1.286 | 1.497 |
| STS(15) | 1.000 | 866 | 993 |

- El Teorema 7 cubre 80 % a 97 % de los órdenes de pesos, según la geometría.
- Con terna dañina la Regla A anida en 56 % a 90 % de los primeros centros. No hay prueba para esos casos.
- La Regla A no alcanza siempre: 3 instancias de STS(13) y 7 de STS(15) no anidan con ningún primer centro.
- Fuera del régimen lexicográfico la Regla A falla aun sin terna: 1.447 de 4.729 primeros centros de Fano con modo `casi`.
- `exp_v4_lex.py` buscó con R1, `G` primero y medios libres. Halló pila en 13.110 de 14.000 primeros centros de Fano.
  En AG(2,3) halló pila en 2.603 de 2.700. Toda instancia probada tiene pila con algún primer centro.

**Qué queda en este régimen.** Las ternas dañinas. Dos hechos ayudan:

- dos transiciones seguidas no tienen terna las dos: dos puntos están en una sola recta;
- la terna del primer piso se evita. Basta que `p` no sea colineal con los dos puntos más pesados de `N − p`.

En una terna dañina, los dos pisos comparan prefijos de igual tamaño. Vienen de dos particiones distintas.
El bloque del punto más pesado ya no decide. Probé varios órdenes para esos dos pisos. Ver `AQUI/INTENTOS.md`, sección 10.

### 5.5 Proposición 4: borrar una recta primero

**Proposición 4.** Suponé (CI). Sea `{p, q, x_0}` una recta de 3 puntos. Sea `Y = N − {p, q, x_0}`.
Suponé esto para cada punto `y` de `Y`: las rectas `py`, `qy` y `x_0 y` tienen 3 puntos.
Los tres centros inducen emparejamientos perfectos `B`, `C` y `D` de `Y`.
Tomá el orden de borrado `p, q, x_0`. Tomá los pisos `({q, x_0}, B_1, …, B_c)`, `({x_0}, C_1, …, C_c)` y `(D_1, …, D_c)`.
Las dos primeras transiciones anidan exactamente cuando, para todo `j`,

```
ε(B_1 ∪ … ∪ B_j) ≤ ε(C_1 ∪ … ∪ C_j) ≤ ε(D_1 ∪ … ∪ D_j).
```

Los pesos de `p`, `q` y `x_0` no intervienen.
Los órdenes existen si las masas de `B` mayorizan a las masas de `C`. También existen si las masas de `D` mayorizan a las de `C`.

*Prueba.* Primera transición. Los tamaños inferiores son pares. El prefijo superior `{x_0} ∪ C_1 ∪ … ∪ C_j` tiene tamaño impar.
Por el Lema 3a solo sirve `T = {q, x_0} ∪ B_1 ∪ … ∪ B_j`. La condición es `ε(C_1 ∪ … ∪ C_j) ≥ ε(B_1 ∪ … ∪ B_j)`.
Segunda transición. Ahí el centro es `x_0` y `G = {x_0}`. Los tamaños inferiores son impares.
El prefijo `D_1 ∪ … ∪ D_j` tiene tamaño par. Solo sirve `T = {x_0} ∪ C_1 ∪ … ∪ C_j`.
La condición es `ε(D_1 ∪ … ∪ D_j) ≥ ε(C_1 ∪ … ∪ C_j)`.
Mayorización. Los tres vectores de masas suman lo mismo. Ordená `B` creciente y `D` decreciente.
Suponé que `B` mayoriza a `C` y ordená `C` creciente. Sus sumas parciales superan a las de `B` y no pasan del promedio.
Las sumas parciales de `D` decreciente no bajan del promedio. Si `D` mayoriza a `C`, ordená `C` decreciente. ∎

Vale en un sistema de Steiner. Muestra el mecanismo "en fase": sin sueltos, el peso del centro no cuenta.
No encadena: desde el cuarto centro aparecen sueltos y la fase se rompe.

### 5.6 Lema 5: criterio de una pila de líder

Sea `σ` una permutación y sean `s < t`. Sea `O_s(t)` el conjunto de puntos `z_b` con `b > t` que cumplen esto:
`z_b` es colineal con `z_s` y con algún `z_a`, `s < a ≤ t`.
`O_s(t)` es el *voladizo* del piso `s` en el tiempo `t`. Sea `A(i, t) = a(z_i) + … + a(z_t)`.

**Lema 5.** El prefijo del piso `s` leído hasta el tiempo `t` es `{z_(s+1), …, z_t} ∪ O_s(t)`. Su masa es `ρ_s(t) = A(s+1, t) + a(O_s(t))`.
El piso `s+1` está anidado en el piso `s` exactamente cuando vale esto.
Para cada `t ≥ s+2` con prefijo superior propio existe `t′` con prefijo inferior propio y

```
0 ≤ ρ_s(t′) − ρ_(s+1)(t) ≤ a(z_(s+1)).
```

Basta que `a(O_s(t)) ≤ a(O_(s+1)(t)) ≤ a(O_s(t)) + a(z_(s+1))` para todo `t`.

*Prueba.* Un bloque entra en el orden de líder cuando aparece su primer punto.
El prefijo leído hasta `t` reúne los bloques con algún punto en `z_(s+1), …, z_t`.
Sus puntos son esos y los compañeros que están después de `t`. Eso es el voladizo.
La condición es la definición de anidamiento. Para la suficiencia tomá `t′ = t`.
Ahí `ρ_s(t) − ρ_(s+1)(t) = a(z_(s+1)) + a(O_s(t)) − a(O_(s+1)(t))`.
Si el prefijo inferior en `t` es todo el piso, el voladizo inferior es máximo. Por la hipótesis el superior también es todo el piso. ∎

La condición suficiente es demasiado fuerte. Obliga a `a(O_s(t)) ≤ a(O_(t−1)(t))`, que es el peso de un punto como máximo.
Las permutaciones buenas reales usan `t′ ≠ t` (`ver_alineacion.py`).

## 6. Esquemas de inducción probados (tarea 2)

La consigna pide un enunciado inductivo. Probé estos esquemas. Los detalles están en `AQUI/INTENTOS.md`.

1. **Clase cerrada hacia arriba.** Buscar una clase de órdenes cerrada en un paso. Debe tener órdenes del primer piso.
   "Vivo" es cerrada por definición. No hallé una descripción explícita: E1, Em, E2m, TB, A1 y sus uniones no son cerradas.
   Causa: "vivo" depende de todos los pisos siguientes.
2. **Agregar un piso abajo con hipótesis sobre un orden.** La hipótesis da un orden vivo del piso de arriba. Su medio es desconocido.
   El piso nuevo debe cubrirlo. Prescribir solo las puntas del orden de arriba no alcanza.
3. **Cadenas universales (sección 4).** Los pisos nuevos cubren todos los órdenes del piso de arriba. Entonces la hipótesis de arriba es solo FC.
   Es el único esquema sin contraejemplo. Los Lemas 1 y 1′ son sus casos probados.
4. **Inducción sobre la permutación.** Armar `σ` desde la cola con una regla. Ninguna regla sin retroceso funciona siempre.
5. **Pesos casi iguales.** El Lema 3 reduce el anidamiento a déficits y fases.
   La Proposición 4 resuelve las dos primeras transiciones de un sistema de Steiner. Falta controlar la fase cuando aparecen sueltos.
6. **Régimen lexicográfico.** Es el único esquema que dio un teorema: el Teorema 7. La inducción es piso por piso con R1.
   El invariante es local: el bloque del punto más pesado va primero y el del segundo va último.

## 7. Qué falta para UC

- **Nivel 1 con tres pares o más.** Falta una condición como la del Lema 1′. Debe usar la partición superior.
- **Nivel 2 y nivel 3.** Falta un argumento para los casos sin `q` universal.
  Ejemplo de nivel 2: Fano con pesos `(19, 3, 9, 4, 16, 13, 8)` y primer centro 0.
  Ahí los dos puntos más pesados de `N − p` comparten bloque. Las cadenas `(0, 4, 5)` y `(0, 5, 4)` borran esa recta y son universales.
- **Cota del nivel.** No sé si el nivel está acotado. El máximo medido es 3. Las geometrías medidas tienen 15 puntos como máximo.
- **Pista: discrepancia de intervalos.** Fijá un orden superior. Cada par inferior queda partido durante un intervalo de tiempos.
  El orden inferior coloca el par al entrar su primer punto o su segundo punto.
  La primera opción suma la masa del punto que falta. La segunda resta la masa del punto que entró.
  El anidamiento pide que la suma firmada quede siempre en una ventana de ancho `τ`.
  Es un problema de discrepancia sobre intervalos. Con pesos casi iguales, el conteo de puntos siempre se puede equilibrar.
  Queda la comparación de desvíos. Esta pista no está probada.
- **El cubrimiento punto a punto no alcanza.** Cada unión de bloques superiores puede tener su unión inferior y fallar el orden.
  En Fano pasa en 7.145 de 42.000 pares `(p, q)` (`exp_uc_puntual.py`).

## 8. Qué falta para T3 (tarea 3)

**Clase probada.** T3 vale en estos casos:

- algún orden R1 cumple la hipótesis (H) de `R3`: dos bloques pesados por piso como máximo (Teorema B);
- `N` se reduce a un caso anterior quitando puntos colgantes. El caso anterior debe admitir el primer centro de los Corolarios 1, 2 y 3;
- `N` tiene 9 puntos como máximo (Teorema 2 del `RESULTADO.md` de la carpeta base);
- los pesos son casi iguales con desvíos superincrecientes. Algún primer centro evita las ternas dañinas (Teorema 7).

**Caso abierto exacto.** `N` tiene 10 puntos o más y rectas de 3 puntos como máximo. Ningún punto colgante la reduce.
Todo orden R1 tiene un piso con tres bloques pesados o más.
Incluye los pesos casi iguales con tres rectas de 3 puntos por cada punto.

**Qué alcanza con probar.** Cualquiera de estas hipótesis implica T3. Ninguna falló:

- UC: desde todo primer centro hay una cadena universal de nivel acotado. Es la más local: habla de pocos pisos;
- FC: todo punto sirve de primer centro, con orden de borrado libre;
- V2: existe una pila con el centro siguiente siempre en el primer bloque;
- L: existe una permutación buena.

**Qué no sirve como hipótesis de inducción.** Todo lo marcado como falso en la sección 0.
Ninguna clase simple de órdenes del primer piso está siempre viva. TB es la excepción, en la evidencia.
TB no cubre los pesos casi iguales.

## 9. Reproducción

Desde `AQUI`:

```
python3 exp_fc.py cat 6000 2                 # FC; familias cat, fano, ag23, sub
python3 colinas_fc.py ag23 150 300 2         # ascenso de colinas contra FC
python3 exp_fc2.py fano 2000 5               # dos primeros centros prescritos
python3 exp_uc_k.py ag23 2000 3              # UC: niveles de cadena universal
python3 exp_uc_sts.py sts13 60 2 casi,casi2,ancho,perm,geo,u12,pocos,u5 3 2   # UC en STS(13)
python3 colinas_uc.py ag23 60 120 1          # ascenso de colinas contra UC
python3 cruce_uc.py fano 300 1               # cruce de dos programas para el nivel 1
python3 ver_cadenas.py fano 1500 1 casi,perm,ancho,u12,geo,pocos   # cadenas de nivel 2
python3 exp_cubrimiento_universal.py fano 1500 1   # nivel 1 y centro universal
python3 verif_lemas.py 4000 1                # fuerza bruta de los Lemas 1 y 1'
python3 exp_tres_pares.py 6000 1             # tres pares por patron de rangos
python3 exp_todo_orden.py cat 300 1          # ordenes vivos y ordenes que admiten
python3 exp_todo_orden.py fano 400 30 casi   # lo mismo por modo de pesos
python3 exp_e1_grande.py ag23 400 2          # clases E1 y Em
python3 exp_valle.py ag23 6000 4 6           # clases E2m y Valle
python3 contraejemplo_E1.py                  # contraejemplos a E1 y a Em, dos programas
python3 exp_tb.py ag23 6000 5 6 ancho,geo,pocos,perm,u12,u5      # clase TB
python3 exp_tb_cierre.py ag23 400 1 ancho,geo,pocos,perm,u12,u5  # cierre de TB
python3 exp_clases.py fano 2500 18           # cierre de varias clases
python3 exp_variantes.py fano 6000 21        # V2, V3 y V4
python3 exp_lider.py ag23 300 20             # pilas de lider, busqueda completa
python3 exp_lider_libre.py sts15 1500 2      # pilas de lider en geometrias grandes
python3 exp_lider_r1.py fano 3000 9          # regla (p, resto decreciente)
python3 exp_lider_reglas.py ag23 600 11      # reglas con 1, 2 o 3 puntos libres
python3 exp_voraz_cola.py ag23 300 14        # regla voraz desde la cola
python3 verif_h.py 400 2                     # ideales contra h
python3 exp_regla_lex.py sts13 1500 3        # Teorema 7 con la Regla A; familias fano, ag23, cat, cat9, sub12, azar11, sts13, sts15
python3 exp_teo7.py sts13 1000 1             # Teorema 7 con el medio de cada piso al azar
python3 exp_teo7b.py sts13 1000 1            # regla ampliada para pisos sin pares
python3 verif_regla_lex.py cat 600 4         # verificacion aparte e ideales contra h
python3 exp_v4_lex.py fano 2000 1            # busqueda completa con R1 y G primero
```

`correr_lider.sh` lanza las corridas largas. La variable `COLA` puede traer el prefijo de la cola de la Mac.
Requisitos: Python 3.9 o posterior. Los programas importan `avances-2026-11-28/estrategia`, `avances-2026-11-28/casi-iguales` y `R3`.
