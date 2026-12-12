# Teorema R-sat: la familia saturada con bloques

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Esta nota sigue a [TEOREMA_R_ES.md](TEOREMA_R_ES.md). Allí quedaron 39 vectores, todos de la familia saturada. Sea $n = 2p + 1 \ge 5$ y $m = 2\mu + 1 \ge 5$. Escribimos $C = p\mu + 1 - \delta$. La familia saturada tiene $C \ge p\mu - 1$, o sea $\delta \le 2$ (TEOREMA_R, §5). Con $\delta < 0$ es el exceso: DS′ no lo alcanza (§8). El Teorema R-sat vale con todo $\delta \ge 0$, también fuera de la familia. Usamos la notación de [SEGMENTOS.md](SEGMENTOS.md), §2, y la cadena es. Definimos la demanda

$$X = 3V_3 + 2V + 3 - 2\mu.$$

Es lo que la columna libre no puede tomar si lleva todas las ternas y todas las verticales.

- **Bloques.** Con la cadena, los déficits $\mu - s_k$ de los pares suman $\delta$. Cada par es un bloque de una lista corta: tres llenos y seis con un cuadrado menos (§2).
- **Teorema R-sat.** Sea $\delta \ge 0$. Si vale la hipótesis R-sat, DS′ tiene solución con la cadena es (§3, §4).
- **Proposición R-sat0.** Con $C = p\mu + 1$, DS′ tiene solución si y solo si $\max(0, X) \le \min(V_3,\ H + 1,\ p - H)$ (§5).
- **Corolario.** Con $V_3 \ge 1$ y la hipótesis R-sat, vale Stanley para todo $w \ge a$. Usa la unidad $(n - 3, 0, 0)$ de $G_Q^0$, que da el Lema 4.
- **Solver exacto.** [segmentos/ds_dp.py](segmentos/ds_dp.py) decide DS′ por programación dinámica sobre los pares. Con `smin` $= \max(0, \mu - \delta)$ es exacto. En la familia saturada es rápido. Coincide con z3 en los 39 vectores (§6).
- **Cobertura.** En los rangos de TEOREMA_R_ES, R-sat cubre los 35 vectores saturados con solución de DS′. En los rangos de la §7, hasta $n = 13$, el residuo saturado del modelo por punto tiene 115 vectores. R-sat cubre los 95 con solución de DS′. Los otros 20 no tienen solución de DS′, y DS″ los resuelve todos. [segmentos/saturados.py](segmentos/saturados.py) verificó 3.791 construcciones, sin fallas (§7).
- **Con todo δ.** El modo `gen` recorre todo vector con $0 \le \delta \le p$, hasta $n = 15$. Construyó y verificó 14.571 soluciones, sin fallas (§7).
- **Residuo total.** [segmentos/residuo_total.py](segmentos/residuo_total.py) recorre todo $C \ge 1$, hasta $n = 13$. En esos rangos, cada vector del modelo por punto con $V_3 \ge 1$ cumple R, R′, R-es, R-ew o R-sat, o DS″ lo resuelve. DS″ resuelve 36 vectores sin solución de DS′: 30 con $\delta \ge 0$ y 6 de exceso (§7, §8).
- **Revisión.** Una revisión independiente rehízo los bloques y el orden desde el texto. Armó 11.593 cuadrículas, y 101.307 más con $n \le 15$ y $m \le 17$, sin fallas. Su propio solver exacto coincide con z3 en 4.019 vectores. Confirmó R-sat0 contra z3. No halló errores. Esta versión aplica sus nueve observaciones. Una segunda ronda revisó la extensión a todo $\delta \ge 0$. Armó 98.530 cuadrículas con $0 \le \delta \le p$, sin fallas. Halló los mismos diez vectores del residuo con $\delta \in \{3, 4\}$. Esta versión aplica sus observaciones O10 a O14. Una tercera ronda rehízo el residuo total en rangos chicos, con todo $C$: 436.184 vectores. Halló los mismos vectores sin solución de DS′, exceso incluido. Confirmó DS″ en los 21 que miró y la cota $\mu \le n$. Esta versión aplica O15 a O17. Ver [REVISION_TEOREMA_R_SAT.md](REVISION_TEOREMA_R_SAT.md).

## 1. La familia saturada

Con la cadena es vale $\sum_k s_k = C - 1 = p\mu - \delta$. Cada par cumple $2 s_k \le m$, luego $s_k \le \mu$. Así la suma de los déficits $\mu - s_k$ vale $\delta$. Hay a lo sumo $\delta$ pares con menos de $\mu$ cuadrados. En la familia saturada son a lo sumo dos.

Un par lleno ($s = \mu$) tiene $h \le 1$. Sus zonas miden $E_L = 1 - h$ y $E_R = 1 - h + t + 2g$. No caben ternas ni verticales: solo ceros, o el colgante. Un par con $s = \mu - 1$ y $h = 0$ tiene zonas de altura 3, o 5 en $R$ con colgante.

Las ternas y las verticales que los pares no toman van a la columna libre. Con la cadena, la columna libre tiene $m - 2$ filas para ellas. Si las toma todas, pide $3V_3 + 2(V + 1)$ celdas. La demanda $X$ es el exceso sobre $m - 2$.

## 2. Bloques

Escribimos $T = (2a, a, 0)$, $VZ = (a, 0, 0)$, $V = (a, 0)$ y $Z_3 = (0, 0, 0)$, de arriba abajo. Cada bloque es un par de DS′ con segmento $[H]^t S^s H^{h - t}$ al pie de $L$.

| bloque | $s$ | $h$, $t$, $g$ | zona de $L$ | zona de $R$ | ternas | verticales | filas no nulas de $L$ | filas con $2a$ en $R$ |
|---|---|---|---|---|---|---|---|---|
| $Z_0$ | $\mu$ | 0, 0, 0 | $0$ | $0$ | 0 | 0 | $\ge 1$ | ninguna |
| $G_0$ | $\mu$ | 0, 0, 1 | $0$ | colgante | 1 | 0 | $\ge 1$ | 0 |
| $H$ | $\mu$ | 1, 1, 0 | vacía | $0$ | 0 | 0 | todas | ninguna |
| $D_T$ | $\mu - 1$ | 0, 0, 0 | $T$ | $T$ | 2 | 0 | 0, 1 y $\ge 3$ | 0 |
| $D_6$ | $\mu - 1$ | 0, 0, 1 | $T$ | $V$ y colgante | 2 | 1 | 0, 1 y $\ge 3$ | 2 |
| $D_5$ | $\mu - 1$ | 0, 0, 0 | $T$ | $VZ$ | 1 | 1 | 0, 1 y $\ge 3$ | ninguna |
| $D_4$ | $\mu - 1$ | 0, 0, 0 | $VZ$ | $VZ$ | 0 | 2 | 0 y $\ge 3$ | ninguna |
| $D_2$ | $\mu - 1$ | 0, 0, 0 | $VZ$ | $Z_3$ | 0 | 1 | 0 y $\ge 3$ | ninguna |
| $D_0$ | $\mu - 1$ | 0, 0, 0 | $Z_3$ | $Z_3$ | 0 | 0 | $\ge 3$ | ninguna |

Las ternas cuentan los colgantes. Las verticales cuentan las de las zonas.

- En $G_0$ el colgante pone $2a$ en la fila 0. Su $a$ y su $0$ son el frente de la $S$ superior, en las filas 1 y 2.
- En $D_6$ la zona de $R$ mide 5. Lleva $V$ en las filas 0 y 1, y el $2a$ del colgante en la fila 2. Las filas 3 y 4 son el frente.
- En $H$ el segmento es $H S^\mu$. La zona de $R$ es el cero de la fila 0, junto a la $H$.
- En $D_T$, $D_6$ y $D_5$, la $2a$ de $L$ está en la fila 0. Enfrenta un $2a$ o un $a$ de $R$.
- Las filas del segmento de $L$ llevan $w$ o $w + a$: no son nulas.

Llamamos $G$, $Z$, $k_T$, $k_6$, $k_5$, $k_4$, $k_2$ y $k_0$ al número de bloques de cada tipo. $H$ es el número de bloques $H$.

## 3. Hipótesis R-sat

**Hipótesis R-sat.** Hay enteros $G, k_T, k_6, k_5, k_4, k_2, k_0 \ge 0$ con $k_T + k_6 + k_5 + k_4 + k_2 + k_0 = \delta$ y

- (S1) $Z = p - \delta - G - H \ge 0$;
- (S2) $c_F = V_3 - G - 2k_T - 2k_6 - k_5 \ge 0$;
- (S3) $v_F = V + 1 + G - k_5 - 2k_4 - k_2 \ge 0$;
- (S4) $3c_F + 2v_F \le m - 2$;
- (S5) $G \le H + k_6 + k_5 + k_4 + k_2 + \varphi$, con $\varphi = 1$ si $c_F + v_F \ge 1$ y $\varphi = 0$ si no; además $k_T \ge 1$ pide $\varphi = 1$;
- (S6) $k_6 \le p - \delta - [G \ge 1]$.

La segunda parte de (S5) y la (S6) son suficientes, no necesarias. La revisión halló otro sucesor de $D_6$: la columna libre con $c_F = 0$ y $v_F \ge 2$, si $\mu \ge 3$. En los rangos de la §7 no agrega vectores (REVISION, O6). Con $\delta$ libre pasa lo mismo. Ejemplo: $(9, 11, 0, 18, 1, 8)$ admite $D_T\,D_T\,D_6\,G_0$ y la columna libre. (S6) rechaza esa tupla: pide $k_6 \le 0$. En los rangos de la segunda ronda, el orden exacto de los nueve bloques no agrega vectores (REVISION, O12).

(S4) equivale a $G + 6(k_T + k_6) + 5k_5 + 4k_4 + 2k_2 \ge X$. Cada bloque saca de la columna libre su aporte: $G_0$ saca 1 celda, $D_T$ y $D_6$ sacan 6, $D_5$ saca 5, $D_4$ saca 4 y $D_2$ saca 2.

**Teorema R-sat.** Sea $n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$ y $C = p\mu + 1 - \delta$ con $\delta \ge 0$. Si vale la hipótesis R-sat, DS′ tiene solución con $es = 1$, $ew = 0$ y $g_\ell = 0$.

El teorema no pide $\delta \le 2$. La prueba de la §4 no usa esa cota. (S1) da $\delta \le p$.

**Corolario.** Sea una configuración con $|Q| = n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$, $C = p\mu + 1 - \delta$ con $\delta \ge 0$, y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Si su vector cumple la hipótesis R-sat, vale Stanley para todo $w \ge a$.

*Prueba del corolario.* La solución de DS′ cumple las conclusiones del Teorema S (SEGMENTOS, §3). La cadena usa la unidad $(n - 3, 0, 0)$ de $G_Q^0$. Con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(Q) = 3$, y el Lema 4 la da. $\square$

## 4. Prueba del Teorema R-sat

**El orden.** La regla de enfrentamiento pide esto: cada $2a$ de una columna tiene a su derecha una celda no nula. Por la tabla:

- $Z_0$, $H$, $D_5$, $D_4$, $D_2$ y $D_0$ no tienen $2a$ en $R$. Cualquier columna puede seguirlos.
- $G_0$ y $D_T$ tienen $2a$ en la fila 0 de $R$. Los pueden seguir $H$, $D_T$, $D_6$, $D_5$, $D_4$, $D_2$, o la columna libre si $\varphi = 1$. Llamamos *aceptores* a $H$, $D_6$, $D_5$, $D_4$ y $D_2$. Los $D_T$ también aceptan, pero van en cadena al final.
- $D_6$ tiene $2a$ en la fila 2 de $R$. Lo puede seguir un par lleno: $Z_0$, $G_0$ o $H$.

La columna libre tiene arriba sus ternas y después sus verticales. Su fila 0 no es nula si y solo si $c_F + v_F \ge 1$.

Armamos la secuencia de izquierda a derecha: primero los $D_0$, después los $Z_0$ sobrantes, después una parte media $M$, después los $D_T$ y al final la columna libre.

*Caso A: $k_6 = 0$ o $G \ge k_6 + 1$.* La lista de aceptores es $D_6^{k_6}, H^{H}, D_5^{k_5}, D_4^{k_4}, D_2^{k_2}$, en ese orden. Recorremos la lista. Delante de cada aceptor ponemos un $G_0$ mientras queden. Si sobra un $G_0$, va al final de $M$. Por (S5), eso pasa solo con $\varphi = 1$. Cada $D_6$ queda seguido por el $G_0$ del aceptor siguiente, pues $G \ge k_6 + 1$.

*Caso B: $k_6 \ge 1$ y $G \le k_6$.* Ponemos los $D_6$ primero. Los $G$ primeros llevan delante un $G_0$. Los $D_6$ de índice $i \ge G - 1$, contando desde 0, no tienen un $G_0$ detrás. Detrás de cada uno ponemos un $Z_0$, o una $H$ si no quedan $Z_0$. Son $k_6 - G + 1$ bloques. Hay $Z + H = p - \delta - G$ disponibles, y (S6) da $k_6 - G + 1 \le p - \delta - G$. Con $G = 0$ hacen falta $k_6$, y (S6) da $k_6 \le p - \delta$. Siguen las $H$ restantes, los $D_5$, los $D_4$ y los $D_2$, sin $G_0$.

*Las transiciones.* En los dos casos, cada $G_0$ queda delante de un aceptor, de un $D_T$ o de la columna libre con $\varphi = 1$. Cada $D_6$ queda delante de un par lleno. Cada $D_T$ queda delante de otro $D_T$ o de la columna libre. (S5) da $\varphi = 1$ si $k_T \ge 1$. Los demás bloques no tienen $2a$ en $R$. Dentro de cada par, la $2a$ de $L$ enfrenta una celda no nula de $R$ (§2).

**El número de pares.** Son $k_0 + Z + G + H + k_6 + k_5 + k_4 + k_2 + k_T = \delta + (p - \delta - G - H) + G + H = p$.

**La cadena.** El último par termina en $S$: todo bloque tiene $h = t$. Tiene $s \ge 1$, pues $\mu \ge 2$. El orden pone un par lleno detrás de cada $D_6$. Luego un último par con colgante es un $G_0$, con $s = \mu \ge 2$. La cadena cambia las filas $m - 2$ y $m - 1$ de su $R$, que son el frente de la última $S$. Las $2a$ de los bloques están en las filas 0 a 2, y $m - 2 \ge 3$.

**La columna libre.** Por (S2), (S3) y (S4), lleva $c_F$ ternas, $v_F$ verticales y $m - 2 - 3c_F - 2v_F \ge 0$ ceros. Abajo lleva el $(a, 0)$ de la cadena.

**El conteo.** Los cuadrados suman $(p - \delta)\mu + \delta(\mu - 1) + 1 = C$. Las rectas $(2,1)$ suman $H$. Las ternas suman $G + 2k_T + 2k_6 + k_5 + c_F = V_3$. Las verticales de las zonas suman $k_6 + k_5 + 2k_4 + k_2 + v_F = V + G + k_6 + 1$. Es $V + \sum_k g_k + es + g_\ell$: los colgantes son los $G$ de los $G_0$ y los $k_6$ de los $D_6$. Es el conteo de DS′.

Cada bloque es una forma de DS′, con $t \le 1$ y el colgante solo con $t = 0$. La secuencia cumple la regla de enfrentamiento. Luego es una solución de DS′. $\square$

## 5. Proposición R-sat0

**Proposición R-sat0.** Sea $n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$ y $C = p\mu + 1$. DS′ tiene solución si y solo si $\max(0, X) \le \min(V_3,\ H + 1,\ p - H)$.

*Prueba.* Sin la cadena, DS′ admite a lo sumo $p\mu$ cuadrados. Luego $es = 1$ y $\sum_k s_k = p\mu$: todo par es lleno. Por la §1, los pares no llevan ternas ni verticales, salvo los colgantes. Un colgante pide $E_R - 3 \ge 0$, luego $h = 0$. Sea $G$ el número de colgantes.

- Todas las verticales de las zonas van a la columna libre: $v_F = V + G + 1 + g_\ell \ge 1$. Con $g_\ell = 1$, DS′ prohíbe verticales en la columna libre. Luego $g_\ell = 0$.
- $c_F = V_3 - G \ge 0$, y $3c_F + 2v_F \le m - 2$ equivale a $G \ge X$.
- Los pares con colgante tienen $h = 0$. Luego $G + H \le p$.
- Un colgante pone $2a$ en la fila 0 de su $R$. A su derecha hay un par o la columna libre. Un par lleno con $h = 0$ tiene un cero en la fila 0 de $L$. Luego el vecino es un par con $h = 1$ o la columna libre. Cada vecino sirve a un solo colgante: $G \le H + 1$.

La cota $p - H \ge 0$ da $H \le p$. Recíprocamente, con $G = \max(0, X)$ valen (S1) a (S6) con $\delta = 0$. Allí $v_F \ge 1$ da $\varphi = 1$. El Teorema R-sat da la solución. $\square$

**Forma equivalente** (la propuso la revisión, O9). Con $C = p\mu + 1$ vale $\Delta = 2p - 2H - X$. Así el criterio equivale a cuatro cotas: $H \le p$, $V + V_3 \le \mu - 2$, $3V_3 + 2V \le m - 3 + H$ y $\Delta \ge p - H$. Son $X \le p - H$, $X \le V_3$, $X \le H + 1$ y $0 \le p - H$.

Así, con $C = p\mu + 1$, $H = 0$ y $V_3 \ge 1$, DS′ tiene solución si y solo si $3V_3 + 2V \le m - 3$. Las otras cotas salen de esta. El modelo por punto admite vectores con $3V_3 + 2V$ mayor. Para ellos hace falta DS″ (§7).

## 6. El solver exacto

[segmentos/ds_dp.py](segmentos/ds_dp.py) recorre los pares de izquierda a derecha. Cada par elige $(s, h, t, g)$ y el contenido de sus zonas, como en `ds_prima.resolver2`. La regla de enfrentamiento mira solo columnas vecinas. El estado guarda los cuadrados, las rectas $(2,1)$, las ternas, las verticales menos los colgantes, y las filas con $2a$ de la última $R$. Al final prueba cada columna libre. Prueba los tres modos: es, plano y ew.

Con `smin` se pide $s \ge$ `smin` en cada par. Toda solución tiene $s_k \ge \mu - \delta$. Con la cadena, los déficits suman $\delta$. Sin ella, suman $\delta - 1$. Con `smin` $= \max(0, \mu - \delta)$ el solver sigue exacto. En la familia saturada alcanza `smin` $= \mu - 2$. Con $\delta \ge 3$, esa cota no prueba que falte solución (REVISION, O11). Ahí decide z3.

Control: en los 39 vectores que dejó TEOREMA_R_ES, el solver halla solución en 35 y en ninguno de los otros cuatro. Coincide con z3. Con $n \le 7$ lo corrimos además sin cota sobre $s$: el mismo resultado. Cada solución pasa `ds_alineada.verificar`.

## 7. Cobertura

**El residuo saturado.** El modo `residuo` toma los vectores del modelo por punto con $0 \le \delta \le 2$. Descarta los que cumplen R, R′, R-es o R-ew, en ese orden. En los demás prueba R-sat y construye. Si R-sat no vale, corre el solver exacto.

| $n$ | $m$ | saturados del modelo | cumplen R o R′ | cumplen R-es o R-ew | residuo | cumplen R-sat | DS′ sin R-sat | sin DS′ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 5 | 32 | 29 | 3 | 0 | 0 | 0 | 0 |
| 5 | 7 | 62 | 55 | 6 | 1 | 1 | 0 | 0 |
| 5 | 9 | 84 | 75 | 5 | 4 | 4 | 0 | 0 |
| 5 | 11 | 63 | 55 | 6 | 2 | 1 | 0 | 1 |
| 7 | 5 | 25 | 25 | 0 | 0 | 0 | 0 | 0 |
| 7 | 7 | 82 | 72 | 9 | 1 | 1 | 0 | 0 |
| 7 | 9 | 132 | 113 | 12 | 7 | 7 | 0 | 0 |
| 7 | 11 | 185 | 150 | 21 | 14 | 11 | 0 | 3 |
| 7 | 13 | 215 | 177 | 21 | 17 | 13 | 0 | 4 |
| 9 | 5 | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| 9 | 7 | 96 | 83 | 12 | 1 | 1 | 0 | 0 |
| 9 | 9 | 164 | 138 | 18 | 8 | 8 | 0 | 0 |
| 9 | 11 | 234 | 183 | 31 | 20 | 17 | 0 | 3 |
| 9 | 13 | 314 | 241 | 44 | 29 | 20 | 0 | 9 |
| 11 | 7 | 74 | 70 | 3 | 1 | 1 | 0 | 0 |
| 11 | 9 | 192 | 161 | 21 | 10 | 10 | 0 | 0 |
| 13 | 7 | 25 | 25 | 0 | 0 | 0 | 0 | 0 |
| total |  | 1.986 | 1.659 | 212 | 115 | 95 | 0 | 20 |

R′ no cubre ningún vector saturado. En los rangos de TEOREMA_R_ES, el residuo saturado son los 39 vectores de esa nota. R-sat cubre los 35 que tienen solución de DS′. Fuera de esos rangos, hasta $n = 13$, el residuo saturado tiene 115 vectores. R-sat cubre los 95 con solución de DS′. Los otros 20 no tienen solución de DS′: el solver exacto lo prueba, y z3 lo confirma en los 20 (§8).

**Todo vector saturado.** El modo `todos` recorre todo vector con $0 \le \delta \le 2$, $\Delta \ge 0$ y $V_3 \ge 1$, sin el modelo por punto. Si vale R-sat, construye y verifica. Si no, corre el solver exacto. Con $\delta = 0$ compara además R-sat, la Proposición R-sat0 y el solver.

| $n$ | $m$ | vectores | R-sat | DS′ sin R-sat ($\delta = 1$ / $2$) | sin DS′ ($\delta = 0$ / $1$ / $2$) | fallas |
|---|---|---|---|---|---|---|
| 5 | 5 | 55 | 16 | 3 / 23 | 3 / 5 / 5 | 0 |
| 5 | 7 | 88 | 30 | 7 / 37 | 4 / 5 / 5 | 0 |
| 5 | 9 | 133 | 47 | 13 / 55 | 6 / 6 / 6 | 0 |
| 5 | 11 | 192 | 67 | 21 / 77 | 10 / 9 / 8 | 0 |
| 5 | 13 | 267 | 93 | 31 / 103 | 15 / 13 / 12 | 0 |
| 5 | 15 | 360 | 122 | 43 / 133 | 23 / 20 / 19 | 0 |
| 7 | 5 | 88 | 29 | 3 / 23 | 7 / 12 / 14 | 0 |
| 7 | 7 | 133 | 52 | 7 / 37 | 10 / 13 / 14 | 0 |
| 7 | 9 | 192 | 81 | 13 / 55 | 13 / 15 / 15 | 0 |
| 7 | 11 | 267 | 115 | 21 / 77 | 18 / 18 / 18 | 0 |
| 7 | 13 | 360 | 156 | 31 / 103 | 25 / 23 / 22 | 0 |
| 7 | 15 | 473 | 203 | 43 / 133 | 34 / 31 / 29 | 0 |
| 9 | 5 | 133 | 42 | 3 / 23 | 14 / 23 / 28 | 0 |
| 9 | 7 | 192 | 74 | 7 / 37 | 19 / 26 / 29 | 0 |
| 9 | 9 | 267 | 115 | 13 / 55 | 24 / 29 / 31 | 0 |
| 9 | 11 | 360 | 164 | 21 / 77 | 31 / 33 / 34 | 0 |
| 9 | 13 | 473 | 220 | 31 / 103 | 40 / 40 / 39 | 0 |
| 9 | 15 | 608 | 285 | 43 / 133 | 51 / 49 / 47 | 0 |
| 11 | 5 | 192 | 55 | 3 / 23 | 24 / 39 / 48 | 0 |
| 11 | 7 | 267 | 96 | 7 / 37 | 32 / 44 / 51 | 0 |
| 11 | 9 | 360 | 149 | 13 / 55 | 40 / 49 / 54 | 0 |
| 11 | 11 | 473 | 213 | 21 / 77 | 49 / 55 / 58 | 0 |
| 11 | 13 | 608 | 287 | 31 / 103 | 60 / 63 / 64 | 0 |
| 13 | 5 | 267 | 68 | 3 / 23 | 38 / 60 / 75 | 0 |
| 13 | 7 | 360 | 118 | 7 / 37 | 50 / 68 / 80 | 0 |
| 13 | 9 | 473 | 183 | 13 / 55 | 61 / 76 / 85 | 0 |
| 13 | 11 | 608 | 262 | 21 / 77 | 73 / 84 / 91 | 0 |
| 13 | 13 | 767 | 354 | 31 / 103 | 87 / 94 / 98 | 0 |
| total | | 9.016 | 3.696 | 504 / 1.874 | 861 / 1.002 / 1.079 | 0 |

Las 3.696 construcciones pasaron `ds_alineada.verificar`. Con $\delta = 0$, R-sat, la Proposición R-sat0 y el solver coinciden en los 1.435 vectores: 574 con solución y 861 sin solución. Con $\delta \ge 1$ hay vectores con solución de DS′ fuera de R-sat. Ninguno está en el residuo saturado de los rangos.

El número de vectores depende solo de $n + m$. Con $C = p\mu + 1 - \delta$ vale $nm - 4C = n + m - 5 + 4\delta$.

**Con todo δ.** El modo `gen` recorre todo vector con $0 \le \delta \le p$, $\Delta \ge 0$ y $V_3 \ge 1$, sin el modelo por punto. Si vale R-sat, construye y verifica. Rangos: $n \in \{5, 7, 9\}$ con $m \le 17$, $n \in \{11, 13\}$ con $m \le 13$ y $n = 15$ con $m \le 11$. Todo $m$ es impar.

| $\delta$ | vectores | R-sat, construida | sin R-sat |
|---|---|---|---|
| 0 | 2.172 | 841 | 1.331 |
| 1 | 4.055 | 1.783 | 2.272 |
| 2 | 6.845 | 2.588 | 4.257 |
| 3 | 9.272 | 2.861 | 6.411 |
| 4 | 10.861 | 2.643 | 8.218 |
| 5 | 10.502 | 2.036 | 8.466 |
| 6 | 9.668 | 1.308 | 8.360 |
| 7 | 5.807 | 511 | 5.296 |
| total | 59.182 | 14.571 | 44.611 |

Las 14.571 construcciones pasaron `ds_alineada.verificar`, sin fallas. La columna sin R-sat mezcla vectores con DS′, sin DS′ y fuera del modelo por punto. La revisión rehízo la construcción con $n \le 13$: armó 98.530 cuadrículas, sin fallas (REVISION, §8.3).

**El residuo total.** [segmentos/residuo_total.py](segmentos/residuo_total.py) recorre todo vector con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. Mira todo $m$ desde 4, par o impar. Prueba en orden R, el modelo por punto, R′, R-es, R-ew y R-sat con $\delta$ libre. Cada vector cuenta en el primer paso que lo cubre. En los saturados sin R-sat corre el solver exacto. Rangos: $n \in \{5, 7\}$ con $m \le 15$, $n = 9$ con $m \le 13$, $n = 11$ con $m \le 11$ y $n = 13$ con $m \le 9$. Los registros de $n = 11$ y $n = 13$ son de la versión anterior de R-sat, que pedía $\delta \in \{0, 1, 2\}$. La versión actual solo amplía el rango de $\delta$. R-sat es el último paso: solo pueden cambiar los vectores sin cubrir. [segmentos/residuo_reclasifica.py](segmentos/residuo_reclasifica.py) les aplica la versión actual. Cuatro de los seis OTRO de $(11, 11)$ cumplen R-sat. La tabla suma ese cambio.

| $n$ | $m$ | vectores | R | fuera del modelo | R′ | R-es o R-ew | R-sat | sin R-sat, $\delta \ge 0$ | exceso |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 4 a 15 | 90.197 | 87.291 | 2.662 | 68 | 169 | 6 | 1 | 0 |
| 7 | 4 a 15 | 353.817 | 347.908 | 4.972 | 366 | 524 | 37 | 10 | 0 |
| 9 | 4 a 13 | 486.448 | 479.354 | 5.786 | 484 | 758 | 48 | 14 | 4 |
| 11 | 4 a 11 | 486.332 | 477.875 | 7.614 | 214 | 584 | 38 | 5 | 2 |
| 13 | 4 a 9 | 362.168 | 353.703 | 8.326 | 0 | 127 | 12 | 0 | 0 |
| total | | 1.778.962 | 1.746.131 | 29.360 | 1.132 | 2.162 | 141 | 30 | 6 |

Cada fila suma los $m$ de su $n$. Los registros dan cada $m$ por separado. Los 30 vectores sin R-sat con $\delta \ge 0$ son 26 saturados y 4 con $\delta \in \{3, 4\}$. El solver exacto no halló solución de DS′ en los 26. `ds_fallas.py` lo confirma con z3 en los 30 (§8). El exceso tiene $\delta < 0$ (§8). Ningún vector del residuo tiene $m$ par. Ninguno tiene $\delta > p$. La revisión rehízo el residuo con $3 \le \delta \le p$ (REVISION, §8.6). También rehízo el residuo total en rangos menores, con las mismas cuentas (REVISION, §9.2).

## 8. Lo que falta

**Los 30 sin solución de DS′.** Son los vectores del residuo total sin R-sat y con $\delta \ge 0$ (§7). Veintiséis son saturados. Cuatro tienen $\delta \in \{3, 4\}$. [TEOREMA_R_SAT_BANDAS.md](TEOREMA_R_SAT_BANDAS.md) los resuelve, junto con el exceso, con el Teorema R-sat con bandas.

| vector | $\Delta$ | $\delta$ | DS″ |
|---|---|---|---|
| $(5, 11, 0, 10, 0, 5)$ | 0 | 1 | bandas $[1, 1]$, $U = \{0, 1, 2\}$ |
| $(7, 11, 0, 14, 0, 7)$ | 0 | 2 | bandas $[1, 1, 0]$, $U = \{0, 1, 2, 3\}$ |
| $(7, 11, 0, 16, 0, 3)$ | 4 | 0 | bandas $[1, 1, 0]$, $U = \{0, 1, 2, 3\}$ |
| $(7, 11, 1, 15, 0, 5)$ | 0 | 1 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(7, 13, 0, 17, 1, 7)$ | 0 | 2 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(7, 13, 0, 18, 0, 6)$ | 1 | 1 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(7, 13, 0, 19, 0, 4)$ | 3 | 0 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(7, 13, 0, 19, 1, 3)$ | 4 | 0 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(7, 15, 0, 20, 2, 7)$ | 0 | 2 | bandas $[1, 1, 0]$, $U = \{0, 1, 2, 3\}$ |
| $(7, 15, 0, 21, 0, 7)$ | 0 | 1 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(7, 15, 0, 21, 1, 6)$ | 1 | 1 | bandas $[1, 1, 1]$, $U = \{0, 1, 2, 3, 4\}$ |
| $(9, 11, 0, 18, 0, 9)$ | 0 | 3 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 11, 0, 21, 0, 3)$ | 6 | 0 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 11, 1, 19, 0, 7)$ | 0 | 2 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 11, 2, 20, 0, 5)$ | 0 | 1 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 13, 0, 22, 1, 9)$ | 0 | 3 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 13, 0, 23, 0, 8)$ | 1 | 2 | bandas $[1, 1, 0, 1]$, $U = \{0, 1, 2, 3, 6\}$ |
| $(9, 13, 0, 24, 0, 6)$ | 3 | 1 | bandas $[0, 1, 1, 1]$, $U = \{2, 3, 4, 5, 6\}$ |
| $(9, 13, 0, 25, 0, 4)$ | 5 | 0 | bandas $[1, 1, 0, 1]$, $U = \{0, 1, 2, 3, 6\}$ |
| $(9, 13, 0, 25, 1, 3)$ | 6 | 0 | bandas $[1, 1, 1, 1]$, $U = \{0, 1, 2, 3, 4, 5, 6\}$ |
| $(9, 13, 1, 23, 1, 7)$ | 0 | 2 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 13, 1, 24, 0, 6)$ | 1 | 1 | bandas $[1, 1, 1, 1]$, $U = \{0, 1, 2, 3, 4, 5, 6\}$ |
| $(9, 13, 1, 25, 0, 4)$ | 3 | 0 | bandas $[0, 1, 1, 1]$, $U = \{2, 3, 4, 5, 6\}$ |
| $(9, 13, 2, 24, 1, 5)$ | 0 | 1 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, 2, 3, 4, 5\}$ |
| $(9, 13, 2, 25, 0, 4)$ | 1 | 0 | bandas $[1, 1, 0, 1]$, $U = \{0, 1, 2, 3, 6\}$ |
| $(11, 11, 0, 22, 0, 11)$ | 0 | 4 | bandas $[1, 1, 0, 1, 0]$, $U = \{0, 1, 2, 3, 6, 7\}$ |
| $(11, 11, 0, 26, 0, 3)$ | 8 | 0 | bandas $[1, 1, 1, 1, 1]$, $U = \{0, 1, \dots, 8\}$ |
| $(11, 11, 1, 23, 0, 9)$ | 0 | 3 | bandas $[1, 1, 1, 1, 0]$, $U = \{0, 1, \dots, 7\}$ |
| $(11, 11, 2, 24, 0, 7)$ | 0 | 2 | bandas $[1, 1, 1, 1, 1]$, $U = \{0, 1, \dots, 8\}$ |
| $(11, 11, 3, 25, 0, 5)$ | 0 | 1 | bandas $[1, 1, 1, 1, 1]$, $U = \{0, 1, \dots, 8\}$ |

Los cuatro de $m = 11$ con $n \le 7$ son los de TEOREMA_R, §6. `ds_fallas.py` corre DS′ con z3 en todos los modos y después DS″. En los 30, z3 confirma que DS′ no tiene solución, y DS″ la tiene. Las bandas y $U$ son los de una solución. Otra corrida de z3 puede dar otra (REVISION, O15). Los cuatro con $\delta \ge 3$ fallan en (S4) por una celda (REVISION, §8.5). DS″ pide un punto bueno o la Conjetura F′ (BANDAS, §5).

**El exceso.** El residuo total tiene seis vectores con $\delta < 0$. Todos tienen $C = p\mu + 2$: $(9, 11, 0, 22, 0, 1)$, $(9, 13, 0, 26, 0, 1)$, $(9, 13, 0, 26, 0, 2)$, $(9, 13, 0, 26, 1, 1)$, $(11, 11, 0, 27, 0, 1)$ y $(11, 11, 1, 27, 0, 1)$. La revisión halló los cuatro primeros. DS′ admite a lo sumo $p\mu + 1$ cuadrados: no los alcanza. `saturados.py residuo` mira solo $0 \le \delta \le 2$ y no los cuenta. El modelo da $c_q \le \mu$. Así $2C \le n\mu$ y $\delta \ge 1 - \lfloor \mu/2 \rfloor$ (REVISION, O17). `ds_fallas.py` confirma con z3 que DS′ no tiene solución. DS″ resuelve los seis:

| vector | $\Delta$ | DS″ |
|---|---|---|
| $(9, 11, 0, 22, 0, 1)$ | 8 | bandas $[1, 1, 0, 1]$, $U = \{0, 1, 2, 3, 6\}$ |
| $(9, 13, 0, 26, 0, 1)$ | 10 | bandas $[1, 1, 1, 1]$, $U = \{0, 1, \dots, 6\}$ |
| $(9, 13, 0, 26, 0, 2)$ | 7 | bandas $[1, 1, 1, 0]$, $U = \{0, 1, \dots, 5\}$ |
| $(9, 13, 0, 26, 1, 1)$ | 8 | bandas $[1, 1, 0, 1]$, $U = \{0, 1, 2, 3, 6\}$ |
| $(11, 11, 0, 27, 0, 1)$ | 10 | bandas $[1, 1, 1, 1, 1]$, $U = \{0, 1, \dots, 8\}$ |
| $(11, 11, 1, 27, 0, 1)$ | 8 | bandas $[1, 1, 1, 1, 1]$, $U = \{0, 1, \dots, 8\}$ |

SEGMENTOS, §7, da una realización de $(9, 11, 0, 22, 0, 1)$. Son el exceso de SEGMENTOS, §7.

**Cuántos hay.** Con $C = p\mu + 1$ y $H = 0$, la Proposición R-sat0 pide $3V_3 + 2V \le m - 3$. El modelo por punto permite más: un punto de $Q$ con $c_q = \mu - 1$ deja tres celdas, y alcanza para una terna. Así, al crecer $m$, crece la parte sin solución de DS′. La familia saturada no se cierra solo con DS′.

**Observación.** Un vector del modelo por punto con $\delta \le p$ cumple $\mu \le n$. *Prueba.* Cada punto $q$ de $Q$ cumple $h_q + c_q \le n - 1$. Sumando, $2C \le n(n - 1)$. Con $\delta \le p$ vale $C \ge p(\mu - 1) + 1$. Así $(n - 1)(\mu - 1) + 2 \le n(n - 1)$. Luego $\mu - 1 < n$. $\square$

Con el término $2H$ sale más: $2C + 2H \le n(n - 1)$ da $H + 1 \le \delta + p(n - \mu)$. Con $\mu = n$ queda $\delta \ge H + 1$ (REVISION, O16).

Así, para cada $n$, los vectores con $\delta \le p$ tienen $m \le 2n + 1$. Con $n \in \{5, 7\}$ el residuo total llega a ese tope. Allí mide todo vector con $\delta \le p$ y $m$ impar. Con $n \ge 9$ no llega.

**Lo que falta probar.**

- Un teorema de DS″ para los vectores sin solución de DS′. Hoy solo hay cobertura de 36 vectores, y pide un punto bueno o la Conjetura F′.
- R-sat no es exacto con $\delta \ge 1$: el solver halla soluciones de DS′ fuera de R-sat. La revisión las miró: todas tienen $H \ge 1$, y usan un par con $s = \mu - 1$ y $h \ge 1$, o con $s = \mu - 2$. Con $H = 0$, R-sat y DS′ coinciden en los rangos, también con $3 \le \delta \le p$ (REVISION, O8 y O13). Faltan esos bloques.
- Las unidades de DS″ sin punto bueno. Hay una pista, medida y sin revisión ([segmentos/bandas_unidades.py](segmentos/bandas_unidades.py)):
  - En 35 de los 36 vectores, DS″ tiene solución con bandas solo en los pares $p - 2$ y $p - 1$. Así $U \subseteq \{n - 5, n - 4, n - 3\}$.
  - El vector $(7, 15, 0, 21, 0, 7)$ pide las cinco unidades de la cara $F$. Allí $Q$ tiene un punto bueno. Sin él, cada punto está en una recta de $Q$ con tres puntos, y $C + H \le n(n - 3)/2 = 14$.
  - El piso 1 de D′ ordena libremente sus unidades sueltas (D′, §4). Con tres sueltas al principio, el ideal contiene $(n - 3, 0, 0)$, $(n - 4, 1, 0)$ y $(n - 5, 2, 0)$.
  - Pero hay perfiles con solo dos sueltas. Con el de Fano, [dprima.py](../../avances-2026-11-28/pesos-uno-y-dos/dprima.py) da el piso 1 $[2, 2, 1, 1]$.
  - Falta un lema con esas tres unidades para todo $Q$ de rango tres.
- El exceso $C \ge p\mu + 2$ (SEGMENTOS, §7). DS′ no lo alcanza: admite a lo sumo $p\mu + 1$ cuadrados. Hoy solo DS″ lo cubre, en seis vectores.
- Que todo vector del modelo por punto con $n$ impar cumple R, R′, R-es, R-ew o R-sat, o tiene solución de DS″. El residuo total lo muestra hasta $n = 13$. No lo probamos para todo $n$ y $m$.

## 9. Intentos fallidos

- **Solo bloques $D_6$.** El primer criterio usaba solo $D_6$ para los pares con un cuadrado menos. Fallaba con pocas ternas: $D_6$ pide dos. Ejemplo: $(7, 5, 0, 5, 0, 1)$, que el solver resuelve con una vertical en un par.
- **Sin $D_6$.** Sin ese bloque, el criterio pierde $(7, 11, 0, 15, 0, 5)$. Su solución es $G_0\, D_6\, G_0$: el colgante de $D_6$ en la fila 2 deja que lo siga un $G_0$.
- **Sin $D_T$.** Sin ese bloque, el criterio pierde $(7, 9, 0, 11, 0, 6)$. Su solución es $G_0\, D_T\, D_T$: los $D_T$ se aceptan en cadena.

## 10. Reproducción

```bash
cd segmentos
python3 ds_dp.py 7,11,0,15,0,5               # una solución de DS′ por el solver exacto
python3 saturados.py todos 5,7,9 5 15        # todo vector saturado con holgura >= 0
python3 saturados.py todos 11,13 5 13
python3 saturados.py residuo 5 5 13          # saturados del modelo que dejan R, R′, R-es y R-ew
python3 saturados.py residuo 7 5 13
python3 saturados.py residuo 9 5 13
python3 saturados.py residuo 11 5 9
python3 saturados.py residuo 13 5 7
python3 saturados.py gen 5,7,9 5 17          # todo vector con 0 <= delta <= p: construye si vale R-sat
python3 saturados.py gen 11,13 5 13
python3 saturados.py gen 15 5 11
python3 residuo_total.py 5 4 15              # residuo total: todo C, m par e impar
python3 residuo_total.py 7 4 15
python3 residuo_total.py 9 4 13
python3 residuo_total.py 11 4 11
python3 residuo_total.py 13 4 9
python3 residuo_reclasifica.py residuo_total_n11.log residuo_total_n13.log   # R-sat actual en los vectores sin cubrir
python3 ds_fallas.py 9,11,0,18,0,9 11,11,0,26,0,3   # DS′ con z3 y DS″; igual con los otros vectores de la §8
python3 bandas_unidades.py minimo 5,11,0,10,0,5 ...    # menor |U| de DS″; los 36 vectores de la §8
python3 bandas_unidades.py esquina 5,11,0,10,0,5 ...   # bandas solo en los pares p - 2 y p - 1
```

Los registros son `segmentos/saturados_*.log`, `segmentos/residuo_total_*.log`, `segmentos/ds_fallas_*.log` y `segmentos/bandas_unidades_*.log`.
