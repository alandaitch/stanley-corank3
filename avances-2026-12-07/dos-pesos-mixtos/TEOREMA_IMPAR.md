# Teorema m impar

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el punto 1a con $|Q| = n$ impar. Las rectas mixtas de tres o más puntos son de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$, con $w \ge a$. La notación es la de [TEOREMA_R.md](TEOREMA_R.md), [TEOREMA_R_ES.md](TEOREMA_R_ES.md) y [TEOREMA_PAR.md](TEOREMA_PAR.md). Escribimos $n = 2p + 1$, $N = n - 1$ y $\Delta = nm - 4C - 2H - 2V - 3V_3$. Esta nota trata $m$ impar fuera de la franja de [FRANJA.md](FRANJA.md). Ponemos $m = 2\mu + 1$, $M = \lfloor m/3 \rfloor$ y $r = m - 3M$. Como en FRANJA, $\delta = p\mu + 1 - C$. Ponemos también $\delta_R = 2(n\mu - 2C - V - V_3)$. TEOREMA_R, §1, y TEOREMA_R_PRIMA llaman $\delta$ a $\delta_R$.

- **Teorema m impar.** Sea un vector del modelo por punto con $n \ge 5$ impar, $m \ge 5$ impar, $C \ge 1$, $V_3 \ge 1$ y $\delta > p$. Vale la hipótesis R, la R′, la R-es o la R-ew. Una de diez elecciones sirve (§2).
- **Prueba asistida.** La prueba parte la negación del teorema en quince casos. Cada caso se reduce a una fórmula de Presburger. z3 la decide para todo $n$ y todo $m$: no tiene solución (§2).
- **Sin $m = 3$.** Con $m = 3$, $C \ge 1$ y $V_3 \ge 1$ no coexisten (§3).
- **Corolario m impar.** Sea una configuración con $n \ge 5$ impar, $m$ impar, $C \ge 1$ y $V_3 \ge 1$. Supongamos $\delta > p$. Entonces vale Stanley para todo $w \ge a$. A lo sumo usa la unidad $(n - 3, 0, 0)$, que da el Lema 4 de TRES_MAS_UNO (§3).
- **Estado del punto 1a.** Sea $n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Vale Stanley para todo $m$. La parte de la franja que pide bandas necesita unidades de la cara $F$. [UNIDADES.md](UNIDADES.md) las da para todo $n$ (§4). La cadena usa pruebas asistidas: z3 en TEOREMA_PAR, en la franja alta y en esta nota. La Conjetura F′ con $n \le 17$ es un cómputo.
- **Cómputo.** [segmentos/impar.py](segmentos/impar.py) recorre un conjunto de vectores que contiene al modelo y construye cuadrículas. No halló fallas (§5).
- **Revisión.** [REVISION_TEOREMA_IMPAR.md](REVISION_TEOREMA_IMPAR.md), con una codificación z3 propia. No halló errores ni huecos. Corregimos sus siete hallazgos menores.
- **Lo que falta.** Nada en el punto 1a con $n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$: [UNIDADES.md](UNIDADES.md) da las unidades.

## 1. Hechos del modelo con m impar

**El modelo por punto.** Es el de TEOREMA_PAR, §1. Usamos estas restricciones, entre otras. Cada punto $q$ de $Q$ tiene números $h_q, c_q, v_q, t_q \ge 0$ con $h_q + 2c_q + 2v_q + 3t_q \le m$ y $c_q \le C$. Sus sumas son $2H$, $2C$, $V$ y $V_3$. Cada punto $b$ de peso $a$ tiene números $h_b, c_b, v_b, t_b \ge 0$ con $2h_b + 2c_b + v_b + t_b \le n$. Sus sumas son $H$, $2C$, $2V$ y $3V_3$. Ponemos $\sigma_q = m - h_q - 2c_q - 2v_q - 3t_q \ge 0$. La suma de los $\sigma_q$ es $\Delta$.

**Paridad.** Como $m$ es impar, $r$ y $M$ tienen distinta paridad. Así $r = 1$ da $M$ par, y $r \in \{0, 2\}$ da $M$ impar.

**Hechos del modelo.** Sea un vector del modelo por punto con $m$ impar y $C \ge 1$.

- (N1) $\Delta \ge 0$.
- (N2) $V + V_3 \le n\mu - 2C$. Es la (N2) de FRANJA, §1, pues $n\mu - 2C = \mu - 2 + 2\delta$. Luego $\delta_R \ge 0$.
- (N3) $2C + H \le pm$. Es la (N3) de FRANJA y la (H2) de TEOREMA_PAR.
- (H1) $t_q \le M$, pues $3t_q \le m$.
- (H5) Sea $T$ la cantidad de puntos de $Q$ con $t_q = M$. Entonces $V_3 \le n(M - 1) + T$ (TEOREMA_PAR, H5).
- (H6) Si $r = 1$, vale $T \le 2H + \Delta$ y $T \le n - 2$ (TEOREMA_PAR, H6). Sus pruebas no usan la paridad de $m$.
- (H7) Si $r = 0$, vale $T \le n - 2$. Un punto con $t_q = M$ cumple $3t_q = m$, luego $c_q = 0$. Al menos dos puntos tienen $c_q \ge 1$ (TEOREMA_PAR, H4).

Con $r = 2$ usamos solo $T \le n$. Un punto con $t_q = M$ admite allí $c_q = 1$.

**La regla de $O$ con $m$ impar.** TEOREMA_R, §3, da la regla general de $O(K, m, \tau)$. Sea $K \ge 2$ par. Con $m$ impar queda así:

- si $M$ es impar, $O = \max(K - \tau,\ \tau \bmod 2)$;
- si $M$ es par, $O = \max(K - \tau,\ \tau \bmod 2,\ \tau - K(M - 1))$;
- en los dos casos, $O$ es finito si y solo si $\tau \le KM$.

*Prueba.* Una caja con $t$ treses tiene resto $m - 3t$. Es impar si y solo si $t$ es par. Sea $j$ la cantidad de cajas con $t$ impar. Así $O = K - j$, y buscamos el mayor $j$ factible. Por TEOREMA_R, §3, y su recíproca inmediata, $j$ es factible si y solo si $\tau \equiv j \pmod 2$ y $j \le \tau \le jM_i + (K - j)M_p$. Aquí $M_i$ y $M_p$ son el mayor impar y el mayor par $\le M$. La cota $j \le \tau$ dice que cada caja con $t$ impar lleva un tres o más. Además $j \le K$.

Con $M$ impar, una caja con $t$ par lleva a lo sumo $M - 1$ treses. La cota superior es $\tau \le jM + (K - j)(M - 1) = K(M - 1) + j$. Si $\tau \le K$, sirve $j = \tau$, y $O = K - \tau$. Si $\tau > K$, el mayor $j$ es $K - (\tau \bmod 2)$, pues $K$ es par. Cumple la cota superior si y solo si $\tau \le KM$. Entonces $O = \tau \bmod 2$, y $K - \tau < 0$.

Con $M$ par, una caja con $t$ impar lleva a lo sumo $M - 1$ treses. La cota superior es $\tau \le j(M - 1) + (K - j)M = KM - j$. El mayor $j$ es el mayor entero $\le \min(\tau, K, KM - \tau)$ con la paridad de $\tau$. Los números $\tau$ y $KM - \tau$ tienen esa paridad, y $K$ es par. Luego $j = \min(\tau,\ K - (\tau \bmod 2),\ KM - \tau)$. Existe si y solo si $\tau \le KM$. Restamos de $K$ y queda la regla. $\square$

La función `omin_impar_z3` de [segmentos/impar.py](segmentos/impar.py) escribe esta regla.

## 2. Teorema m impar

**Las hipótesis.** Todas son numéricas.

- R es la de TEOREMA_R, §1. Usa $F = (c, v, z)$ con $3c + 2v + z = m$, $\tau = V_3 - c$ y $O(N, m, \tau)$.
- R′ es la de TEOREMA_R_PRIMA, §1: $\tau \le N$, $\Delta - z = \max(0, N - \tau - 2H)$ y $\operatorname{acc}(F) \ge \min(1, \tau)$.
- R-es y R-ew son las de TEOREMA_R_ES, §1. Usan un último par $Z^* = (s^*, h^*, \nu^*)$ y $O(N - 2, m, \tau^*)$.

Vale $N = 2p$ y $N - 2 = 2p - 2 \ge 2$. Los dos son pares.

**Dos partes.** La parte A son los vectores donde no valen a la vez $V \le 1$ y $\Delta \le 1$. La parte B son los demás. TEOREMA_PAR, §5, describe las fallas de R en los datos. Con $V \ge 3$ y $\delta_R \le 2$ las cubre R′. Con $V \le 1$ y $\Delta \le 1$ las cubren R-es o R-ew. En la parte B, toda $F$ de R pide $z \le \Delta \le 1$ y $v \le 1$: quedan pocas.

**Los candidatos.** Ponemos $c_0 = \min(V_3, M)$. En la tabla, la última coordenada de $F$ completa la altura: $3c + 2v + z = m$ en R, R′ y R-ew, y $3c + 2v + z = m - 2$ en R-es.

| # | hipótesis | $c$ | $v$ | $Z^*$ |
|---|---|---|---|---|
| 1 | R | $c_0$ | $0$ | — |
| 2 | R | $c_0$ | $1$ | — |
| 3 | R | $c_0 - 1$ | $\min(V, \lfloor (m - 3c_0 + 3)/2 \rfloor)$ | — |
| 4 | R′ | $\delta_R + 1$ | $\min(V, \lfloor (m - 3\delta_R - 3)/2 \rfloor)$ | — |
| 5 | R′ | $c_0$ | $v_5 = \min(V, \lfloor (m - 3c_0)/2 \rfloor)$ | — |
| 6 | R′ | $c_0$ | $v_5 - 1$ | — |
| 7, 8, 9 | R-es | $F_{es}$ | | $(s_y, R_y - 2s_y, 0)$, con $y = y_0$, $y_1$ y $y_1 - 1$ |
| 10 | R-ew | $F_{ew}$ | | $(0, R_y, 0)$, con $y = \min(M, \lfloor (V_3 - M)/2 \rfloor)$ |

Las filas 7 a 10 dependen de $r$. Con $r = 0$ no existen. Con $r = 1$, $F_{es} = (M - 1, 1, 0)$ y $F_{ew} = (M, 0, 1)$. Con $r = 2$, $F_{es} = (M, 0, 0)$ y $F_{ew} = (M, 0, 2)$. Son las $F$ de a2 y a1 en TEOREMA_PAR. Sea $c$ la primera coordenada de $F_{es}$. Ponemos:

- $R_y = m - 3y$ y $s_y = \min(C - 1, \lfloor R_y/2 \rfloor)$;
- $y_0 = \min(M, \lfloor (V_3 - c)/2 \rfloor)$;
- $y_1 = \min(M, \lfloor (V_3 - c - N + 2 + \Delta + 2H)/2 \rfloor)$.

Con $Z^* = (s, R_y - 2s, 0)$ vale $x^* = 3y$: la zona del último par lleva $y$ ternas por columna. Así $\tau^* = V_3 - c - 2y$. Con $y_0 < M$, $\tau^*$ vale 0 o 1. Con $y_1$, $\tau^*$ queda cerca de $N - 2 - \Delta - 2H$. Es lo justo para el término $(N - 2) - \tau^*$ de $O$ en (E\*). Un candidato con coordenadas negativas no cumple su hipótesis. La función `candidatos_gen` de [segmentos/impar.py](segmentos/impar.py) da los diez en este orden, con enteros o con z3.

**Teorema m impar.** Sea un vector del modelo por punto con $n \ge 5$ impar, $m \ge 5$ impar, $C \ge 1$, $V_3 \ge 1$ y $\delta > p$. Entonces algún candidato cumple su hipótesis: R, R′, R-es o R-ew.

*Prueba.* El modo `z3` de [segmentos/impar.py](segmentos/impar.py) escribe la negación como fórmula. Los parámetros son $p$, $M$, $H$, $C$, $V$, $V_3$, $T$, $\Delta$ y un auxiliar $P$. Con $r$ fijo, $m = 3M + r$ y $2\mu = 3M + r - 1$. Los hechos son:

- $p \ge 2$, $M \ge 1$, $C \ge 1$, $V_3 \ge 1$ y $H, V, T, \Delta \ge 0$;
- la paridad de $M$;
- la identidad $4C + 2H + 2V + 3V_3 + \Delta = nm$;
- (N2), (N3) y (H5);
- (H6) con $r = 1$, (H7) con $r = 0$, y $T \le n$ con $r = 2$;
- $\delta > p$, escrito $2C \le 2p\mu - 2p$.

Con $r$ fijo, $nm$, $pm$, $n\mu$, $p\mu$ y $n(M - 1)$ son lineales en $p$, $M$ y $P = pM$. La fórmula no fija $P = pM$. Pide solo hechos lineales que valen con $P = pM$:

- $P \ge 2M$, $P \ge p$ y $P - p - 2M + 2 \ge 0$, pues $(p - 2)(M - 1) \ge 0$;
- con $r = 1$, también $P - 2p - 2M + 4 \ge 0$, pues $M$ es par y $(p - 2)(M - 2) \ge 0$.

Las hipótesis entran como las definen TEOREMA_R, §1, TEOREMA_R_PRIMA, §1, y TEOREMA_R_ES, §1. $O$ entra con la regla de la §1, con $NM = 2P$ y $(N - 2)M = 2P - 2M$. Así la negación de cada caso, con $P$ libre, es lineal, con cocientes y restos por 2 y por 3. Es una fórmula de Presburger, que es decidible. Los quince casos son:

- la parte A con $r = 0$, $1$ y $2$;
- la parte B con cada $r$, cada $V \in \{0, 1\}$ y cada $\Delta \in \{0, 1\}$.

Cada caso agrega a los hechos la negación: ningún candidato sirve. z3 responde `unsat` en los quince. Como $P$ es libre, la respuesta vale en particular con $P = pM$. $\square$

**Casos no vacíos.** Con $P$ libre, los hechos de cada caso son satisfacibles. Eso no basta: una solución con $P \ne pM$ no da un vector. La revisión halló un vector del modelo en cada caso (REVISION_TEOREMA_IMPAR, §4). Los vectores son $(n, m, H, C, V, V_3)$:

| $r$ | parte A | B, $V = 0$, $\Delta = 0$ | B, $V = 0$, $\Delta = 1$ | B, $V = 1$, $\Delta = 0$ | B, $V = 1$, $\Delta = 1$ |
|---|---|---|---|---|---|
| 0 | (5, 9, 0, 1, 0, 1) | (5, 9, 5, 2, 0, 9) | (5, 9, 6, 2, 0, 8) | (5, 9, 6, 1, 1, 9) | (5, 9, 7, 1, 1, 8) |
| 1 | (5, 7, 0, 1, 0, 1) | (5, 7, 8, 1, 0, 5) | (5, 7, 6, 1, 0, 6) | (5, 7, 7, 1, 1, 5) | (5, 7, 8, 1, 1, 4) |
| 2 | (5, 5, 0, 1, 0, 1) | (5, 11, 6, 1, 0, 13) | (5, 5, 7, 1, 0, 2) | (5, 5, 6, 2, 1, 1) | (5, 5, 6, 1, 1, 2) |

La revisión halló también hechos que sobran. En los tres $r$ sobran $P \ge 2M$ y $P \ge p$.

**Cómo salió la familia.** Partimos de familias grandes, con cientos de candidatos. Sin partir en casos, z3 no terminó (§6). Partidas en casos, z3 respondió `unsat`. Después buscamos familias chicas por contraejemplos: z3 da una solución sin candidato, y agregamos uno que sirve allí. Por último quitamos candidatos mientras z3 siguiera respondiendo `unsat`. Ninguna de las diez filas sobra: sin cualquiera de ellas, algún caso tiene solución. Las filas 1 a 6 hacen falta en la parte A. Las filas 7 a 10 hacen falta en la parte B con $r \ge 1$.

**Control de la codificación.** El mismo modo compara las fórmulas con los programas antes de la prueba.

- Hipótesis: toda elección de los vectores con $n \in \{5, 7\}$, $m \in \{5, 7, 9, 11\}$, $C \le 6$, $H \le 5$, $V \le 3$, $V_3 \le 8$ y $\Delta \le 3$. Las fórmulas coinciden con `reduccion_r`, `r_prima` y `reduccion_es` en las 364.940 elecciones: 5.758 de R, 5.758 de R′, 140.536 de R-es y 212.888 de R-ew.
- Candidatos: todo vector de `vectores(9, 13)`. Las listas de candidatos, con enteros y con z3, coinciden en los 407.364 vectores.

El registro es `segmentos/impar_z3.log`.

## 3. Corolarios

**Sin $m = 3$.** Con $m = 3$, $C \ge 1$ y $V_3 \ge 1$ no coexisten. En efecto, un par de puntos de peso $a$ está en una sola recta. Una recta $(2,2)$ o $(1,2)$ cubre un par, y una $(1,3)$ cubre tres. Así $C + V + 3V_3 \le \binom{m}{2} = 3$.

**Corolario m impar.** Sea una configuración con $|Q| = n \ge 5$ impar, $m$ impar, $C \ge 1$ y $V_3 \ge 1$. Supongamos $\delta > p$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Entonces vale Stanley para todo $w \ge a$. No hace falta ninguna hipótesis sobre $G_Q^0$.

*Prueba.* El vector de una configuración cumple las restricciones de la §1. En efecto, las rectas por un punto cortan el otro conjunto en partes disjuntas. Por la observación, $m \ge 5$. El Teorema m impar da R, R′, R-es o R-ew. El Corolario R y el Corolario R′ dan Stanley sin unidades (TEOREMA_R, §1; TEOREMA_R_PRIMA, §1). El Corolario de TEOREMA_R_ES, §1, da Stanley con la unidad $(n - 3, 0, 0)$. El Lema 4 de TRES_MAS_UNO la da. Con $h^* \ge 2$, R-es usa el Lema de orden de TEOREMA_R_ES, §2. $\square$

## 4. Estado del punto 1a con n impar

Sea una configuración del punto 1a con $n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Por la observación de la §3, $m \ge 4$. Los casos son:

- $m$ par: el Corolario m par de TEOREMA_PAR da Stanley.
- $m \ge 5$ impar y $\delta > p$: el Corolario m impar da Stanley.
- $m \ge 5$ impar, $\delta \le p$ y $H > p - \delta$: la franja alta da Stanley sin hipótesis extra (FRANJA, §4).
- $m \ge 5$ impar, $\delta \le p$ y $H \le p - \delta$: el Teorema de la franja da R-sat con $k$ bandas (FRANJA, §2). Con $k = 0$ vale Stanley. Con $k \ge 1$, Stanley pide las unidades $\{n - 3 - 2k, \dots, n - 3\}$ de la cara $F$.

Las unidades del último caso salen del Lema F si $Q$ tiene un punto bueno. Con $n \le 17$ salen de la Conjetura F′, comprobada por cómputo (REVISION_BANDAS, §3.3). Con $m = 5$, FRANJA da $k = 0$. Bajo estas hipótesis, queda abierto solo esto: $m \ge 7$ impar, $n \ge 19$, la franja con $H \le p - \delta$ y $k \ge 1$, y ningún punto bueno. Esta nota no trata $n = 3$: la construcción de TEOREMA_R falla allí. [UNIDADES.md](UNIDADES.md) cierra el caso abierto: da las unidades para todo $n$. Con $n$ par, los Teoremas P y P+ ya daban Stanley (SEGMENTOS, §8; TEOREMA_P_MAS).

## 5. Cómputo

[segmentos/impar.py](segmentos/impar.py) recorre los vectores con $m \ge 5$ impar, $C \ge 1$, $V_3 \ge 1$ y $\delta > p$. Usa las cotas (N1) a (N3) y $V_3 \le nM$, no el modelo por punto. Así cubre más vectores que el modelo. Busca el primer candidato que sirve según los programas de cada teorema. Ante una falla, consulta `factible`.

| modo | qué hace | rango | vectores | fallas |
|---|---|---|---|---|
| `impar.py modelo 7 19` | busca un candidato que sirva | $5 \le n \le 7$, $m \le 19$ | 783.567 | 0 |
| `impar.py modelo 5 29 5` | lo mismo | $n = 5$, $m \le 29$ | 1.232.665 | 0 |
| `impar.py modelo 9 17 9` | lo mismo | $n = 9$, $m \le 17$ | 1.015.958 | 0 |
| `impar.py modelo 11 13 11` | lo mismo | $n = 11$, $m \le 13$ | 634.201 | 0 |
| `impar.py modelo 13 11 13` | lo mismo | $n = 13$, $m \le 11$ | 562.669 | 0 |
| `impar.py modelo 15 9 15` | lo mismo | $n = 15$, $m \le 9$ | 386.644 | 0 |
| `impar.py cuadriculas 7 13` | construye y verifica cada cuadrícula | $5 \le n \le 7$, $m \le 13$ | 126.118 | 0 |
| `impar.py cuadriculas 9 11 9` | lo mismo | $n = 9$, $m \le 11$ | 126.498 | 0 |
| `impar.py z3` | decide el Teorema m impar | todo $n$ y todo $m$ | — | `unsat` |

Cada vector cae en una columna de esta tabla: el primer candidato que sirve, o fuera del modelo.

| rango | A por R | A por R′ | B por R | B por R-es | B por R-ew | fuera del modelo |
|---|---|---|---|---|---|---|
| $5 \le n \le 7$, $m \le 19$ | 765.687 | 12.417 | 3.336 | 1.773 | 207 | 147 |
| $n = 5$, $m \le 29$ | 1.202.943 | 23.896 | 3.898 | 1.708 | 176 | 44 |
| $n = 9$, $m \le 17$ | 1.001.838 | 9.232 | 3.140 | 1.424 | 120 | 204 |
| $n = 11$, $m \le 13$ | 625.720 | 4.825 | 1.930 | 1.180 | 100 | 446 |
| $n = 13$, $m \le 11$ | 556.109 | 3.384 | 1.824 | 852 | 72 | 428 |
| $n = 15$, $m \le 9$ | 381.724 | 2.198 | 1.589 | 343 | 42 | 748 |

El modo `cuadriculas` usa `reduccion_r.construir`, `r_prima.construir_S` y `reduccion_es.construir`. Cada uno arma la cuadrícula y la verifica celda por celda. Con $n \le 7$ y $m \le 13$ armó 123.123 cuadrículas por R, 2.341 por R′, 556 por R-es y 98 por R-ew. Con $n = 9$ y $m \le 11$ armó 124.770 por R, 1.320 por R′, 360 por R-es y 48 por R-ew.

## 6. Intentos fallidos

- **Una fórmula por $r$ con familias grandes.** Con unos 200 candidatos y sin partir en casos, z3 no terminó en 600 segundos con $r = 1$.
- **La ventana de $y$ de TEOREMA_PAR.** Con $y$ solo cerca de $(V_3 - c)/2$, z3 halló vectores sin candidato: $(17, 25, 0, 84, 1, 29)$ y $(33, 59, 0, 444, 0, 57)$. R-es los cubre con otras elecciones. Con $m$ impar, $O$ suma el término $(N - 2) - \tau^*$, y hace falta $\tau^*$ más grande. Por eso está $y_1$. Una versión intermedia tenía también $y_0 - 1$ y un $y$ con $\tau^*$ cerca de $N - 2$. z3 mostró que sobran.
- **La relajación de TEOREMA_PAR.** Con $r = 1$ y $\Delta = 0$, los tres hechos sobre $P$ no alcanzan. z3 halló soluciones con $P$ lejos de $pM$, por ejemplo $p = 18$, $M = 14$ y $P = 44$. Allí $(N - 2)(M - 1)$ queda muy chico. El hecho $(p - 2)(M - 2) \ge 0$ las elimina.
- **Una cota de $T$.** Una versión pedía $T \le n - 2$ también con $r = 2$. No vale: con $r = 2$, un punto con $t_q = M$ admite $c_q = 1$. La versión final pide $T \le n$.

## 7. Reproducción

Desde `segmentos/`:

```
python3 impar.py z3                       # compara las fórmulas con los programas y decide los quince casos
python3 impar.py modelo 7 19              # 5 <= n <= 7, m <= 19
python3 impar.py modelo 5 29 5            # n = 5, m <= 29
python3 impar.py modelo 9 17 9            # n = 9, m <= 17
python3 impar.py modelo 11 13 11          # n = 11, m <= 13
python3 impar.py modelo 13 11 13          # n = 13, m <= 11
python3 impar.py modelo 15 9 15           # n = 15, m <= 9
python3 impar.py cuadriculas 7 13         # construye y verifica cada cuadrícula
python3 impar.py cuadriculas 9 11 9
```

Los registros están en `segmentos/impar_*.log`. El modo `z3` tarda menos de veinte minutos.
