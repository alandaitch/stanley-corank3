# La franja cerca de la saturación

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el punto 1a con $|Q| = n$ impar. Las rectas mixtas de tres o más puntos son de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$, con $w \ge a$. La notación es la de [TEOREMA_R_SAT.md](TEOREMA_R_SAT.md) y [TEOREMA_R_SAT_BANDAS.md](TEOREMA_R_SAT_BANDAS.md). Escribimos $n = 2p + 1$, $m = 2\mu + 1$, $C = p\mu + 1 - \delta$ y $\Delta = nm - 4C - 2H - 2V - 3V_3$. La **franja** es $m$ impar con $\delta \le p$. La **franja alta** es la parte de la franja con $H > p - \delta$.

- **Lema del modelo.** Todo vector del modelo por punto con $m$ impar cumple cuatro cotas: (N1) $\Delta \ge 0$; (N2) $V + V_3 \le \mu - 2 + 2\delta$; (N3) $H \le p - 2 + 2\delta$; (N4) $\mu \le n$ si $\delta \le p$ (§1).
- **Teorema de la franja.** Sea $m \ge 5$, $V_3 \ge 1$, $\delta \le p$ y $H \le p - \delta$. Si el vector cumple (N1) a (N4), cumple la hipótesis R-sat con $k$ bandas para algún $0 \le k \le p - 1$. La prueba da $k$ y los bloques (§2). Con $m = 5$ vale $k = 0$.
- **Teorema de la franja alta.** Sea $m \ge 5$, $V_3 \ge 1$, $\delta \le p$ y $H > p - \delta$. Si el vector cumple (N1) a (N3), hay una cuadrícula con las reglas del Teorema S. Usa la cadena es, ninguna banda y bloques con varias filas $H$. Su única unidad es $(n - 3, 0, 0)$ (§4).
- **La franja completa.** Vale para todo $n$ impar $\ge 5$ y todo $m$ impar $\ge 5$. Todo vector del modelo por punto de la franja con $V_3 \ge 1$ tiene una solución de DS′, de DS″ o la cuadrícula de la §4. Con $k = 0$ vale Stanley sin hipótesis extra. Eso incluye toda la franja alta y todo $m = 5$. Con $k \ge 1$ hacen falta las unidades de TEOREMA_R_SAT_BANDAS. Con $n \le 17$ las da la Conjetura F′, comprobada allí (§3 y §5). [UNIDADES.md](UNIDADES.md) las da para todo $n$.
- **Prueba asistida.** La aritmética del Teorema de la franja alta es una fórmula de Presburger. z3 la decide para todo parámetro. La prueba de la cuadrícula es a mano (§4).
- **La conjetura del residuo es falsa.** TEOREMA_R, §6, la propuso. $(9, 17, 0, 32, 0, 6)$ está en el modelo, no cumple R, tiene $\Delta = 7$ y $C = p\mu$. Lo cubre el Teorema de la franja (§7).
- **Revisión.** Una revisión independiente no halló errores de prueba. Halló un enunciado más fuerte que lo probado y detalles de redacción. Esta versión los corrige. Ver [REVISION_FRANJA.md](REVISION_FRANJA.md).
- **Lo que falta.** Nada en la franja: [UNIDADES.md](UNIDADES.md) da las unidades para todo $n$. Fuera de la franja, [TEOREMA_PAR.md](TEOREMA_PAR.md) prueba $m$ par y [TEOREMA_IMPAR.md](TEOREMA_IMPAR.md) prueba $m$ impar con $\delta > p$.

## 1. Lema del modelo

El modelo por punto es el de [busquedas_cuadrados/barrido.py](busquedas_cuadrados/barrido.py), función `factible`. Cada punto $q$ de $Q$ tiene números $h_q, c_q, v_q, t_q \ge 0$ con
$$h_q + 2c_q + 2v_q + 3t_q \le m, \qquad h_q + c_q \le n - 1,$$
y sumas $2H$, $2C$, $V$ y $V_3$. Cada punto $r$ de peso $a$ tiene números $h_r, c_r, v_r, t_r \ge 0$ con $2h_r + 2c_r + v_r + t_r \le n$, y sumas $H$, $2C$, $2V$ y $3V_3$.

**Lema del modelo.** Sea un vector del modelo por punto con $m$ impar. Entonces:

- (N1) $\Delta \ge 0$;
- (N2) $V + V_3 \le \mu - 2 + 2\delta$;
- (N3) $H \le p - 2 + 2\delta$;
- (N4) si $\delta \le p$, vale $\mu \le n$; si $\delta \le 0$, vale $\mu \le n - 1$.

*Prueba de (N1).* Sumamos la primera desigualdad en los puntos de $Q$.

*Prueba de (N2).* Vale $2c_q \le m$, luego $c_q \le \mu$. Ponemos $d_q = \mu - c_q \ge 0$. La suma de los $d_q$ es $n\mu - 2C = \mu - 2 + 2\delta$. Cada punto cumple $2v_q + 3t_q \le 2d_q + 1$. Si $v_q + t_q \ge d_q + 1$, entonces $2v_q + 3t_q \ge 2d_q + 2 + t_q$: absurdo. Luego $v_q + t_q \le d_q$. Sumando, $V + V_3 \le \mu - 2 + 2\delta$.

*Prueba de (N3).* Vale $2c_r \le n$, luego $c_r \le p$. Ponemos $e_r = p - c_r \ge 0$. La suma de los $e_r$ es $mp - 2C = p - 2 + 2\delta$. Cada punto cumple $2h_r + v_r + t_r \le 2e_r + 1$. Luego $h_r \le e_r$. Sumando, $H \le p - 2 + 2\delta$.

*Prueba de (N4).* Sumando $h_q + c_q \le n - 1$ queda $2C \le n(n - 1) = 2pn$. Así $p\mu + 1 - \delta \le pn$, y $\mu \le n + (\delta - 1)/p$. Con $\delta \le p$ vale $\mu < n + 1$. Con $\delta \le 0$ vale $\mu < n$. $\square$

La Observación de TEOREMA_R_SAT, §8, es (N4). (N2) con $V_3 \ge 1$ da $\delta \ge (3 - \mu)/2$. Mejora en uno la cota O17 cuando $\mu$ es par.

## 2. Teorema de la franja

**Teorema de la franja.** Sea $n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$, $V_3 \ge 1$ y $\delta \le p$. Supongamos (N1) a (N4) y $H \le p - \delta$. Entonces hay $k$ con $\max(0, -\delta) \le k \le p - 1$ tal que vale la hipótesis R-sat con $k$ bandas. Con $k = 0$ es la hipótesis R-sat. Con $m = 5$ vale $k = 0$.

Con $\delta \le 0$, (N3) da $H \le p - \delta$, pues $p - 2 + 2\delta \le p - \delta$.

*Prueba.* Ponemos $k_0 = \max(0, -\delta)$ e
$$Y = 3V_3 + 2V + 4 - m - 6\delta.$$
Dos cotas de $Y$:

- (Y1) $Y \le V_3 - 1 - 2\delta$. En efecto, $Y = 2(V + V_3) + V_3 + 3 - 2\mu - 6\delta$, y (N2) acota $V + V_3$.
- (Y2) $Y \le 2(p - \delta - H)$. En efecto, (N1) da $2V + 3V_3 \le 2p + 2\mu - 3 + 4\delta - 2H$.

De (N2) y $V_3 \ge 1$ sale $V_3 - 1 - 2\delta \le \mu - 3$. Con (N4), $\lceil (\mu - 3)/2 \rceil \le p - 1$. Con $m = 5$ queda $V_3 - 1 - 2\delta \le -1$: vale $\delta \ge 1$, y (Y1) da $Y \le -1$. Así el caso A da $k = 0$. Usamos $G = 0$ y $k_6 = 0$. Las condiciones (B1) a (B6) son las de TEOREMA_R_SAT_BANDAS, §1.

*Caso A: $V_3 \ge 2(\delta + k_0)$.* Ponemos $k = \max(k_0, \lceil Y/2 \rceil)$ y $k_T = \delta + k$. No hay otros bloques con déficit.

- $k \le p - 1$. Si $k = \lceil Y/2 \rceil$, (Y1) da $k \le \lceil (\mu - 3)/2 \rceil$. Si $k = k_0 = -\delta > 0$, (N2) da $-2\delta \le \mu - 3$.
- (B1) $Z = p - \delta - k - H \ge 0$. Si $k = \lceil Y/2 \rceil$, lo da (Y2). Si $k = k_0$ y $\delta \ge 0$, lo da $H \le p - \delta$. Si $k = k_0 = -\delta$, queda $Z = p - H$, y (N3) da $H < p$.
- (B2) $c_F = V_3 - 2\delta - 2k \ge 0$. Si $k = k_0$, es el caso. Si no, $2k \le Y + 1 \le V_3 - 2\delta$ por (Y1).
- (B3) $v_F = V + 2k + 1 \ge 1$.
- (B4) $3c_F + 2v_F = 3V_3 + 2V + 2 - 6\delta - 2k$. Es $\le m - 2$ si y solo si $2k \ge Y$.
- (B5) $G = 0$, y $\varphi = 1$ pues $v_F \ge 1$.
- (B6) $k_6 = 0$.

*Caso B: $V_3 < 2(\delta + k_0)$.* Entonces $\delta \ge 1$, $k_0 = 0$ y $V_3 \le 2\delta - 1$. Ponemos $k = 0$. (B1) vale por $H \le p - \delta$: $Z = p - \delta - H \ge 0$.

- *B1: $V = 0$ y $V_3$ impar.* Ponemos $k_T = (V_3 - 1)/2 \le \delta - 1$ y $k_0' = \delta - k_T$ bloques $D_0$. Queda $c_F = 1$ y $v_F = 1$. (B4) pide $5 \le m - 2$: vale con $m \ge 7$. $\varphi = 1$. Con $m = 5$, un $D_2$ reemplaza a un $D_0$, pues $k_0' \ge 1$. Toma la vertical: queda $v_F = 0$, y (B4) pide $3 \le m - 2$.
- *B2: los demás.* Ponemos $k_T = \lfloor V_3/2 \rfloor$ y $k_5 = V_3 - 2k_T$. Vale $k_T + k_5 \le \delta$. Queda $c_F = 0$. Sin $D_4$ ni $D_2$, $v_F = v_{\max} = V + 1 - k_5$. Cada $D_4$ baja $v_F$ en 2 y cada $D_2$ en 1. Con todos los bloques restantes como $D_4$, $v_F$ baja a $V + V_3 + 1 - 2\delta$. Por (N2), eso es $\le \mu - 1$. Elegimos $v_F = \min(v_{\max}, \mu - 1)$. Los bloques que sobran son $D_0$.
  - (B3) y (B4): $0 \le v_F \le \mu - 1$, y $2v_F \le m - 3$.
  - (B5): si $k_T \ge 1$, vale $v_F \ge 1$. En efecto, $v_{\max} \ge 1$ salvo con $V = 0$ y $k_5 = 1$, que es B1. Y $\mu - 1 \ge 1$.

En los dos casos vale la hipótesis R-sat con $k$ bandas. $\square$

**El contenido.** El caso A es el patrón de los 36 vectores de TEOREMA_R_SAT_BANDAS, §4: bloques $D_T$, pares llenos y la columna libre. Cada banda permite un $D_T$ más. El caso B tiene pocas ternas: los $D_4$ y $D_2$ sacan verticales de la columna libre. No usa bandas.

## 3. Corolario

**Corolario.** Sea una configuración con $|Q| = n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$, $V_3 \ge 1$ y $\delta \le p$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Supongamos $H \le p - \delta$. Con $\delta \le 0$ vale siempre, por (N3). Entonces DS″ tiene solución con $U = \{n - 3 - 2k, \dots, n - 3\}$, para el $k$ del teorema. Si $G_Q^0$ contiene esas unidades, vale Stanley para todo $w \ge a$.

*Prueba.* El vector de una configuración está en el modelo por punto. El Lema del modelo da (N1) a (N4). El Teorema de la franja da la hipótesis R-sat con $k$ bandas. Con $k = 0$ rige el Teorema R-sat de [TEOREMA_R_SAT.md](TEOREMA_R_SAT.md): da DS′ y Stanley. Pide $m \ge 5$ y $\delta \ge 0$, y $k = 0$ da $\delta \ge 0$. Con $k \ge 1$, TEOREMA_R_SAT_BANDAS da la solución de DS″ y Stanley con las unidades. $\square$

**Las unidades.** Con $n \le 17$, todo $Q$ simple de rango tres tiene un $G_Q^0$ con la cara $F$ (TEOREMA_R_SAT_BANDAS, §3). Así, con $n \le 17$, el corolario da Stanley sin hipótesis extra. Con $n \ge 19$ las da [UNIDADES.md](UNIDADES.md), sin punto bueno ni Conjetura F′. El $k$ puede llegar a $p - 1$: entonces $U$ da todas las unidades de $F$. Con $k = 0$, la única unidad es $n - 3$, y la da el Lema 4. Así, con $m = 5$, vale Stanley sin hipótesis extra.


## 4. Teorema de la franja alta

Ponemos $u = H - (p - \delta)$, $\alpha = V + 1$ y $b = V_3$. El programa llama `a` a $\alpha$. La franja alta es $u \ge 1$. Allí vale $\delta \ge 1$, pues (N3) da $u \le 3\delta - 2$. Las cotas del Lema del modelo quedan así:

- (N1) $3b + 2\alpha + 2u \le m - 2 + 6\delta$, pues $\Delta = m - 2 + 6\delta - 2u - 2\alpha - 3b$.
- (N2) $\alpha + b \le \mu - 1 + 2\delta$.
- (N3) $u \le 3\delta - 2$.

**Teorema de la franja alta.** Sea $n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$, $V_3 \ge 1$ y $1 \le \delta \le p$. Supongamos $u \ge 1$, (N1), (N2) y (N3). Entonces hay una cuadrícula que cumple, para todo $w \ge a$, las cuatro reglas del Teorema S (SEGMENTOS, §3). Usa la cadena es y ninguna banda. Su única unidad es $(n - 3, 0, 0)$.

**Corolario.** Sea una configuración con esos números. Cada recta mixta de tres o más puntos es de uno de los cuatro tipos. Entonces vale Stanley para todo $w \ge a$, sin hipótesis extra.

*Prueba del corolario.* El vector está en el modelo por punto. El Lema del modelo da (N1) a (N3). El teorema da la cuadrícula. Con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(Q) = 3$. El Lema 4 da $(n - 3, 0, 0) \in G_Q^0$. El final de la prueba del Teorema S da Stanley. $\square$

**Los bloques.** Cada par es un bloque. El segmento de $L_k$ es $H^h S^s$: $h$ filas $H$ arriba de $s$ cuadrados. DS′ pone las filas $H$ en los dos extremos del segmento. Aquí van todas arriba. La zona de $L_k$ tiene $m - h - 2s$ filas. La zona de $R_k$ tiene una fila más si $h \ge 1$. Esa fila es el $0$ junto a la $H$ superior. Debajo de la zona de $R_k$ siguen $h - 1$ ceros, junto a las otras $H$, y los frentes.

Usamos $p - \delta$ bloques $H$, con $s = \mu$ y $h = 1$. Usamos $\delta$ bloques con un cuadrado menos, con $s = \mu - 1$ y $h \in \{0, 1, 2, 3\}$. Sus zonas tienen $3 - h$ y $3 - h + [h \ge 1]$ filas: $(3,3)$, $(2,3)$, $(1,2)$ y $(0,1)$. Cada zona lleva de arriba abajo ternas, verticales y ceros.

| tipo | $h$ | zona de $L$ | zona de $R$ | ternas | verticales | clase |
|---|---|---|---|---|---|---|
| $H$ | 1 ($s = \mu$) | — | $0$ | 0 | 0 | terminal |
| $D_T$ | 0 | $2a, a, 0$ | $2a, a, 0$ | 2 | 0 | cadena |
| $D_5$ | 0 | $2a, a, 0$ | $a, 0, 0$ | 1 | 1 | terminal |
| $D_3$ | 0 | $0, 0, 0$ | $2a, a, 0$ | 1 | 0 | necesitado |
| $D_4$ | 0 | $a, 0, 0$ | $a, 0, 0$ | 0 | 2 | terminal |
| $D_2$ | 0 | $a, 0, 0$ | $0, 0, 0$ | 0 | 1 | terminal |
| $D_0$ | 0 | $0, 0, 0$ | $0, 0, 0$ | 0 | 0 | neutro |
| $DH_t$ | 1 | $a, 0$ | $2a, a, 0$ | 1 | 1 | cadena |
| $DH_c$ | 1 | $0, 0$ | $2a, a, 0$ | 1 | 0 | necesitado |
| $DH_v$ | 1 | $a, 0$ | $a, 0, 0$ | 0 | 2 | terminal |
| $DH_l$ | 1 | $a, 0$ | $0, 0, 0$ | 0 | 1 | terminal |
| $DH_0$ | 1 | $0, 0$ | $0, 0, 0$ | 0 | 0 | neutro |
| $DH2_v$ | 2 | $0$ | $a, 0$ | 0 | 1 | neutro |
| $DH2_0$ | 2 | $0$ | $0, 0$ | 0 | 0 | neutro |
| $H_1$ | 3 | — | $0$ | 0 | 0 | terminal |

La clase mira la fila $0$. Un bloque **cadena** tiene $2a$ en $R$ y celda no nula en $L$. Un bloque **necesitado** tiene $2a$ en $R$ y $0$ en $L$. Un bloque **terminal** no tiene $2a$ en $R$ y tiene celda no nula en $L$. Un bloque **neutro** no tiene $2a$ en $R$ y tiene $0$ en $L$.

**La elección.** Sea $x_h$ la cantidad de bloques con un cuadrado menos y $h$ filas $H$. Pide $x_0 + x_1 + x_2 + x_3 = \delta$ y $x_1 + 2x_2 + 3x_3 = u$. Probamos las opciones $(x_2, g) = (0,0), (0,1), (1,0), (1,1)$, en ese orden. Cada opción fija
$$x_3 = \max\Bigl(0,\ \Bigl\lceil \tfrac{u - \delta - x_2}{2} \Bigr\rceil,\ \Bigl\lceil \tfrac{u - 2x_2 - \alpha}{3} \Bigr\rceil\Bigr),\quad x_1 = u - 2x_2 - 3x_3,\quad x_0 = \delta - x_1 - x_2 - x_3.$$
Pide $x_0 \ge 0$, $x_1 \ge 0$ y $g \le \alpha$. Deja $g$ verticales en la columna libre. Reparte el resto así:

1. Pone ternas de a dos en los bloques con $h = 0$: son $D_T$.
2. Pone una terna en cada bloque con $h = 1$, mientras haya.
3. Si sobra una terna y un bloque con $h = 0$, la pone allí.
4. Da una vertical a la zona de $L$ de cada bloque con $h = 1$ y terna: son $DH_t$. Sin vertical son $DH_c$.
5. Completa el bloque del paso 3 con una vertical: es $D_5$. Sin vertical es $D_3$.
6. Da dos verticales a cada bloque libre con $h = 1$, y luego a cada uno con $h = 0$. Un sobrante impar da $DH_l$ o $D_2$. Luego da una vertical al bloque con $h = 2$.
7. Lo que queda va a la columna libre: $c_F$ ternas y $v_F$ verticales.

La opción **sirve** si $3c_F + 2v_F \le m - 2$ y vale la condición de orden

(O) $\max(N, [K \ge 1]) \le T + \varphi$.

Aquí $N$, $K$ y $T$ cuentan los bloques necesitados, cadena y terminales. Los $p - \delta$ bloques $H$ cuentan en $T$. Vale $\varphi = 1$ si $c_F + v_F \ge 1$.

**El orden.** Primero van los bloques neutros. Luego cada necesitado salvo el último, seguido de un terminal. Luego los demás terminales. Si $\varphi = 0$ y hay cadena o necesitados, guardamos un terminal para el final. Luego van el último necesitado y los bloques cadena. Si $\varphi = 0$, cierra el terminal guardado. (O) da los terminales que pide este orden.

**La columna libre.** Lleva $c_F$ ternas, $v_F$ verticales y ceros. Sus filas $m - 2$ y $m - 1$ llevan $a$ y $0$: es la cadena es. El último par cambia sus filas $m - 2$ y $m - 1$ de $(a, 0)$ a $(w + a, w)$.

*Prueba de la cuadrícula.* Revisamos lo que cambia frente al Teorema S.

- *Conteo.* Los cuadrados suman $(p - \delta)\mu + \delta(\mu - 1) + 1 = C$, con el de la cadena. Las filas $H$ suman $(p - \delta) + u = H$. Las ternas suman $V_3$. Las verticales suman $\alpha = V + 1$: la cadena pide una más (SEGMENTOS, §2, Conteo).
- *Regla de enfrentamiento.* Cada $2a$ de una zona de $R$ está en la fila $0$. Esos bloques son cadena o necesitados. El orden pone detrás un bloque con celda no nula en la fila $0$ de $L$. El último bloque enfrenta la columna libre solo con $\varphi = 1$; entonces su fila $0$ no es nula. Las $2a$ de $L$ están en $D_T$ y $D_5$, en la fila $0$. Enfrentan la $2a$ o la $a$ de su propio $R$.
- *Filas $H$ apiladas.* Una $w$ arriba de otra $w$ salta $0$. La última $H$ está arriba de una $w + a$. La monotonía vertical admite ese par, como en el Teorema S (SEGMENTOS, §3). Cada $w$ de una fila $H$ enfrenta un $0$ de $R$. La de arriba enfrenta el último cero de la zona. Las otras enfrentan los ceros junto a las $H$. Así cada una es pura: a su derecha hay $d - w = 0$. El Teorema S usa estos mismos hechos.
- *La cadena es.* Todo bloque termina en $S$, pues $s \ge \mu - 1 \ge 1$.
- *Lo demás.* Las zonas, los frentes, los bordes y la última columna son los del Teorema S. Cada bloque de una zona termina en $0$. $\square$

*Prueba de la aritmética.* Falta ver que alguna opción sirve. El modo `z3` de [segmentos/franja_alta.py](segmentos/franja_alta.py) escribe las cuatro opciones como fórmulas lineales. Usa cocientes enteros por constantes. Los parámetros son $\mu$, $\delta$, $u$, $\alpha$, $b$ y $p - \delta$. Pide $\mu \ge 2$, $\delta, u, \alpha, b \ge 1$, $p - \delta \ge 0$, (N1), (N2) y (N3). Busca parámetros donde las cuatro opciones fallan. z3 responde `unsat`. Es aritmética de Presburger, que es decidible. Así la elección sirve con todo $n$ impar y todo $m$ impar $\ge 5$. El mismo modo compara las fórmulas con el programa en todo vector con $n \le 13$. Coinciden en los 64.487 vectores. El registro es `segmentos/franja_alta_z3.log`. La §10 escribe las fórmulas. La revisión observó que basta $u \le 3\delta$ en lugar de (N3). La prueba no usa (N4). $\square$

**Por qué alcanza.** Una guía, no la prueba. Sea $S_3 = 2x_0 + x_1$ la cantidad de zonas de tres filas. Sea $S_2 = x_1 + x_2$ la de zonas de dos filas útiles. Supongamos $b \ge S_3$ y $\alpha - g \ge S_2$. Entonces
$$3c_F + 2v_F = 3b + 2\alpha - 6x_0 - 5x_1 - 2x_2.$$
Escribimos $\delta$ y $u$ con las $x_h$. (N1) da $3b + 2\alpha \le m - 2 + 6x_0 + 4x_1 + 2x_2$. Luego $3c_F + 2v_F \le m - 2 - x_1$. Las demás situaciones piden la fórmula de $x_3$. El término $\lceil (u - \delta - x_2)/2 \rceil$ da $x_0 \ge 0$. El término $\lceil (u - 2x_2 - \alpha)/3 \rceil$ da $x_1 \le \alpha$: cada bloque con $h = 1$ recibe una vertical. Con $g = 1$, la columna libre guarda una vertical para $\varphi$. Con $x_2 = 1$ se arregla la paridad de $u$.

## 5. La franja completa

**Corolario de la franja.** Sea una configuración con $|Q| = n \ge 5$ impar, $m \ge 5$ impar, $V_3 \ge 1$ y $C \ge p\mu + 1 - p$. Cada recta mixta de tres o más puntos es de uno de los cuatro tipos. Entonces hay una solución de DS′, de DS″ o la cuadrícula de la §4.

- Si $H \le p - \delta$, el Teorema de la franja da R-sat con $k$ bandas. Con $k = 0$ es DS′ y vale Stanley sin hipótesis extra. Con $k \ge 1$ vale Stanley si $G_Q^0$ contiene $\{n - 3 - 2k, \dots, n - 3\}$ (§3).
- Si $H > p - \delta$, el Teorema de la franja alta da Stanley sin hipótesis extra.

*Prueba.* El vector está en el modelo por punto. El Lema del modelo da (N1) a (N4). Con $\delta \le 0$, (N3) da $H \le p - \delta$. $\square$

**Las unidades.** Con $n \le 17$, la Conjetura F′ vale (TEOREMA_R_SAT_BANDAS, §3). Así, con $n \le 17$, vale Stanley en toda la franja con $m \ge 5$ y $V_3 \ge 1$. Con $m = 5$ vale $k = 0$: Stanley vale para todo $n$. Con $n \ge 19$ y $k \ge 1$, [UNIDADES.md](UNIDADES.md) da las unidades. Con $\delta \le -1$ vale siempre $k \ge 1$, pues $k \ge -\delta$.


## 6. Cómputo

[segmentos/franja.py](segmentos/franja.py) implementa el Teorema de la franja. [segmentos/franja_alta.py](segmentos/franja_alta.py) implementa el Teorema de la franja alta. Los recorridos usan las cotas (N1) a (N3) y $\mu \le n$, no el modelo por punto. Así cubren más vectores que el modelo.

| modo | qué hace | rango | vectores | fallas |
|---|---|---|---|---|
| `franja.py aritmetica 41 7` | controla (B1) a (B6) con la elección de la §2 | $n \le 41$, $m \ge 7$ | 24.832.149 | 0 |
| `franja.py aritmetica 41 5 5` | lo mismo con $m = 5$ | $n \le 41$ | 161.158 | 0 |
| `franja.py cuadriculas 15 7` | construye y verifica cada cuadrícula | $n \le 15$, $m \ge 7$ | 71.329 | 0 |
| `franja.py cuadriculas 41 5 5` | lo mismo con $m = 5$ | $n \le 41$ | 161.158 | 0 |
| `franja_alta.py aritmetica 41` | controla la elección de la §4 | $n \le 41$ | 60.077.879 | 0 |
| `franja_alta.py cuadriculas 17` | construye y verifica cada cuadrícula | $n \le 17$ | 317.967 | 0 |
| `franja_alta.py z3` | decide la aritmética de la §4 | todo $n$, todo $m \ge 5$ | — | `unsat` |

En la franja con $H \le p - \delta$ y $m \ge 7$, la elección usa $k = 0$ en 21.121.045 vectores. Usa $k \ge 1$ en 3.711.104. El mayor $k$ es 19, con $n = 41$. Con $m = 5$ usa siempre $k = 0$. En la franja alta, la primera opción que sirve es $(x_2, g) = (0, 0)$ en 59.079.961 vectores, $(0, 1)$ en 10.533, $(1, 0)$ en 986.967 y $(1, 1)$ en 418.

La elección de la §2 no busca el menor $k$. En 10 de los 36 vectores de TEOREMA_R_SAT_BANDAS, §4, da $k = 2$. Allí basta $k = 1$ con $G = 1$ (REVISION_FRANJA, O8). Así, los conteos de $k$ miden la elección, no las bandas necesarias.

El verificador es `bandas.verificar_cuadricula`. Controla las cuatro reglas para todo $w \ge a$, celda por celda. Usa $U = \{n - 3 - 2k, \dots, n - 3\}$.

**Un control cruzado.** `franja.py resto` recorre la franja alta con $n \le 17$ y $m \ge 7$. Prueba R, R′, R-es y R-ew, en ese orden. Todo vector cumple alguna: 303.735 R, 4.958 R′ y 1.350 R-es o R-ew. Este control es anterior al Teorema de la franja alta.

## 7. La conjetura del residuo

TEOREMA_R, §6, cierra con una conjetura de la revisión. Dice: un vector del residuo con $\Delta \ge 2$ tiene $m$ impar y $\delta_R \le 2$ o $C \ge p\mu + 1$. Allí $\delta_R = 2(n\mu - 2C - V - V_3)$. Valía en los rangos de TEOREMA_R, §5, y con $\delta_R \le 6$ y $nm \le 150$.

**Es falsa.** El vector $(9, 17, 0, 32, 0, 6)$ está en el modelo por punto: lo dice `barrido.factible`. No cumple R. Tiene $\Delta = 7$, $\delta_R = 4$ y $C = 32 = p\mu$. Vale $nm = 153$: queda fuera del control de la revisión. Lo cubren R-es y el Teorema de la franja. Lo mismo pasa con $(11, 17, 0, 40, 0, 6)$.

Otra familia cruza el borde de la franja. Ejemplos: $(11, 21, 0, 45, 6, 12)$ y $(13, 21, 1, 55, 6, 12)$. Están en el modelo y no cumplen R. Tienen $\Delta = 3$ y $\delta_R = 4$. En los recorridos aparecen solo con $m \ge 21$ y $V_3 \ge 12$. Los cubren R′ y R-es. El segundo está en la franja alta: también lo cubre la §4.

## 8. Lo que falta

- **Fuera de la franja.** Con $m$ par, y con $m$ impar y $\delta > p$, el residuo total halló solo R, R′, R-es y R-ew. [TEOREMA_PAR.md](TEOREMA_PAR.md) lo prueba con $m$ par, para todo $n$. [TEOREMA_IMPAR.md](TEOREMA_IMPAR.md) lo prueba con $m$ impar y $\delta > p$. La familia de la §7 muestra que R sola no alcanza.
- **Las unidades con $n \ge 19$.** Resueltas: [UNIDADES.md](UNIDADES.md) las da para todo $n$.
- **Una prueba a mano de la aritmética de la §4.** La guía de la §4 cubre el caso principal.

## 9. Reproducción

Desde `segmentos/`:

```
python3 franja.py aritmetica 41 7       # Teorema de la franja, m >= 7: (B1)-(B6), n <= 41
python3 franja.py aritmetica 41 5 5     # lo mismo con m = 5
python3 franja.py cuadriculas 15 7      # construye y verifica, m >= 7, n <= 15
python3 franja.py cuadriculas 41 5 5    # lo mismo con m = 5, n <= 41
python3 franja.py resto 17              # franja alta, m >= 7: R, R′, R-es o R-ew
python3 franja_alta.py z3               # franja alta: decide la aritmética para todo n y m
python3 franja_alta.py aritmetica 41    # franja alta: la elección, n <= 41
python3 franja_alta.py cuadriculas 17   # franja alta: construye y verifica, n <= 17
```

Los registros son `segmentos/franja_*.log` y `segmentos/franja_alta_*.log`. Los de `franja.py` con $m \ge 7$ salieron de la versión sin MMIN. Con $m \ge 7$ la elección no cambió.

## 10. Las fórmulas de z3 de la §4

Esta sección escribe las fórmulas de `opciones_z3` en [segmentos/franja_alta.py](segmentos/franja_alta.py). Los parámetros son $\mu$, $\delta$, $u$, $\alpha$, $b$ y $T_0 = p - \delta$. Escribimos $[P] = 1$ si vale $P$, y $[P] = 0$ si no. Cada opción $(x_2, g)$ calcula, en orden:

- $x_3$, $x_1$ y $x_0$, con la fórmula de la §4; $\alpha_1 = \alpha - g$.
- $k_T = \min(x_0, \lfloor b/2 \rfloor)$ y $b_1 = b - 2k_T$: los $D_T$.
- $r_1 = \min(x_1, b_1)$ y $b_2 = b_1 - r_1$: las ternas en bloques con $h = 1$.
- $r_0 = [b_2 \ge 1 \text{ y } x_0 - k_T \ge 1]$ y $b_3 = b_2 - r_0$: la terna del paso 3.
- $t_1 = \min(r_1, \alpha_1)$ y $\alpha_2 = \alpha_1 - t_1$: los $DH_t$.
- $d_5 = [r_0 = 1 \text{ y } \alpha_2 \ge 1]$, $d_3 = r_0 - d_5$ y $\alpha_3 = \alpha_2 - d_5$.
- $\ell_1 = x_1 - r_1$, $d_v = \min(\ell_1, \lfloor \alpha_3/2 \rfloor)$ y $\alpha_4 = \alpha_3 - 2d_v$: los $DH_v$.
- $d_l = [\ell_1 > d_v \text{ y } \alpha_4 \ge 1]$ y $\alpha_5 = \alpha_4 - d_l$: el $DH_l$.
- $\ell_0 = x_0 - k_T - r_0$, $d_4 = \min(\ell_0, \lfloor \alpha_5/2 \rfloor)$ y $\alpha_6 = \alpha_5 - 2d_4$.
- $d_2 = [\ell_0 > d_4 \text{ y } \alpha_6 \ge 1]$ y $\alpha_7 = \alpha_6 - d_2$.
- $e_2 = [x_2 = 1 \text{ y } \alpha_7 \ge 1]$ y $\alpha_8 = \alpha_7 - e_2$: el $DH2_v$.
- $c_F = b_3$, $v_F = \alpha_8 + g$ y $\varphi = [c_F + v_F \ge 1]$.
- $N = d_3 + r_1 - t_1$, $K = k_T + t_1$ y $T = T_0 + x_3 + d_5 + d_4 + d_2 + d_v + d_l$.

La opción sirve si $x_1 \ge 0$, $x_0 \ge 0$, $g \le \alpha$, $3c_F + 2v_F \le 2\mu - 1$ y $\max(N, [K \ge 1]) \le T + \varphi$.

La negación del teorema pide $\mu \ge 2$, $\delta, u, \alpha, b \ge 1$ y $T_0 \ge 0$. Pide (N1) $3b + 2\alpha + 2u \le 2\mu - 1 + 6\delta$, (N2) $\alpha + b \le \mu - 1 + 2\delta$ y (N3) $u \le 3\delta - 2$. Pide que las cuatro opciones fallen. Los mínimos, máximos y corchetes son `If` de z3. Los cocientes son por 2 y por 3. z3 responde `unsat`.
