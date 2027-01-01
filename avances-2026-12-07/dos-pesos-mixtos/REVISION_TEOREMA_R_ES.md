# Revisión independiente de los Teoremas R-es y R-ew

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

Revisé [TEOREMA_R_ES.md](TEOREMA_R_ES.md) completo. Leí este contexto:

- [SEGMENTOS.md](SEGMENTOS.md), §1 a §3 y §8: reglas, DS′, Teorema S y Teorema P;
- [TEOREMA_R.md](TEOREMA_R.md), §1 a §3: hipótesis R, acceso y Lema E;
- [TEOREMA_P_MAS.md](TEOREMA_P_MAS.md), §2, §3 y §7: estados, tipos y última columna.

No leí `segmentos/reduccion_es.py` ni sus registros. Escribí mis programas desde el texto. Incluyen el Lema E, el último par designado, la cadena y el arreglo. También el armado y un verificador propio. Usé como cajas negras:

- `segmentos/p_mas.py` (Teorema P+) y `segmentos/par_constructivo.py` (Teorema P);
- las hipótesis de `segmentos/reduccion_r.py` y `segmentos/r_prima.py`;
- `barrido.factible` (modelo por punto) y `ds_alineada.verificar`;
- `ds_prima.construir2` y `ds_prima.resolver2` (z3).

Mis programas y registros están en [revision_r_es/](revision_r_es/).

El pedido excluía los marcadores de cobertura, tablas y faltantes. El autor los completó durante la revisión. No los reviso como texto. Comparo sus cifras con las mías (§4). O11 suma un dato a la §6.

## 1. Veredicto

**Los dos teoremas valen en lo que usa el Corolario. Una frase del enunciado de R-es es falsa. El Lema de orden no cubre su único uso.**

- El Teorema R-ew vale como está. Toda cuadrícula de R-ew es una solución de DS′.
- El Teorema R-es da una cuadrícula con las conclusiones del Teorema S. Con $h^* \le 1$ es una solución de DS′.
- **Error (O1).** Con $h^* \ge 2$ la cuadrícula no es de DS′. La frase "DS′ tiene solución con la cadena es" es falsa. El vector $(5, 4, 3, 2, 0, 1)$ cumple R-es. DS′ no tiene solución con $es = 1$ para él.
- **Hueco (O2).** El Lema de orden parte de una solución de DS′. Con la cadena es y $t = 0$, DS′ fuerza $h = 0$ en el último par. El lema no llega a la cuadrícula del paso 7. Su prueba local vale igual. Hay que enunciarlo para cuadrículas.
- El Corolario vale. Para Stanley, el Teorema S usa solo sus conclusiones 1 a 4 y el conteo.
- La cobertura no usa el Lema de orden. Los 560 vectores cubiertos del residuo cumplen R-ew o R-es con $h^* \le 1$.
- No hay observaciones graves. O3 a O10 son menores o de redacción. O11 es de alcance.

Cifras clave:

- Armé 4.499.618 cuadrículas en los rangos de la tarea 2. Cada una pasó el verificador propio y `ds_alineada.verificar`. No hubo fallas.
- Reproduje cifra por cifra la primera tabla de la §5 de la nota. En la segunda coinciden todas las columnas que medí.
- El residuo de R y R′ tiene 599 vectores: 134 saturados y 465 con $\Delta \le 1$. R-es o R-ew cubren 560. Quedan 39, todos saturados.

## 2. Qué revisé

| Punto | Resultado | Control (§4) |
|---|---|---|
| Fórmula de $\operatorname{acc}_{es}$ (§1) | Correcta. La prueba omite la fila $3c + 6$ en un caso (O3). | Control 1 |
| Números $C^*$, $H^*$, $V^*$ y $\tau^*$ | Correctos. Salen del conteo de DS′. | Verificador propio |
| Lema de orden (§2) | Prueba local correcta. Su premisa no cubre el paso 7 (O2). | Versiones B |
| Paso 1: el resto | Correcto. (P\*) pide de más (O4, O5). | Controles 4, 7, 8 y 10 |
| Holguras $\Delta - z$ y $\Delta + 2 - z$ | Correctas. Falta escribir la cuenta de pesos (O8). | Control 5 |
| Paso 2: el par $Z^*$ | Correcto. | Control 2 |
| Paso 3: del resto a $Z^*$ | Correcto. Las citas no cubren dos clases de resto (O6). | Controles 2 y 9 |
| Pasos 4 y 5: la cadena y de $Z^*$ a $F$ | Correctos. | Controles 1 y 6 |
| Paso 6: conteo de DS′ | Correcto. | Verificador propio |
| Paso 7 | Correcto con $h^* \le 1$. Con $h^* \ge 2$ la cuadrícula queda fuera de DS′ (O1, O2). | §4.4 y §4.5 |
| Caso $n = 5$ de (P\*) | Correcto. La exclusión de $E \equiv 2$ puede ser más débil (O5). | Controles 7 y 10 |
| Celda $(n-2, m-1)$ del arreglo ew | Correcta. | Control 6 |
| §4: prueba de R-ew | Correcta. La lista de cambios está incompleta (O6). | §4.2 y §4.4 |
| Enunciados | R-ew correcto. La primera frase de R-es es falsa (O1). Sobran hipótesis (O9, O10). | §4.5 |
| Corolario | Correcto, con la redacción de O2. | — |

Detalle de dos puntos del pedido:

- **Regla de enfrentamiento del resto a $Z^*$.** La $L$ de $Z^*$ lleva $x^*/3$ ternas y a lo sumo una vertical. Sus filas $3b$ llevan $2a$, la $a$ de la vertical o el segmento. La fila $x^* + 1$ es el cero de la vertical. No es de la forma $3b$. Con $\nu^* = 4$ la fila $x^* + 3$ sería nula. Por eso hace falta $\nu^* \le 2$.
- **Regla de enfrentamiento de $Z^*$ a $F$.** La $R$ de $Z^*$ tiene $2a$ en las filas $3b$ con $b < x^*/3$. (F\*) pide que esas filas de $F$ no sean nulas. Es justo la definición del acceso. Sin (F\*), el verificador rechaza 11.411 cuadrículas (control 6).

## 3. Observaciones

Gravedad. **Grave**: invalida un teorema. **Media**: un enunciado falso o un paso sin prueba; la conclusión útil se salva. **Menor**: una hipótesis de más o un detalle de prueba. **Redacción**: forma. **Alcance**: lo que el resultado no cubre.

### O1 (error, media). Con $h^* \ge 2$, R-es no da una solución de DS′

Resultados dice: "Si vale la hipótesis R-es, DS′ tiene solución con la cadena es". La §1 agrega "salvo el orden del segmento del último par".

DS′ pide $t_k \in \{0, 1\}$ (SEGMENTOS, §2). La cadena es pide $h_{p-1} = t_{p-1}$. Luego el último par tiene $h \le 1$. Con $h^* \ge 2$, ningún orden del segmento da una solución de DS′.

**Contraejemplo.** Sea $(n, m, H, C, V, V_3) = (5, 4, 3, 2, 0, 1)$, con $\Delta = 3$. Está en el modelo por punto y cumple también R-ew. Cumple R-es solo con $Z^* = (1, 2, 0)$, con $F = (0, 1, 0)$ o $F = (0, 0, 2)$. La cuadrícula de R-es con $F = (0, 1, 0)$ es esta:

```
         col 0  col 1  col 2  col 3  col 4
fila 0     0     2a     w      0      a
fila 1     0     a      w      0      0
fila 2     0     0     w+a    w+a     a
fila 3     w     0      w      w      0
```

Pasa los dos verificadores. La columna 2 lleva el segmento $HHS$.

DS′ no tiene solución con $es = 1$ para este vector. La prueba:

1. Con $C = 2$ y $es = 1$ vale $s_0 + s_1 = 1$. La cadena pide $s_1 \ge 1$. Luego $s_1 = 1$ y $s_0 = 0$.
2. La cadena pide que $L_1$ termine en $S$. El arreglo ew pide que termine en $H$. Luego $ew = 0$ y $h_0 + h_1 = 3$.
3. La cadena pide $h_1 = t_1 \le 1$. Luego $h_0 \ge 2$.
4. El colgante $g_0$ pide $s_0 \ge 1$. El colgante $g_1$ pide $s_1 \ge 2$ con la cadena. Luego $g_0 = g_1 = 0$.
5. Con $g_\ell = 1$, la columna libre tiene altura 4 y solo la terna colgante: $3c + 3 = 4$. Es imposible. Luego $g_\ell = 0$ y la columna libre tiene altura 2.
6. La única terna pide una zona de altura $\ge 3$. Las zonas de $L_0$, $L_1$, $R_1$ y la columna libre miden a lo sumo 2. La de $R_0$ mide $4 - h_0 + t_0$. Llega a 3 solo con $h_0 = 2$ y $t_0 = 1$.
7. Entonces $h_1 = t_1 = 1$. La zona de $L_1$ mide 1 y lleva un cero en la fila 0.
8. La $2a$ de $R_0$ está en la fila 0 y enfrenta ese cero. Falla la regla de enfrentamiento.

z3 lo confirma (`ds_prima.resolver2` con $es = 1$ forzado). En los rangos de la tarea 2, 5.985 vectores cumplen R-es solo con $h^* \ge 2$. DS′ no tiene solución con $es = 1$ en 789 de ellos (§4.5). De los 789, 52 están en el modelo por punto, y los 52 cumplen R-ew.

El Corolario no cambia: usa la cuadrícula, no DS′.

Propuesta. En Resultados y en la §1: "hay una cuadrícula con las conclusiones del Teorema S. Con $h^* \le 1$ es una solución de DS′, con $t_{p-1} = h^*$". El cruce con `ds_prima.construir2` confirma esa última frase (§4.4).

### O2 (hueco, media). El Lema de orden no llega a la cuadrícula del paso 7

El lema empieza: "Sea una solución de DS′ y sea un par con $t = 0$ y sin colgante." Sea una solución de DS′ con la cadena es. Si su último par tiene $t = 0$, tiene $h = 0$ (O1). Su segmento es $S^{s}$. Reordenarlo no cambia nada. El lema nunca produce $H^{h^*} S^{s^*}$ con $h^* \ge 1$ y $t = 0$ en el último par.

- Con $h^* = 1$, la cuadrícula ya es de DS′, con $t_{p-1} = 1$. No hace falta el lema.
- Con $h^* \ge 2$, el paso 7 aplica el lema a una cuadrícula fuera de DS′.
- La prueba del Corolario dice "El Teorema S da Stanley". La parte Stanley del Teorema S está enunciada para soluciones de DS′.

La prueba local del lema no usa $h_{p-1} = t_{p-1}$. Revisé cada paso de esa prueba. Miré las filas de cada $S$ y de cada $H$. Miré los cuatro encuentros, la zona y las celdas de la cadena. Todo vale para la cuadrícula. Para Stanley, el Teorema S usa solo sus conclusiones 1 a 4 y el conteo. También vale.

Detalle de redacción. La frase sobre la última $S$ vale solo para el último par. El enunciado no lo dice.

Propuesta. Elegir una de estas dos:

1. Enunciar el lema para una cuadrícula armada con las reglas de DS′. Allí la cadena pide solo que $L_{p-1}$ termine en $S$. Agregar una frase al Teorema S. Para Stanley, usa solo sus conclusiones 1 a 4 y el conteo.
2. Restringir R-es a $h^* \le 1$. Entonces la cuadrícula es de DS′ y el lema sobra.

Costo de la opción 2 (§4.6). En los rangos de la tarea 2, 352 vectores cumplen R-es solo con $h^* \ge 2$. Ninguno cumple R-ew. Hay 285 en el modelo por punto, y todos cumplen R o R′. En el residuo, la restricción no pierde ningún vector. En estos rangos, el lema no agrega ningún vector del modelo.

Control. La versión B de cada construcción baraja el segmento de $Z^*$. También baraja los segmentos del resto con $t = 0$ y sin colgante. Las 2.249.809 cuadrículas B pasaron los dos verificadores.

### O3 (menor). $\operatorname{acc}_{es}$: falta la fila $3c + 6$ en el caso $(v, z) = (1, 1)$

Sea $(v, z) = (1, 1)$. La prueba dice que la fila $3c + 3$ es la $a$ de la cadena. No dice qué sigue. Allí vale $m = 3c + 5$, y la fila $3c + 6 = m + 1$ no existe. Luego el acceso es $\infty$. La fórmula es correcta. El control 1 la comparó con el recorrido directo en 1.981 columnas con cadena.

### O4 (menor). (P\*) no necesita $C^* \ge 1$

(P\*) pide $C^* \ge 1$ para citar el Teorema P, que pide $C \ge 1$. La construcción del Teorema P no usa esa cota. SEGMENTOS, §8, "Alcance de las hipótesis", la controló con $C = 0$. La cota sirve para Stanley. El Corolario la pide para el vector entero.

Control 8: armé 9.430 pares $(F, Z^*)$ que se admiten solo sin $C^* \ge 1$. Pasaron los dos verificadores. En el residuo, ningún vector queda cubierto por quitar la cota.

Propuesta: quitar $C^* \ge 1$ de (P\*) y citar el alcance del Teorema P. Si se conserva, decir que es solo por el enunciado del Teorema P.

### O5 (menor). Con $n = 5$, la exclusión de $E \equiv 2$ puede ser más débil

Con $E \equiv 2 \pmod 3$ vale $D = 2E - 3\tau^* \equiv 1 \pmod 3$. Cada columna puede llevar $(E-2)/3$ ternas y dos ceros. Caben $\tau^*$ ternas si y solo si $D \ge 4$. Solo falla $D = 1$.

El control 10 recorre $n = 5$ y $m \le 11$. Pasaron 3.186 construcciones con $E \equiv 2$ y $D \ge 4$. Las 1.643 con $D = 1$ fallan, como se espera. En el residuo, ningún vector queda cubierto por quitar la exclusión.

Propuesta: "con $n = 5$ excluimos $E \equiv 2$ junto con $D = 1$". Aquí $D = \Delta - z$ en R-es y $D = \Delta + 2 - z$ en R-ew.

### O6 (redacción). La §4 y el paso 3 dejan casos sin escribir

- La §4 anuncia cuatro cambios. Faltan dos. El caso $n = 5$ de (P\*) usa $D = \Delta + 2 - z$. El conteo de $C$ y $V$ cambia: $C^* + s^* = C$ y $V^* + \nu^* + v = V$. Se deducen. Conviene escribirlos.
- El paso 3 cita TEOREMA_P_MAS, §7, y SEGMENTOS, §8, para la última columna del resto. Esas citas cubren P+ y P. Faltan el par de $n = 5$ y el resto de solo cuadrados. En el primero, las ternas quedan arriba y los ceros abajo. En el segundo no hay $2a$. El control 9 revisó 94.138 restos: todos tienen sus $2a$ en las filas $3b$.

### O7 (menor). "Fallan cuando la columna libre no se llena con a lo sumo $\Delta$ ceros"

La frase está en la introducción de Resultados. En el residuo hay 599 vectores. Fallan así 480. Los otros 119 llenan la columna libre con acceso. Fallan por (E): 115 saturados y 4 con $\Delta \le 1$. Ejemplos: $(5, 5, 0, 4, 0, 2)$, saturado, y $(7, 9, 0, 10, 1, 7)$, con $\Delta = 0$.

Propuesta: "Casi siempre fallan porque la columna libre pide más de $\Delta$ ceros. En los saturados falla también (E)."

### O8 (redacción). La cuenta de la holgura del resto

La nota cuenta celdas y dice "Restando". Pero $\Delta$ se define con pesos: $\Delta = nm - 4C - 2H - 2V - 3V_3$. El paso necesita el peso de las tres últimas columnas.

- En R-es pesan $4(s^* + 1) + 2h^* + 2(v + \nu^* - 1) + 3(c + 2x^*/3) = 3m - z$.
- En R-ew pesan $4s^* + 2(h^* + 1) + 2(v + \nu^*) + 3(c + 2x^*/3) = 3m + 2 - z$.

Las dos igualdades usan $2s^* + h^* + \nu^* + x^* = m$ y la altura de la columna libre. Luego la holgura del resto vale $\Delta - z$ y $\Delta + 2 - z$. El control 5 verificó las dos con sympy.

### O9 (redacción). $C \ge 2$ en R-es y $H \ge 2$ en R-ew sobran

R-es pide $s^* \ge 1$ y $C^* \ge 0$. Luego $C = C^* + s^* + 1 \ge 2$. R-ew pide $h^* \ge 1$ y $H^* \ge 0$. Luego $H = H^* + h^* + 1 \ge 2$. Las dos condiciones salen de la hipótesis.

### O10 (redacción). R-ew no usa $C \ge 1$

La prueba de R-ew no usa $C \ge 1$. El Teorema P+ no lo pide. El Teorema P recibe $C^* \ge 1$ de (P\*). Solo el Corolario pide $C \ge 1$, y ya lo enuncia.

### O11 (alcance). Los 39 saturados que quedan

Corrí z3 en los 39 con tres modos: plano, $es = 1$ y $ew = 1$ (§4.8). 35 tienen solución de DS′ solo con $es = 1$. Los otros 4 no tienen solución en ningún modo. Coincide con la §6 de la nota.

Miré el último par de las 35 soluciones de z3:

- en 16 lleva ceros en su zona;
- en 8 lleva colgante;
- en 11 es de tipo Z, sin colgante ni ceros propios.

En esas 11 falla otra condición: $V^* < 0$. La columna libre lleva más verticales que $V + 1 - \nu^*$. Por el conteo de DS′, el resto tiene al menos $-V^* \ge 1$ colgantes. La columna libre paga sus verticales. Ejemplo: $(7, 9, 0, 11, 0, 6)$, con $Z^* = (3, 0, 0)$, $F = (1, 2, 0)$ y $V^* = -1$.

Un teorema para la familia saturada necesita dos cosas. La primera es un último par con ceros o colgante. La segunda es un resto cuyos colgantes toman verticales de la columna libre. Esto completa el diagnóstico de la §6 de la nota.

## 4. Control computacional

### 4.1 Programas y verificador

| Programa | Qué hace |
|---|---|
| [lib_es.py](revision_r_es/lib_es.py) | $O$, Lema E, acceso, hipótesis, resto, $Z^*$, cadena, arreglo, armado y verificador propio |
| [todos.py](revision_r_es/todos.py) | Tarea 2: toda hipótesis admitida |
| [residuo.py](revision_r_es/residuo.py) | Tarea 3: residuo de R y R′ |
| [controles.py](revision_r_es/controles.py) | Controles 1 a 10, uno por paso |
| [cruce_construir2.py](revision_r_es/cruce_construir2.py) | Compara con `ds_prima.construir2` |
| [es_sin_orden.py](revision_r_es/es_sin_orden.py) | DS′ con $es = 1$ cuando R-es pide $h^* \ge 2$; el ejemplo de O1 |
| [orden_necesario.py](revision_r_es/orden_necesario.py) | Vectores que necesitan el Lema de orden |
| [por_que_falla_R.py](revision_r_es/por_que_falla_R.py) | Causa de la falla de R en el residuo |
| [modos_quedan.py](revision_r_es/modos_quedan.py) | Modos de DS′ en los 39 que quedan |
| [clasificar_modos.py](revision_r_es/clasificar_modos.py) | Forma del último par en esas soluciones |
| [tabla.py](revision_r_es/tabla.py) | Tablas de esta revisión, en `tabla.log` |

El verificador propio sigue SEGMENTOS, §1 y §3. Mira cada celda: $d \le b$, las dos monotonías, la pureza y los bordes. Usa la unidad en $(n-3, m-1)$ si $es + ew = 1$. Escribe cada regla como $\alpha w + \beta a \le 0$ y pide $\alpha \le 0$ y $\alpha + \beta \le 0$. Cuenta además las rebajas contra $(H, C, V, V_3)$ y compara $c'$ con $c$.

### 4.2 Tarea 2: toda hipótesis admitida

Recorrí todo vector con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$, sin el modelo por punto. Armé cada par $(F, Z^*)$ admitido dos veces:

- A: empaque canónico y segmento de $Z^*$ en la forma de la nota;
- B: otro reparto del empaque y segmentos barajados en $Z^*$ y en el resto.

Omito las filas con $m = 2$: no tienen hipótesis admitidas.

| $n$ | $m$ | vectores | R-es | R-ew | alguna | construcciones es (P+ / P / $n = 5$ / S) | construcciones ew (P+ / P / $n = 5$ / S) | fallas |
|---|---|---|---|---|---|---|---|---|
| 5 | 3 | 32 | 1 | 7 | 8 | 1 / 0 / 0 / 0 | 9 / 0 / 0 / 4 | 0 |
| 5 | 4 | 105 | 22 | 25 | 44 | 30 / 0 / 0 / 0 | 43 / 0 / 0 / 8 | 0 |
| 5 | 5 | 284 | 104 | 116 | 169 | 259 / 0 / 12 / 6 | 423 / 0 / 46 / 34 | 0 |
| 5 | 6 | 595 | 251 | 281 | 404 | 979 / 0 / 32 / 16 | 1.663 / 0 / 106 / 95 | 0 |
| 5 | 7 | 1.152 | 575 | 603 | 827 | 3.212 / 0 / 58 / 68 | 4.894 / 0 / 128 / 183 | 0 |
| 5 | 8 | 1.974 | 1.109 | 1.117 | 1.536 | 9.388 / 0 / 312 / 140 | 13.151 / 0 / 676 / 357 | 0 |
| 5 | 9 | 3.240 | 1.796 | 1.949 | 2.467 | 20.010 / 0 / 450 / 255 | 30.931 / 0 / 1.021 / 632 | 0 |
| 5 | 10 | 4.950 | 3.003 | 3.036 | 3.914 | 45.192 / 0 / 744 / 504 | 62.680 / 0 / 1.371 / 997 | 0 |
| 5 | 11 | 7.361 | 4.509 | 4.701 | 5.790 | 88.859 / 0 / 2.016 / 768 | 123.857 / 0 / 3.782 / 1.512 | 0 |
| 7 | 3 | 136 | 17 | 49 | 56 | 17 / 0 / 0 / 0 | 136 / 18 / 0 / 7 | 0 |
| 7 | 4 | 445 | 191 | 200 | 308 | 456 / 24 / 0 / 0 | 805 / 86 / 0 / 20 | 0 |
| 7 | 5 | 1.152 | 585 | 648 | 859 | 2.533 / 60 / 0 / 10 | 5.147 / 278 / 0 / 62 | 0 |
| 7 | 6 | 2.415 | 1.438 | 1.503 | 2.018 | 10.771 / 288 / 0 / 28 | 20.730 / 898 / 0 / 194 | 0 |
| 7 | 7 | 4.592 | 2.936 | 3.098 | 3.884 | 32.891 / 696 / 0 / 119 | 58.623 / 1.877 / 0 / 339 | 0 |
| 7 | 8 | 7.875 | 5.548 | 5.525 | 7.072 | 100.833 / 1.768 / 0 / 252 | 154.528 / 3.920 / 0 / 693 | 0 |
| 7 | 9 | 12.800 | 8.907 | 9.391 | 11.231 | 215.993 / 3.300 / 0 / 459 | 368.028 / 7.766 / 0 / 1.176 | 0 |
| 9 | 3 | 392 | 82 | 175 | 197 | 82 / 0 / 0 / 0 | 676 / 54 / 0 / 10 | 0 |
| 9 | 4 | 1.275 | 688 | 714 | 1.006 | 2.126 / 60 / 0 / 0 | 4.170 / 221 / 0 / 32 | 0 |
| 9 | 5 | 3.240 | 1.914 | 2.086 | 2.618 | 10.641 / 144 / 0 / 14 | 23.480 / 684 / 0 / 90 | 0 |
| 9 | 6 | 6.786 | 4.678 | 4.790 | 6.111 | 47.124 / 720 / 0 / 40 | 95.647 / 2.289 / 0 / 293 | 0 |
| 9 | 7 | 12.800 | 9.133 | 9.544 | 11.449 | 140.693 / 1.653 / 0 / 170 | 266.191 / 4.517 / 0 / 495 | 0 |
| total | | 73.692 | 47.487 | 49.558 | 61.968 | 732.090 / 8.713 / 3.624 / 2.849 | 1.235.812 / 22.608 / 7.130 / 7.233 | 0 |

- Con $V_3 \ge 1$ hay 2.020.059 construcciones por versión: 747.276 con es y 1.272.783 con ew.
- Con $V_3 = 0$ recorrí además 19.293 vectores: 229.750 construcciones por versión, sin fallas.
- En total armé 4.499.618 cuadrículas. Todas pasaron los dos verificadores.
- La tabla coincide con la de la §5 de la nota. Su columna P suma mis columnas P y $n = 5$.

### 4.3 Controles de los pasos

Registro: [controles.log](revision_r_es/controles.log).

1. **Acceso.** La fórmula de $\operatorname{acc}_{es}$ coincide con el recorrido directo en 1.981 columnas. La de $\operatorname{acc}$ coincide en 2.280.
2. **$Z^*$.** Su $L$ tiene acceso $\infty$. Su $R$ tiene $2a$ en las filas $3b$ con $b < x^*/3$. Son 7.657 casos.
3. **$O(N, m, \tau)$.** Coincide con la fuerza bruta en 316 casos y con `reduccion_r.omin` en 1.880.
4. **Lema E.** El criterio coincide con la fuerza bruta: 1.484 casos sí y 254 no. Mi empaque sale en 130.243 casos más.
5. **Holguras del resto.** sympy verifica $\Delta - z$ en R-es y $\Delta + 2 - z$ en R-ew.
6. **Sensibilidad del verificador.** Sin (F\*) rechaza 11.411 cuadrículas por monotonía horizontal. Sin la unidad rechaza 10.459 por pureza en $(n-3, m-1)$. Sin la $a$ de la cadena en la columna libre rechaza 5.161 en $(n-2, m-2)$.
7. **Caso $n = 5$.** Vale $2E = 3\tau^* + D$ y caben $\tau^*$ ternas: 1.232 casos con $E \equiv 0$ y 1.134 con $E \equiv 1$.
8. **(P\*) sin $C^* \ge 1$.** 9.430 construcciones pasaron (O4).
9. **Última columna del resto.** Sus $2a$ están en las filas $3b$ en 94.138 restos. Cubren P+, P, $n = 5$ y solo cuadrados.
10. **$n = 5$ con $E \equiv 2$.** Con $D \ge 4$ pasaron 3.186 construcciones. Con $D = 1$ fallan las 1.643 (O5).

### 4.4 Cruce con DS′

Comparé cada cuadrícula A con la que arma `ds_prima.construir2` desde los mismos números de DS′. Incluye $V_3 = 0$. Registro: [cruce_construir2.log](revision_r_es/cruce_construir2.log).

| caso | cuadrículas | resultado |
|---|---|---|
| R-es con $h^* = 0$ | 168.247 | iguales celda por celda, verificadas |
| R-es con $h^* = 1$ | 173.914 | iguales a DS′ con $t_{p-1} = 1$, verificadas |
| R-ew | 1.406.797 | iguales celda por celda, verificadas |
| R-es con $h^* \ge 2$ | 500.851 | no son de DS′ |

### 4.5 DS′ con $es = 1$ cuando R-es pide $h^* \ge 2$

Tomé los vectores que cumplen R-es solo con $h^* \ge 2$. Corrí `ds_prima.resolver2` con $es = 1$ forzado, con tope de 120 s. Ningún caso llegó al tope. Verifiqué cada solución hallada. Registros: [es_sin_orden.log](revision_r_es/es_sin_orden.log) y [es_sin_orden_ejemplo.log](revision_r_es/es_sin_orden_ejemplo.log).

| $n$ | $m$ | R-es solo con $h^* \ge 2$ | con DS′ y $es = 1$ | sin DS′ con $es = 1$ | en el modelo | fuera del modelo |
|---|---|---|---|---|---|---|
| 5 | $\le 11$ | 2.928 | 2.344 | 584 | 9 | 575 |
| 7 | $\le 9$ | 2.228 | 2.068 | 160 | 26 | 134 |
| 9 | $\le 7$ | 829 | 784 | 45 | 17 | 28 |
| total | | 5.985 | 5.196 | 789 | 52 | 737 |

Los 52 vectores del modelo cumplen R-ew. Hay 53 vectores sin DS′ con $es = 1$ y sin R-ew. Ninguno está en el modelo. En ellos, la cuadrícula de R-es queda fuera de DS′. No probé DS′ en los otros modos para esos 53.

### 4.6 Uso del Lema de orden

Clasifiqué cada vector de la tarea 2 en este orden: R-ew; si no, R-es con algún $h^* \le 1$; si no, R-es solo con $h^* \ge 2$. Registro: [orden_necesario.log](revision_r_es/orden_necesario.log).

| $n$ | $m$ | R-ew | R-es con $h^* \le 1$ | R-es solo con $h^* \ge 2$ (en el modelo) | ninguna |
|---|---|---|---|---|---|
| 5 | $\le 11$ | 11.835 | 3.124 | 200 (160) | 4.538 |
| 7 | $\le 9$ | 20.414 | 4.893 | 121 (106) | 4.008 |
| 9 | $\le 7$ | 17.309 | 4.041 | 31 (19) | 3.178 |
| total | | 49.558 | 12.058 | 352 (285) | 11.724 |

Los 285 del modelo cumplen R o R′. Si uno no los cumpliera, estaría en el residuo, y no está. En el residuo hay 560 cubiertos. 423 cumplen R-ew. Los otros 137 cumplen R-es con $h^* \le 1$.

### 4.7 Tarea 3: residuo de R y R′

Tomé los vectores del modelo por punto con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. Descarté los que cumplen R o R′. Usé las hipótesis de los módulos como cajas negras. Mi implementación propia de R y R′ coincidió en todos los vectores: 0 discrepancias. La clase sigue la convención de la nota. Primero va saturado: $m$ impar y $C \ge p\mu - 1$. Después va $\Delta \le 1$, y al final otro.

| $n$ | $m$ | residuo (sat / $\Delta \le 1$ / otro) | R-es | R-ew | cubiertos | quedan (sat / $\Delta \le 1$ / otro) | construcciones es / ew |
|---|---|---|---|---|---|---|---|
| 5 | 5 | 5 (3 / 2 / 0) | 4 | 3 | 5 | 0 / 0 / 0 | 12 / 5 |
| 5 | 7 | 17 (7 / 10 / 0) | 14 | 12 | 16 | 1 / 0 / 0 | 38 / 48 |
| 5 | 8 | 24 (0 / 24 / 0) | 22 | 16 | 24 | 0 / 0 / 0 | 97 / 49 |
| 5 | 9 | 9 (9 / 0 / 0) | 5 | 0 | 5 | 4 / 0 / 0 | 8 / 0 |
| 5 | 10 | 23 (0 / 23 / 0) | 21 | 16 | 23 | 0 / 0 / 0 | 75 / 87 |
| 5 | 11 | 38 (8 / 30 / 0) | 32 | 20 | 36 | 2 / 0 / 0 | 145 / 70 |
| 5 | 13 | 28 (0 / 28 / 0) | 23 | 20 | 28 | 0 / 0 / 0 | 81 / 116 |
| 7 | 5 | 4 (0 / 4 / 0) | 3 | 4 | 4 | 0 / 0 / 0 | 13 / 10 |
| 7 | 7 | 30 (10 / 20 / 0) | 27 | 22 | 29 | 1 / 0 / 0 | 92 / 141 |
| 7 | 8 | 38 (0 / 38 / 0) | 36 | 37 | 38 | 0 / 0 / 0 | 271 / 211 |
| 7 | 9 | 21 (19 / 2 / 0) | 14 | 0 | 14 | 7 / 0 / 0 | 26 / 0 |
| 7 | 10 | 68 (0 / 68 / 0) | 68 | 60 | 68 | 0 / 0 / 0 | 482 / 658 |
| 7 | 11 | 121 (35 / 86 / 0) | 103 | 82 | 107 | 14 / 0 / 0 | 1.017 / 692 |
| 9 | 5 | 4 (0 / 4 / 0) | 3 | 4 | 4 | 0 / 0 / 0 | 13 / 11 |
| 9 | 7 | 44 (13 / 31 / 0) | 39 | 33 | 43 | 1 / 0 / 0 | 143 / 216 |
| 9 | 8 | 57 (0 / 57 / 0) | 51 | 56 | 57 | 0 / 0 / 0 | 406 / 329 |
| 9 | 9 | 26 (26 / 0 / 0) | 18 | 0 | 18 | 8 / 0 / 0 | 36 / 0 |
| 11 | 5 | 4 (0 / 4 / 0) | 3 | 4 | 4 | 0 / 0 / 0 | 13 / 11 |
| 11 | 7 | 38 (4 / 34 / 0) | 33 | 34 | 37 | 1 / 0 / 0 | 137 / 240 |
| total | | 599 (134 / 465 / 0) | 519 | 423 | 560 | 39 / 0 / 0 | 3.105 / 2.894 |

- Las filas sin residuo no aparecen.
- Cada fila coincide con la nota. Mi residuo es su "residuo de R" menos "cumplen R′".
- Cubiertos por clase: 95 saturados de 134 y los 465 con $\Delta \le 1$. No hay vectores de clase "otro".
- Cada construcción pasó los dos verificadores, en las versiones A y B.
- Causa de la falla de R (O7). 480 vectores no llenan la columna libre con a lo sumo $\Delta$ ceros. Los otros 119 fallan por (E). Registro: [por_que_falla_R.log](revision_r_es/por_que_falla_R.log).

### 4.8 Los 39 que quedan

Registros: [modos_quedan.log](revision_r_es/modos_quedan.log) y [clasificar_modos.log](revision_r_es/clasificar_modos.log). Corrí `ds_prima.resolver2` tres veces por vector: plano, $es = 1$ y $ew = 1$. Ningún caso llegó al tope de 120 s. Verifiqué cada solución.

- 35 vectores tienen solución de DS′ solo con $es = 1$.
- 4 no tienen solución en ningún modo: $(5, 11, 0, 10, 0, 5)$, $(7, 11, 0, 14, 0, 7)$, $(7, 11, 1, 15, 0, 5)$ y $(7, 11, 0, 16, 0, 3)$.
- El último par de las 35 soluciones tiene tres formas (O11). Hay 16 con ceros en su zona y 8 con colgante. Hay 11 de tipo Z con $V^* < 0$.

## 5. Qué cambiaría

1. Reemplazar la frase sobre DS′ en Resultados y en la §1 por la de O1.
2. Enunciar el Lema de orden para cuadrículas y ajustar el Teorema S (O2). O restringir R-es a $h^* \le 1$: no pierde ningún vector del modelo en los rangos.
3. Agregar la fila $3c + 6$ a la prueba de $\operatorname{acc}_{es}$ (O3).
4. Quitar $C^* \ge 1$ de (P\*) y debilitar la exclusión de $n = 5$ (O4, O5).
5. Completar la lista de la §4 y las citas del paso 3 (O6).
6. Corregir la frase de la introducción sobre la falla de R y R′ (O7).
7. Escribir la cuenta de pesos de las tres últimas columnas (O8).
8. Quitar $C \ge 2$ de R-es y $C \ge 1$, $H \ge 2$ de R-ew (O9, O10).
9. En la §6, separar las tres formas del último par (O11).

## 6. Reproducción

```bash
cd avances-2026-12-07/dos-pesos-mixtos/revision_r_es
python3 todos.py 5 2 11 > todos_n5.log           # tarea 2
python3 todos.py 7 2 9 > todos_n7.log
python3 todos.py 9 2 7 > todos_n9.log
python3 residuo.py 5 3 13 > residuo_n5.log       # tarea 3
python3 residuo.py 7 3 11 > residuo_n7.log
python3 residuo.py 9 3 9 > residuo_n9.log
python3 residuo.py 11 3 7 > residuo_n11.log
python3 controles.py > controles.log             # controles 1 a 10
python3 cruce_construir2.py 5 2 11 > cruce_construir2.log
python3 cruce_construir2.py 7 2 9 >> cruce_construir2.log
python3 cruce_construir2.py 9 2 7 >> cruce_construir2.log
python3 es_sin_orden.py 5 2 11 > es_sin_orden.log
python3 es_sin_orden.py 7 2 9 >> es_sin_orden.log
python3 es_sin_orden.py 9 2 7 >> es_sin_orden.log
python3 es_sin_orden.py ejemplo > es_sin_orden_ejemplo.log
python3 orden_necesario.py > orden_necesario.log
python3 por_que_falla_R.py > por_que_falla_R.log
python3 modos_quedan.py residuo_n5.log residuo_n7.log residuo_n9.log residuo_n11.log > modos_quedan.log
python3 clasificar_modos.py > clasificar_modos.log
python3 tabla.py > tabla.log
```

`lib_es.py` agrega `segmentos/` al camino de importación. Los programas leen los registros de la misma carpeta. Corrí los cálculos pesados por la cola de la Mac.
