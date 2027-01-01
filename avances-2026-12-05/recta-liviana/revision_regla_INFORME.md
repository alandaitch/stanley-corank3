5 de diciembre de 2026. Revisor: Claude Sonnet 5.5 (Anthropic), sesión separada, a pedido de Alan Daitch. Ningún humano revisó este texto.

# Revisión adversarial de `regla_INFORME.md`

Carpeta: `avances-2026-12-05/recta-liviana/`. Todos los programas son míos: prefijo `revision_regla_`. No leí `regla_reglas.py` hasta terminar mi implementación de R2. Después lo leí para comparar.

## 0. Veredicto

| Ítem | Veredicto |
|---|---|
| Teorema TP (§5.1), la prueba | Correcto |
| TP, las "Lecturas" sobre `tmin` y `diag_tmin` | Incorrecto en dos frases (§3.1) |
| Lema de bordes (§5.2) | Correcto con reparos |
| Lema AE (§5.3) | Correcto con reparos |
| Corolario AE1 | Correcto |
| PREV (§5.4) | Correcto con reparos: "Probado" dice más que su base |
| Regla R2: definición (§1 y §3) | Definida sin ambigüedad real. Seis imprecisiones de redacción |
| Regla R2: enunciado | Sin fallas en 4.350.000 instancias con `|R| ≤ 5` |
| Control negativo | El control detecta fallas en todas las pruebas |

Mi implementación desde el texto coincide con la del autor. No hay diferencia material.

## 1. Números exactos de mis controles

Motor propio en `revision_regla_lib.py`. Arma las composiciones de cada etapa desde las definiciones. Chequea el Lema 4 por cortes. Lo chequea otra vez por el Lema de núcleos. Chequea `(F)` por su definición.

**Sanidad del motor.** 12.000 pares (instancia, `ω` al azar). Cortes y núcleos coinciden en los 12.000. Con `(F)` hubo 726 casos y los 726 pasan el Lema 4.

**Teorema TP** (3 semillas, `revision_regla_tp_s*.log`).
- 6.000 instancias con (TP1) y (TP2), con `k` de 3 a 10. Solo 293 tienen alguna fusión. Cada instancia con 3 órdenes topológicos al azar: 18.000 órdenes. `(F)` vale en los 18.000. El Lema 4 vale en los 18.000.
- 3.000 instancias más con al menos una fusión obligada (de 1 a 5 fusiones, `k` de 4 a 12). Falla: 0 de 3.000.
- Negativo 1: (TP) falla y `ω` al azar. `(F)` falla en 8.644 de 8.754. El Lema 4 falla en 6.276.
- Negativo 2: (TP) vale, pero `σ` creciente. `(F)` falla en 2.660 de 2.660.
- Negativo 3: (TP) vale, pero `ω` no extiende `≺`. `(F)` falla en 3.321 de 3.366.

**Lema de bordes.**
- 18.000 pares (instancia, `ω` al azar), sin hipótesis, `k` de 3 a 8. 5.819 son anidadas. El criterio del lema y el Lema 4 directo coinciden en los 18.000. Discrepancias: 0.
- "Clase pegada": 64.520 clases con exceso bajo la hipótesis y `σ` decreciente. Vale `e ≤ a(u) ≤ min R` en todas. Violaciones: 0.
- Negativo: con `σ` no decreciente, 85.838 clases con exceso. En 27.574 vale `e > a(u)`.

**Lema AE** (5 semillas, `revision_regla_ae_s*.log`). `N''` con `k` de 3 a 7. Su pila sale de mi búsqueda local con el Lema 4 exacto.
- 4.000 pilas armadas con la construcción del lema. Pasan el Lema 4 directo: 4.000. Fallas: 0.
- De esas 4.000, 3.587 no cumplen `(F)`. El lema sirve con pilas exactas, no solo de tipo `(F)`.
- Hubo lugares virtuales en los `b_s` en todas las semillas.
- Negativo 1, bloque `B` al revés: fallan 3.411 de 4.000.
- Negativo 2, `a(e)` mayor que algún `a(r_i)`: fallan 3.687 de 4.000.
- Negativo 3, `e` no privado: fallan 2.399 de 3.784.

**Corolario AE1** (5 semillas). `e` privado y el más liviano. Anfitriones a lo sumo `a(e)`. 3.000 instancias, con la pila de `N''` hallada en todas. Las 3.000 pilas armadas pasan el Lema 4 directo. Fallas: 0. Negativo (`e` más pesado): fallan 2.645 de 3.000.

**PREV** (`revision_regla_prev.log`). Busco `ω` con `(F)` por búsqueda en profundidad, sin los programas de `INS` ni de `HOM`.

| Caso | Instancias | Con `(F)` |
|---|---|---|
| G1 (una fusión de 2 rectas), `k` de 4 a 9 | 500 | 500 |
| G2 (a lo sumo 2 fusiones de 2 rectas), `k` de 4 a 8 | 500 | 500 |
| D, `m = 2`, `k` de 8 a 9 | 150 | 150 |
| D, `m = 3`, `k = 12` | 30 | 30 |
| RH7, pesos iguales, `k` de 4 a 6, cada primer punto | 400 | 400 (todos los primeros puntos sirven) |
| RH7, pesos iguales, `k = 7` | 120 | 120 |

Cada `ω` hallado pasa `(F)` por definición y el Lema 4 con pesos de `L` al azar. Control fuera de PREV: emparejamientos al azar, pesos distintos, `k` de 6 a 7. Sin `(F)` en 85 de 200.

**Conteos de cámaras** (`revision_regla_conteo.log`). Con el orden de la cámara fijo, las cámaras son las configuraciones rotuladas.
- `k = 5`: 12.350 configuraciones. Por fusiones: 1.024, 3.840, 4.800, 2.320, 360 y 6. Coincide con el informe.
- `k = 3` y `k = 4`: 8 y 125. Coincide.
- (TP1) y (TP2) valen para algún `r_1` en 2.560 cámaras: 1.024, 1.280 y 256. Coincide con el informe.

**Regla R2, desde el texto** (`revision_regla_r2.py`, registros `revision_regla_r2_*.log`).
Pesos de `R` enteros en siete regímenes: iguales, de 1 a 3, de 1 a 12, de 1 a 60, casi iguales, geométricos y de dos valores. Empates frecuentes. Anfitriones iguales a la cota, iguales a 1 o al azar bajo la cota. Libres de peso 1 hasta 10 veces la cota. Siempre `|L| ≥ 2`.

| `k` | Instancias | Configuraciones | Sin pila con `r_1` cualquiera | Sin pila con `r_1` entre los 4 más pesados |
|---|---|---|---|---|
| 2 | 6.000 | las 2 | 0 | 0 |
| 3 | 24.000 | las 8 | 0 | 0 |
| 4 | 375.000 | las 125 | 0 | 0 |
| 5 | 3.705.000 | las 12.350, 300 vectores de pesos cada una | 0 | 0 |
| 2 a 5, etiquetas permutadas, desempates al azar en la mitad | 240.000 (60.000 por `k`) | al azar | 0 | 0 |

Total: 4.350.000 instancias. Fallas: 0. Cada decisión de una de cada 37 o 41 instancias se repitió con el Lema de núcleos. Unas 117.000 decisiones. Discrepancias: 0.

Cuánto alcanza cada elección de `r_1` con `k = 5` (3.705.000 instancias):
- `r_1` el más pesado: no alcanza en 41.668 instancias, en 1.502 configuraciones. El informe dice 1.505 cámaras.
- `r_1` entre los 2 más pesados: no alcanza en 12.841 instancias, en 608 configuraciones. El informe dice 638.
- `r_1` entre los 3 más pesados: no alcanza en 123 instancias, en 32 configuraciones. El informe dice 36.
- `r_1` entre los 4 más pesados: alcanza siempre.
- Mis cifras son cotas inferiores, porque muestreo. Concuerdan con las del informe.
- Con `k ≤ 4`, `r_1` el más pesado alcanza siempre (405.000 instancias). Coincide con el informe.

Cada regla sola, `k = 5`, `r_1` cualquiera, 150 vectores por configuración (`revision_regla_solo.log`): `tmin` sola falla en 456 configuraciones. `diag_tmin` sola falla en 3. R2 falla en 0. El informe dice 651 y 6 cámaras. Mis cifras son cotas inferiores.

Ejemplo con `r_1` en el 4.º lugar (`revision_regla_ejemplos.log`): pesos de `R` = (31, 31, 30, 29, 28), fusiones `{01, 34}` y `{04, 13}`. Con `r_1` entre los 3 más pesados no hay pila. Sirve el 4.º más pesado, con `diag_tmin`.

## 2. Control negativo

Con `|R| = 6` y `|R| = 7` la regla falla, como dice el informe.

| Muestra | Sin pila con `r_1` cualquiera | Con `r_1` en los 4 más pesados |
|---|---|---|
| `k = 6`, al azar, 3.000 | 2 | 17 |
| `k = 7`, al azar, 3.000 | 28 | 75 |
| `k = 8`, al azar, 3.000 | 127 | 270 |
| `k = 6`, patrones densos, pesos casi iguales, 2.000 | 8 (0,4 %) | 20 |
| `k = 7`, ídem, 2.000 | 49 (2,5 %) | 127 |
| `k = 8`, ídem, 2.000 | 200 (10,0 %) | 341 |

- Por régimen de pesos, `k = 7`, patrones densos, 1.500 instancias cada uno: pesos casi iguales (20 a 23) fallan 11,1 %. Enteros de 1 a 40 fallan 1,3 %. De 1 a 9 fallan 0,1 %. Tres valores (3, 7, 30) fallan 0 %. Confirma el "casi iguales" del informe.
- Fuera de la hipótesis, `k = 5`, anfitriones hasta 3 veces el punto más liviano: sin pila en 325 de 4.000. Con `k = 4`: 111 de 4.000.
- `r_1` fijo en el más pesado, `k = 5`: sin pila en 68 de 4.000.
- Orden `ω` al azar, `k = 5`, `r_1` cualquiera: sin pila en 117 de 2.000. Regla `tmax`: 8 de 2.000. `tmin` al revés: 2 de 2.000.
- Las dos últimas cifras son bajas porque la hipótesis liviana deja muchos órdenes válidos. El control fuerte es el de `r_1` fijo y los de TP y AE de §1.

## 3. Errores e imprecisiones, con la corrección sugerida

### 3.1 TP, "Lecturas": dos frases son falsas con fusiones

El texto dice: "Las reglas `tmin` y `diag_tmin` son esas dos extensiones lineales, con cada lugar fusionado puesto en su representante. Cuando una fusión rompe (TP1) o (TP2), la regla viola `(F)`."

Primera parte. Con fusiones, las reglas no son extensiones de `≺`. Contraejemplo con `k = 5`, pesos de `R` (10, 9, 8, 7, 6) y una fusión `{(1,4), (3,5)}` en posiciones de `σ`.
- (TP1) vale: `s_2 − s_1 = 2 > t_2 − t_1 = 1`. (TP2) vale.
- `tmin` pone el lugar fusionado en la clave de `(1,4)`, o sea `(−4, 1)`.
- Pero `(3,5) ⊏ (4,5)`. El lugar fusionado debe ir antes que el lugar de `(4,5)`, que tiene clave `(−5, 4)`.
- `tmin` los pone al revés. `(F)` falla. El Lema 4 igual vale con anfitriones de peso 1.

Cifras con `k = 5` (123.500 ternas configuración, `r_1`, pesos):
- (TP) vale en 16.000 ternas. `tmin` cumple `(F)` en 10.240 y lo viola en 5.760. `diag_tmin` cumple `(F)` en las 16.000.
- Con `k = 6` al azar (48.000 ternas): (TP) vale en 16.142. `tmin` viola `(F)` en 998. `diag_tmin` la viola en 459 y no extiende `≺` en 508.

Segunda parte. "Cuando (TP) falla, la regla viola `(F)`." Vale para `tmin` en mi muestra: 0 excepciones en 139.358 ternas. No vale para `diag_tmin`. Con `k = 5`, (TP) falla y `(F)` vale en 14.227 de 107.500 ternas. Con `k = 6`, en 1.187.

Corrección sugerida:
- Cambiar la frase por: "Sin fusiones, `tmin` y `diag_tmin` son extensiones lineales de `⊏`".
- Agregar: "Con fusiones, el representante puede romper `≺`; TP vale para cualquier orden topológico de `≺`, pero no para `tmin`".
- Borrar "la regla viola `(F)`". TP es suficiente, no necesaria.

Tampoco está respaldada la frase "Lo que la salva es la holgura del criterio exacto con anfitriones livianos". Para `diag_tmin`, `(F)` vale muchas veces sin (TP) y sin usar la holgura. Marcarla como conjetura.

### 3.2 §2: error de cifra

El informe dice: "Solo `4.115` de `86.369` construcciones de `k = 5` son cebolla". Las construcciones de `k = 5` son 90.484. Las 86.369 son las que no son cebolla. Cifra correcta: 4.115 de 90.484 (4,5 %).
Verifiqué con mi recuento propio del paquete (`revision_regla_paquete.log`): 90.806 construcciones en total, 90.484 con `k = 5`. También coinciden 46.222 con la forma "primero libre, resto en el orden" (50,9 %) y los cinco conteos del primer punto.

### 3.3 Lema de bordes: reparos

- La prueba y el enunciado son correctos. Los comprobé en 18.000 casos y por la derivación a mano.
- "Clase pegada": la desigualdad `e ≤ a(u)` usa `a(r_t) ≤ a(r_{s+1})`. Eso exige `σ` decreciente después de `r_1`. El texto dice solo "con la hipótesis liviana". Agregar "y `σ` decreciente". Sin eso es falso (27.574 de 85.838 clases).
- Aclarar que los pesos son enteros, o dejar el intervalo abierto. El Lema de núcleos de `RF` §6.11 está escrito para enteros. Con reales vale lo mismo con el intervalo abierto.

### 3.4 Lema AE: reparos

La construcción y las cuatro transiciones son correctas. Detalles de redacción:
- Caso "su borde está dentro de `ω''`": un borde de `ω''` puede tener `f''_{s+1}(q) = 0`. Pasa si los primeros lugares de `ω''` tienen masa cero. Entonces `l' = c`. Ese caso no es ni "dentro de `B`" ni "el que separa `B` de `ω''`" como borde, pero sí como valor. Escribir "si `l' = c`, tomar `l = c`".
- "Menor que la masa total porque `L''` pesa algo": decir que `L''` tiene al menos 2 puntos con peso positivo.
- La hipótesis `a(e) ≤ a(r_i)` solo se usa para `2 ≤ i ≤ k − 1`. El enunciado ya lo dice bien. No hace falta nada sobre `r_1`.
- Mis controles negativos muestran que cada hipótesis cuenta: bloque `B` en orden, `a(e)` liviano y `e` privado.

### 3.5 AE1

Correcto. Nota menor: la reducción baja de `k` a `k − 1` con la condición de `L''` en cada paso. Con varios puntos livianos empatados, alcanza que uno sea privado.

### 3.6 PREV: "Probado" dice más que su base

- G1, G2, D y RH7 dan `(F)` con un `ω` fijo. Mi control lo confirma en 1.700 instancias. Y `(F)` no mira los pesos de `L`. La conclusión es correcta.
- La base no es "probado" en el sentido del informe. G2 usa tablas por cómputo. RH7 es una búsqueda exhaustiva por cómputo. D tiene una revisión de otra IA. Ningún humano revisó nada.
- Las tres familias infinitas de `HOM` §6.1 no las verifiqué. Solo cito su estado.
- Con pesos iguales, `σ` es una permutación cualquiera. En una primera versión de mi control usé solo `σ = (r_1; resto por índice)`. Con `k = 7` fallaron 3 de 120 patrones. Con todas las permutaciones, 0 de 120. El texto de PREV no dice que RH7 elige `σ` entre todas.
- Sugerencia: escribir "Reducción a G1, G2, D y RH7, con sus estados" y no "Probado".

### 3.7 R2: imprecisiones de redacción

Mi implementación sale del texto sin preguntas. Estas son las imprecisiones, ordenadas por importancia.
1. **Desempates.** El texto dice "el orden de los empatados es el de los índices". Una instancia no tiene índices canónicos. Basta cualquier orden estricto que refine los pesos. Mis corridas con desempate al azar dan 0 fallas. Escribirlo así.
2. **"Los 4 más pesados" con empates.** Con un empate en el 4.º lugar, el conjunto depende del desempate. Vale con cualquier desempate (misma evidencia). Decirlo.
3. **§0 y §3 no coinciden.** La tabla de §0 enuncia R2 sin la restricción de `r_1`. El Teorema de §3 la tiene. Escribir el enunciado de §3 en las dos partes.
4. **`k ≤ 4`.** "Los 4 más pesados" son todos los puntos. En ese caso alcanza el más pesado. Agregarlo.
5. **Lugares virtuales.** El texto de §1 los define por referencia a `RF` §6.12. Conviene repetir: son lugares de peso 0 con su único par. Se ordenan por la clave de ese par. Los puntos libres van primero.
6. **Representante.** "El menor `t`, y entre esos el menor `s`". Con `R` en posición general los pares de un lugar son disjuntos. El empate en `t` no ocurre. La frase sobra y no daña. Las claves se ordenan de menor a mayor. Falta decirlo, pero el ejemplo lo aclara.

Comparación con `regla_reglas.py`, leído después de implementar: coincide. Mismo representante, mismas claves, libres primero. El orden de `σ` en `regla_exacta.py` es el de la cámara con `r_1` primero. Coincide con el texto.

## 4. Afirmaciones que dicen más que su evidencia

1. **§5.1, "Lecturas".** Ver §3.1. Dos frases incorrectas.
2. **§0 y §3, "Probado por cómputo" para R2.** La evidencia es `unsat` de z3 en 12.483 cámaras de `k` de 3 a 5. Nadie revisó esos programas. El Teorema dice `1 ≤ |R| ≤ 5`. `k = 1` y `k = 2` no están en las 12.483. Son triviales. Mi control cubre `k = 2`.
3. **§0, "R2 falla en un 6 % y un 12 %".** Esas tasas son de su muestreador, no de la regla. Con mis muestras: `k = 7` falla entre 0,9 % y 3,1 %. `k = 8` entre 4,2 % y 10 %. Decir "en muestras densas con pesos casi iguales".
4. **§4, "una cota que baja con `k` sí parece alcanzar".** La base son 150 muestras con `k = 10` y una sola cota. Es conjetura.
5. **§5.4, PREV.** Ver §3.6.
6. **§2, "los `ω` no tienen estructura visible".** Se apoya en la distancia a unas pocas reglas. No descarta estructura.
7. **§5.2 y §5.1, frases de novedad.** "Es la forma exacta de la idea de `RF` §7" y "No lo hallé escrito en el repositorio". No las puedo comprobar.

Lo que sí resiste mi revisión: la prueba de TP, el Lema de bordes, el Lema AE, AE1, el enunciado de R2 con `|R| ≤ 5` y los conteos 12.350, 2.560 y 1.024 / 1.280 / 256. También las cifras de §3 de la tabla de cámaras sin cubrir, que mi muestreo reproduce como cotas inferiores.

## 5. Lo que no pude verificar

- Que el `unsat` de z3 cubra toda cámara con todos los pesos reales. Mi muestreo es enteros, no prueba. 4.350.000 instancias sin falla no es una prueba.
- La corrección de `formula_pila` y de los programas de `cubrimiento`. No los leí.
- Las tres familias infinitas de `HOM` §6.1 y las pruebas de G1, G2, D y RH7. Solo verifiqué sus consecuencias por búsqueda, hasta `k = 12`.
- El Teorema D para `m ≥ 4`. El caso `m = 3` solo con 30 instancias.
- Los resultados de §6 y §7 del informe: `ult`, `topo`, órdenes de `HOM`, funcionales lineales, "una fusión sola". No los repetí.
- Las cifras de §4 con `FACTOR` y las del muestreo con `k` de 6 a 8. Mis muestreadores son otros. Solo confirmo el orden de magnitud.
- Las cifras exactas de cámaras sin cubrir por regla sola (651, 59, 6). Muestreo da cotas inferiores.
- Que los programas del autor implementen el texto en las partes que no leí (`regla_lib.py`, `regla_control.py`, `regla_sanidad.py`).
- La novedad respecto de la literatura o del repositorio.

## 6. Archivos creados

Programas: `revision_regla.py` (índice y unión de registros), `revision_regla_lib.py`, `revision_regla_tp.py`, `revision_regla_ae.py`, `revision_regla_prev.py`, `revision_regla_r2.py`, `revision_regla_conteo.py`, `revision_regla_lecturas.py`, `revision_regla_solo.py`, `revision_regla_paquete.py`, `revision_regla_ejemplos.py`, `revision_regla_correr_r2.sh`, `revision_regla_correr_resto.sh`.
Registros: `revision_regla.log` (todos juntos) y `revision_regla_*.log` (uno por corrida).
Informe: `revision_regla_INFORME.md`.
