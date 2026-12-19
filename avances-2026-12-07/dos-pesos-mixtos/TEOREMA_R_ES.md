# Teoremas R-es y R-ew: la cadena es y el arreglo ew con un último par designado

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Esta nota extiende [TEOREMA_R.md](TEOREMA_R.md) y [TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md). Usa su notación: $N = n - 1$, $p = N/2$, la columna libre $F = (c, v, z)$, el acceso $\operatorname{acc}$, la función $O(N, m, \tau)$ y el Lema E. Los Teoremas R y R′ usan el modo plano: sin cadena es ni arreglo ew. Casi siempre fallan porque la columna libre pide más de $\Delta$ ceros. En los saturados falla también (E). La cadena es acorta la columna libre en dos filas. El arreglo ew libera dos celdas. Las dos piden un último par especial. Aquí lo armamos a mano.

- **Teorema R-es.** Sea $n \ge 5$ impar. Si vale la hipótesis R-es, hay una cuadrícula con la cadena es que cumple las conclusiones del Teorema S. Si $h^* \le 1$, es una solución de DS′ (§1).
- **Teorema R-ew.** Sea $n \ge 5$ impar. Si vale la hipótesis R-ew, DS′ tiene solución con el arreglo ew (§1).
- **Corolario.** Con $V_3 \ge 1$ y cualquiera de las dos hipótesis, vale Stanley para todo $w \ge a$. Usa la unidad $(n-3, 0, 0)$ de $G_Q^0$, que da el Lema 4.
- **Lema de orden.** En una cuadrícula armada como DS′, el orden de las $S$ y las $H$ en el segmento de un par sin colgante y con $t = 0$ no cambia ninguna regla (§2). Extiende DS′: con la cadena es da cuadrículas que DS′ no tiene.
- **Cobertura.** En los rangos de TEOREMA_R, toda la familia $\Delta \le 1$ que dejan R y R′ cumple R-es o R-ew: 465 vectores. Quedan 39 vectores, todos de la familia saturada. [segmentos/reduccion_es.py](segmentos/reduccion_es.py) verificó 2.026.058 construcciones, sin fallas (§5).
- **Revisión.** Una revisión independiente armó 4.499.618 cuadrículas con su propio verificador, sin fallas. Halló un error y un hueco: R-es con $h^* \ge 2$ no da una solución de DS′, y el Lema de orden partía de una. Esta versión los corrige y aplica las otras nueve observaciones. Ver [REVISION_TEOREMA_R_ES.md](REVISION_TEOREMA_R_ES.md).

## 1. Enunciados

**Último par designado.** Es un par $Z^* = (s^*, h^*, \nu^*)$ con $\nu^* \in \{0, 2\}$, $t = 0$ y sin colgante. Su segmento tiene $s^*$ cuadrados y $h^*$ rectas $(2,1)$. Su zona tiene altura $m - 2s^* - h^*$ en las dos columnas. Ponemos $x^* = m - 2s^* - h^* - \nu^*$ y pedimos $x^* \ge 0$ múltiplo de 3. Cada columna lleva $x^*/3$ ternas y $\nu^*/2$ verticales, sin ceros. Es el tipo Z del Teorema P+ con $\nu \le 2$ (TEOREMA_P_MAS, §3).

**Acceso con la cadena.** Con la cadena es, la columna libre tiene altura $m - 2$ y lleva $(a, 0)$ en las filas $m - 2$ y $m - 1$. De arriba abajo tiene $c$ ternas, $v$ verticales, $z$ ceros y ese $(a, 0)$. Vale $3c + 2v + z = m - 2$. Su acceso es el menor $b$ con la fila $3b$ nula:

$$\operatorname{acc}_{es}(F) = \begin{cases} c & \text{si } v = 0 \text{ y } z \ge 1,\\ \infty & \text{si } (v, z) = (0, 0) \text{ o } (v, z) = (1, 1),\\ c + 1 & \text{en los demás casos.}\end{cases}$$

*Prueba.* Las filas $3b$ con $b < c$ llevan $2a$. La fila $3c$ es la $a$ de la primera vertical, un cero o la $a$ de la cadena. Si es un cero, el acceso es $c$. Si no, miramos la fila $3c + 3$. Con $v \ge 2$ es el cero de la segunda vertical. Con $v = 1$ es un cero si $z \ge 2$, la $a$ de la cadena si $z = 1$, y el cero de la cadena si $z = 0$. Con $v = z = 0$ no existe. Con $(v, z) = (1, 1)$ vale $m = 3c + 5$, y la fila $3c + 6$ no existe. Una fila que no existe no es nula. $\square$

**Hipótesis R-es.** Hay $F = (c, v, z)$ con $3c + 2v + z = m - 2$ y un último par designado con $s^* \ge 1$ que cumplen lo siguiente. Ponemos

$$C^* = C - 1 - s^*, \quad H^* = H - h^*, \quad V^* = V + 1 - v - \nu^*, \quad \tau^* = V_3 - c - 2x^*/3,$$

y pedimos que sean $\ge 0$. Además:

- (E\*) $\Delta - z \ge \max\bigl(0,\ O(N - 2, m, \tau^*) - 2H^*\bigr)$;
- (F\*) $x^*/3 \le \operatorname{acc}_{es}(F)$;
- (P\*) si $H^* = V^* = 0$ y $\tau^* \ge 1$, vale $C^* \ge 1$; con $n = 5$ pedimos además $m - 2C^* \not\equiv 2 \pmod 3$.

La cota $C^* \ge 1$ solo sirve para citar el enunciado del Teorema P. Su construcción no la usa (SEGMENTOS, §8, "Alcance de las hipótesis"). Con $n = 5$, la revisión mostró que basta excluir $E \equiv 2$ junto con holgura 1 (O5). Ninguno de los dos cambios cubre vectores nuevos del residuo.

**Hipótesis R-ew.** Hay $F = (c, v, z)$ con $3c + 2v + z = m$ y un último par designado con $h^* \ge 1$ que cumplen lo siguiente. Ponemos

$$C^* = C - s^*, \quad H^* = H - 1 - h^*, \quad V^* = V - v - \nu^*, \quad \tau^* = V_3 - c - 2x^*/3,$$

y pedimos que sean $\ge 0$. Además:

- (E\*) $\Delta + 2 - z \ge \max\bigl(0,\ O(N - 2, m, \tau^*) - 2H^*\bigr)$;
- (F\*) $x^*/3 \le \operatorname{acc}(F)$;
- (P\*) como en R-es.

**Teorema R-es.** Sea $n \ge 5$ impar. Supongamos la hipótesis R-es. Entonces hay una cuadrícula armada como DS′ con $es = 1$, $ew = 0$ y $g_\ell = 0$, salvo el orden del segmento del último par. Cumple las conclusiones del Teorema S. Si $h^* \le 1$, es una solución de DS′.

La hipótesis da $C = C^* + s^* + 1 \ge 2$. Con $h^* = 1$, el segmento $H S^{s^*}$ es la forma de DS′ con $t = 1$. La zona de $R$ termina en el cero junto a la $H$ (SEGMENTOS, §2) y lleva $z_R = 1$. Con $h^* \ge 2$, DS′ no admite el segmento: la cadena pide $h = t \le 1$. La revisión halló $(5, 4, 3, 2, 0, 1)$: cumple R-es solo con $h^* = 2$, y DS′ no tiene solución con $es = 1$.

En los rangos de la §5, 352 vectores cumplen R-es solo con $h^* \ge 2$ y no cumplen R-ew. Solo los cubre el Lema de orden. Son 285 del modelo por punto, y todos cumplen R o R′. En el residuo de R y R′, el Lema de orden no agrega vectores: los 560 cubiertos cumplen R-ew o R-es con $h^* \le 1$.

**Teorema R-ew.** Sea $n \ge 5$ impar. Supongamos la hipótesis R-ew. Entonces DS′ tiene solución con $es = 0$, $ew = 1$ y $g_\ell = 0$. La hipótesis da $H = H^* + h^* + 1 \ge 2$.

**Corolario.** Sea una configuración con $|Q| = n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Si su vector cumple la hipótesis R-es o la R-ew, vale Stanley para todo $w \ge a$.

*Prueba del corolario.* El Teorema R-es o el R-ew da una cuadrícula con las conclusiones 1 a 4 del Teorema S (SEGMENTOS, §3). La cuadrícula cumple también el conteo de DS′ (§3, paso 6). El paso Stanley del Teorema S usa solo esas conclusiones y el conteo. No pide una solución de DS′. La pureza de la celda $(n-3, m-1)$ usa la unidad $(n-3, 0, 0)$ de $G_Q^0$. Con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(Q) = 3$, y el Lema 4 da esa unidad (SEGMENTOS, §3). Luego vale Stanley. $\square$

## 2. Lema de orden

**Lema de orden.** Sea una cuadrícula armada como una solución de DS′, salvo el orden del segmento de un par con $t = 0$ y sin colgante. En ese segmento las $S$ y las $H$ van en cualquier orden. Si el par es el último, la última es una $S$ con la cadena es, y una $H$ con el arreglo ew. Entonces la cuadrícula cumple las conclusiones del Teorema S.

*Prueba.* Cada $S$ conserva sus dos filas: $(w + a, w)$ en $L$ y $(a, 0)$ en $R$. Cada $H$ conserva su fila: $w$ en $L$ y $0$ en $R$. La cota $d \le b$, la monotonía horizontal y la pureza miran una sola fila, o la celda de abajo dentro de la misma $S$. No cambian. La monotonía vertical cambia solo entre dos elementos seguidos. En $L$, el elemento de arriba termina en $w$ y el de abajo empieza en $w + a$ o en $w$: el salto es $-a$ o $0$. En $R$, el de arriba termina en $0$: el salto es $\le 0$. La zona de arriba termina en $0$, o está vacía. Con $t = 0$ y sin colgante, la zona no toca el segmento. La cadena es pide una $S$ al final de $L$, y el arreglo ew pide una $H$. El orden lo respeta. Los cuatro encuentros $SS$, $SH$, $HS$ y $HH$ ya aparecen en las formas de DS′, y la prueba del Teorema S los cubre. Las demás celdas están en una solución de DS′, y la prueba del Teorema S vale celda por celda. $\square$

## 3. Prueba del Teorema R-es

Sean $F$ y $Z^*$ como en la hipótesis.

1. *El resto.* Por (E\*) y el Lema E, hay perfiles para $N - 2$ puntos con capacidad $m$ y sumas $2C^*$, $2H^*$, $V^*$ y $\tau^*$. Su holgura es $\Delta - z$ (cuenta de abajo). Como en el paso 1 del Teorema R, sale una solución de DS′ para $N - 2$ columnas. Si $H^* + V^* \ge 1$, la da el Teorema P+. Si $H^* = V^* = 0$ y $\tau^* \ge 1$, con $n \ge 7$ la da el Teorema P: (P\*) da $C^* \ge 1$, y hay al menos dos pares. Con $n = 5$ el resto es un solo par $(C^*, 0, 0)$, con zona de altura $E = m - 2C^*$ en sus dos columnas. Sus $2E$ celdas llevan $\tau^*$ ternas y $D = \Delta - z$ ceros: $2E = 3\tau^* + D$. Si $E \equiv 0 \pmod 3$, las dos columnas llevan $E/3$ ternas. Si $E \equiv 1$, llevan $(E-1)/3$ ternas y un cero; aquí $D \equiv 2 \pmod 3$, luego $D \ge 2$. En los dos casos caben al menos $\tau^*$ ternas. Quitamos las sobrantes de abajo, primero en $L$ y después en $R$. La $L$ conserva a lo sumo las ternas de $R$, y enfrenta a $R$. (P\*) excluye $E \equiv 2$. Si $H^* = V^* = \tau^* = 0$, solo hay cuadrados.
2. *El par $Z^*$.* Va en las columnas $n - 3$ y $n - 2$. Su segmento es $H^{h^*} S^{s^*}$: termina en $S$, pues $s^* \ge 1$. Sus zonas tienen altura $x^* + \nu^*$ y quedan llenas. Las $2a$ de su $L$ están en las filas $3b$ con $b < x^*/3$. Su $R$ tiene $2a$ en esas filas.
3. *Del resto a $Z^*$.* La última columna del resto tiene sus $2a$ en las filas $3b$ (TEOREMA_P_MAS, §7, "Última columna"; SEGMENTOS, §8). La $L$ de $Z^*$ tiene $v \le 1$ y ningún cero. Su acceso es $\infty$: sus filas $3b$ llevan $2a$, la $a$ de su vertical o el segmento. Con $n = 5$ y (P\*), el resto es un par con sus ternas arriba y sus ceros abajo. Con solo cuadrados, el resto no tiene $2a$.
4. *La cadena.* Las filas $m - 2$ y $m - 1$ de la $R$ de $Z^*$ pasan a $(w + a, w)$. La columna libre recibe $(a, 0)$ en esas filas. Arriba lleva $c$ ternas, $v$ verticales y $z$ ceros.
5. *De $Z^*$ a $F$.* Las $2a$ de la $R$ de $Z^*$ están en las filas $3b$ con $b < x^*/3$. Por (F\*), esas filas de $F$ no son nulas.
6. *El conteo.* Valen $C^* + s^* + es = C$, $H^* + h^* = H$ y $\tau^* + 2x^*/3 + c = V_3$. Las verticales de las zonas suman $V^* + \sum_k g_k + \nu^* + v = V + \sum_k g_k + es$. Es el conteo de DS′.
7. *Las reglas.* Por el Lema de orden, el segmento $H^{h^*} S^{s^*}$ cumple las reglas. El Teorema S da las demás conclusiones. $\square$

**La holgura del resto.** $\Delta$ se define con pesos: $\Delta = nm - 4C - 2H - 2V - 3V_3$. Las tres últimas columnas llevan $s^* + 1$ cuadrados, $h^*$ rectas $(2,1)$, $c + 2x^*/3$ ternas y $v + \nu^* - 1$ rectas $(1,2)$: la cadena usa una de sus verticales. Con $2s^* + h^* + \nu^* + x^* = m$ y $3c + 2v + z = m - 2$, su peso vale

$$4(s^* + 1) + 2h^* + 2(v + \nu^* - 1) + 3(c + 2x^*/3) = 3m - z.$$

El resto pesa $4C^* + 2H^* + 2V^* + 3\tau^*$ en $(N - 2)m$ celdas. Luego su holgura vale $\Delta - z$.

## 4. Prueba del Teorema R-ew

Sigue la del Teorema R-es, con cinco cambios.

1. El segmento de $Z^*$ es $S^{s^*} H^{h^*}$, con $t = 0$: es la forma de DS′ y termina en $H$, pues $h^* \ge 1$. No hace falta el Lema de orden.
2. El arreglo pone $w$ en la celda $(n - 2, m - 1)$, que era el $0$ del frente de la última $H$. Como $t = 0$, no hay fila extra que perder.
3. La columna libre tiene altura $m$. De $Z^*$ a $F$ vale por (F\*) con el acceso de TEOREMA_R, §1.
4. El conteo es $\sum_k h_k + ew = H^* + h^* + 1 = H$, $C^* + s^* = C$ y $V^* + \nu^* + v = V$. La holgura del resto vale $\Delta + 2 - z$. El arreglo deja dos rectas $(2,1)$ sin su cero propio: la última $H$ de $Z^*$ y la del arreglo.
5. El caso $n = 5$ de (P\*) es el de R-es, con holgura $D = \Delta + 2 - z$.

La cuenta de la holgura: las tres últimas columnas llevan $s^*$ cuadrados, $h^* + 1$ rectas $(2,1)$, $c + 2x^*/3$ ternas y $v + \nu^*$ rectas $(1,2)$. Con $3c + 2v + z = m$, su peso vale

$$4s^* + 2(h^* + 1) + 2(v + \nu^*) + 3(c + 2x^*/3) = 3m + 2 - z.$$

Luego la holgura del resto vale $\Delta + 2 - z$. $\square$

## 5. Cobertura computacional

**Toda hipótesis admitida.** El modo `todos` recorre todo vector con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. No pide el modelo por punto: los teoremas no lo usan. Para cada par $(F, Z^*)$ admitido arma la solución y la verifica celda por celda.

| $n$ | $m$ | vectores con R-es | vectores con R-ew | construcciones es (P+ / P / solo S) | construcciones ew (P+ / P / solo S) | fallas |
|---|---|---|---|---|---|---|
| 5 | 3 | 1 | 7 | 1 / 0 / 0 | 9 / 0 / 4 | 0 |
| 5 | 4 | 22 | 25 | 30 / 0 / 0 | 43 / 0 / 8 | 0 |
| 5 | 5 | 104 | 116 | 259 / 12 / 6 | 423 / 46 / 34 | 0 |
| 5 | 6 | 251 | 281 | 979 / 32 / 16 | 1.663 / 106 / 95 | 0 |
| 5 | 7 | 575 | 603 | 3.212 / 58 / 68 | 4.894 / 128 / 183 | 0 |
| 5 | 8 | 1.109 | 1.117 | 9.388 / 312 / 140 | 13.151 / 676 / 357 | 0 |
| 5 | 9 | 1.796 | 1.949 | 20.010 / 450 / 255 | 30.931 / 1.021 / 632 | 0 |
| 5 | 10 | 3.003 | 3.036 | 45.192 / 744 / 504 | 62.680 / 1.371 / 997 | 0 |
| 5 | 11 | 4.509 | 4.701 | 88.859 / 2.016 / 768 | 123.857 / 3.782 / 1.512 | 0 |
| 7 | 3 | 17 | 49 | 17 / 0 / 0 | 136 / 18 / 7 | 0 |
| 7 | 4 | 191 | 200 | 456 / 24 / 0 | 805 / 86 / 20 | 0 |
| 7 | 5 | 585 | 648 | 2.533 / 60 / 10 | 5.147 / 278 / 62 | 0 |
| 7 | 6 | 1.438 | 1.503 | 10.771 / 288 / 28 | 20.730 / 898 / 194 | 0 |
| 7 | 7 | 2.936 | 3.098 | 32.891 / 696 / 119 | 58.623 / 1.877 / 339 | 0 |
| 7 | 8 | 5.548 | 5.525 | 100.833 / 1.768 / 252 | 154.528 / 3.920 / 693 | 0 |
| 7 | 9 | 8.907 | 9.391 | 215.993 / 3.300 / 459 | 368.028 / 7.766 / 1.176 | 0 |
| 9 | 3 | 82 | 175 | 82 / 0 / 0 | 676 / 54 / 10 | 0 |
| 9 | 4 | 688 | 714 | 2.126 / 60 / 0 | 4.170 / 221 / 32 | 0 |
| 9 | 5 | 1.914 | 2.086 | 10.641 / 144 / 14 | 23.480 / 684 / 90 | 0 |
| 9 | 6 | 4.678 | 4.790 | 47.124 / 720 / 40 | 95.647 / 2.289 / 293 | 0 |
| 9 | 7 | 9.133 | 9.544 | 140.693 / 1.653 / 170 | 266.191 / 4.517 / 495 | 0 |
| total | | 47.487 | 49.558 | 732.090 / 12.337 / 2.849 | 1.235.812 / 29.738 / 7.233 | 0 |

Total: 2.020.059 construcciones verificadas, sin fallas. Un vector puede cumplir las dos hipótesis.

**El residuo.** El modo `residuo` toma los vectores del modelo por punto sin hipótesis R. Descarta los que cumplen R′. En los demás prueba R-es y R-ew. Construye con cada par $(F, Z^*)$ admitido y verifica la cuadrícula. La clase sigue la convención de TEOREMA_R, §5: saturado primero.

| $n$ | $m$ | residuo de R | cumplen R′ | cumplen R-es | cumplen R-ew | cubiertos | quedan saturados | quedan con $\Delta \le 1$ | construcciones es / ew | fallas |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 5 | 5 | 0 | 4 | 3 | 5 | 0 | 0 | 12 / 5 | 0 |
| 5 | 7 | 17 | 0 | 14 | 12 | 16 | 1 | 0 | 38 / 48 | 0 |
| 5 | 8 | 24 | 0 | 22 | 16 | 24 | 0 | 0 | 97 / 49 | 0 |
| 5 | 9 | 21 | 12 | 5 | 0 | 5 | 4 | 0 | 8 / 0 | 0 |
| 5 | 10 | 23 | 0 | 21 | 16 | 23 | 0 | 0 | 75 / 87 | 0 |
| 5 | 11 | 54 | 16 | 32 | 20 | 36 | 2 | 0 | 145 / 70 | 0 |
| 5 | 13 | 48 | 20 | 23 | 20 | 28 | 0 | 0 | 81 / 116 | 0 |
| 7 | 5 | 4 | 0 | 3 | 4 | 4 | 0 | 0 | 13 / 10 | 0 |
| 7 | 7 | 30 | 0 | 27 | 22 | 29 | 1 | 0 | 92 / 141 | 0 |
| 7 | 8 | 38 | 0 | 36 | 37 | 38 | 0 | 0 | 271 / 211 | 0 |
| 7 | 9 | 69 | 48 | 14 | 0 | 14 | 7 | 0 | 26 / 0 | 0 |
| 7 | 10 | 68 | 0 | 68 | 60 | 68 | 0 | 0 | 482 / 658 | 0 |
| 7 | 11 | 197 | 76 | 103 | 82 | 107 | 14 | 0 | 1.017 / 692 | 0 |
| 9 | 5 | 4 | 0 | 3 | 4 | 4 | 0 | 0 | 13 / 11 | 0 |
| 9 | 7 | 44 | 0 | 39 | 33 | 43 | 1 | 0 | 143 / 216 | 0 |
| 9 | 8 | 57 | 0 | 51 | 56 | 57 | 0 | 0 | 406 / 329 | 0 |
| 9 | 9 | 66 | 40 | 18 | 0 | 18 | 8 | 0 | 36 / 0 | 0 |
| 11 | 5 | 4 | 0 | 3 | 4 | 4 | 0 | 0 | 13 / 11 | 0 |
| 11 | 7 | 38 | 0 | 33 | 34 | 37 | 1 | 0 | 137 / 240 | 0 |
| total | | 811 | 212 | 519 | 423 | 560 | 39 | 0 | 3.105 / 2.894 | 0 |

Las 811 filas del residuo coinciden con TEOREMA_R, §5. R′ cubre 212. De los otros 599, R-es o R-ew cubren 560. Son toda la familia $\Delta \le 1$ que dejan R y R′, 465 vectores, y 95 de los 134 saturados. Quedan 39 vectores, todos saturados.

## 6. Lo que falta

**Los 39 saturados.** DS′ resuelve 35 con z3, y DS″ los otros cuatro (TEOREMA_R, §6). Las soluciones de DS′ que miramos llenan casi todos los pares con $\mu$ cuadrados. Cuelgan una terna en la $R$ de algunos pares. Ponen en la columna libre las verticales extra que piden esos colgantes. Usan la cadena es. El último par designado de esta nota no tiene colgante ni ceros. Por eso no las alcanza.

**El diagnóstico de la revisión (O11).** z3 resuelve los 35 solo con $es = 1$. En sus soluciones, el último par lleva ceros en 16, colgante en 8 y es de tipo Z en 11. En esas 11 vale $V^* < 0$: la columna libre lleva verticales que piden los colgantes del resto. Un teorema para la familia saturada necesita un último par con ceros o colgante, y un resto cuyos colgantes tomen verticales de la columna libre.

**Lo que falta probar.**

- Un teorema para la familia saturada, con colgantes en pares llenos de cuadrados.
- Que todo vector con $\Delta \le 1$ cumple R, R′, R-es o R-ew, para todo $n$ y $m$. Los rangos lo sugieren. No lo probamos.
- Fuera de los rangos, el residuo de R y R′ tiene otros vectores, como $(9, 11, 0, 18, 0, 8)$ (TEOREMA_R_PRIMA, §7). No medimos si R-es o R-ew los cubren.
- Que DS″ resuelve los vectores sin solución de DS′, y la Conjetura F′.

## 7. Intentos fallidos

- **Poner último un par cualquiera con $s \ge 1$.** Corrimos P+ con todas las ternas y movimos al final un par con cuadrados. Funcionó en todos los vectores de $\Delta \le 1$ que probamos. Pero su hipótesis depende de la construcción, no de números. El último par designado la reemplaza.

## 8. Reproducción

```bash
cd segmentos
python3 reduccion_es.py residuo 5 3 13    # residuo de R y R′: ¿cumple R-es o R-ew? construye con toda (F, Z*)
python3 reduccion_es.py residuo 7 3 11
python3 reduccion_es.py residuo 9 3 9
python3 reduccion_es.py residuo 11 3 7
python3 reduccion_es.py todos 5 3 11      # todo vector con holgura >= 0: construye con toda (F, Z*) admitida
python3 reduccion_es.py todos 7 3 9
python3 reduccion_es.py todos 9 3 7
```

El programa usa `reduccion_r.py`, `r_prima.py`, `p_mas.py` y `par_constructivo.py`. Verifica cada cuadrícula con `ds_alineada.verificar`. Los registros son `segmentos/reduccion_es_*.log`.
