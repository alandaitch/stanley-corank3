# Teorema P+: n par con rectas (2,1) y (1,2)

8 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

Otra instancia revisó esta nota: [REVISION_TEOREMA_P_MAS.md](REVISION_TEOREMA_P_MAS.md). Esta versión aplica sus correcciones.

## Resultados

Seguimos el punto 1a: rectas mixtas $(1,3)$, $(2,2)$, $(2,1)$ y $(1,2)$, con $w \ge a$. La notación es la de [SEGMENTOS.md](SEGMENTOS.md). Allí el Teorema P resuelve DS′ con $n$ par y $H = V = 0$. Esta nota resuelve el caso $H + V \ge 1$.

- **Teorema P+.** Sea $n$ par con $H + V \ge 1$. Entonces DS′ resuelve todo vector del modelo por punto (§1).
- **Corolario.** Sea $|Q|$ par, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Entonces vale Stanley para todo $w \ge a$ (§1).
- **Prueba.** Es constructiva. Sigue el esquema del Teorema P (§2 a §9). La tabla de tipos tiene catorce filas en lugar de cuatro.
- **Control.** [segmentos/p_mas.py](segmentos/p_mas.py) implementa la prueba con una aserción por afirmación. [segmentos/tablas_p_mas.py](segmentos/tablas_p_mas.py) recorre los lemas locales en una caja finita. Las cifras están en la §10.
- **Alcance.** Con el Teorema P queda cerrado el caso $|Q|$ par del punto 1a (§11).
- **Intentos fallidos.** Están en la §12.

## 1. Enunciado

Usamos DS′ de [SEGMENTOS.md](SEGMENTOS.md), §2. Con $n$ par no hay columna libre. Entonces $es = ew = g_\ell = 0$.

**Teorema P+.** Sea $n$ par. Supongamos $H + V \ge 1$. Supongamos que hay enteros $k_q, h_q, v_q, x_q \ge 0$, para $q \in Q$, con

$$h_q + 2k_q + 2v_q + 3x_q \le m, \qquad \sum_q k_q = 2C, \quad \sum_q h_q = 2H, \quad \sum_q v_q = V, \quad \sum_q x_q = V_3.$$

Entonces DS′ tiene solución.

**Corolario.** Sea una configuración con $|Q|$ par, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Entonces vale Stanley, para todo $w \ge a$.

*Prueba del corolario.* Sea $k_q$ la cantidad de cuadrados por $q$. Sean $h_q$, $v_q$ y $x_q$ las cantidades de rectas $(2,1)$, $(1,2)$ y $(1,3)$ por $q$. Las rectas por $q$ cortan $T$ en conjuntos disjuntos. Un cuadrado usa 2 puntos de $T$. Una recta $(2,1)$ usa 1, una $(1,2)$ usa 2 y una $(1,3)$ usa 3. Luego $h_q + 2k_q + 2v_q + 3x_q \le m$. Las sumas valen $2C$, $2H$, $V$ y $V_3$. Si $H + V \ge 1$, el Teorema P+ da una solución de DS′. Si $H = V = 0$, la da el Teorema P. Su hipótesis $k_q \le n - 1$ vale: los cuadrados por $q$ usan puntos de $Q$ distintos. El Teorema S da Stanley. $\square$

La prueba usa solo las condiciones por punto de $Q$. No usa $k_q + h_q \le n - 1$ ni las condiciones de $T$.

## 2. Estado de un par

Ponemos $p = n/2$. El par $i$ forma las columnas $L$ y $R$ de la §2 de SEGMENTOS. Su **estado** es $(s, h, \nu)$:

- $s$ y $h$ son las cantidades de $S$ y de $H$ de su segmento;
- $\nu$ es la cantidad de rectas $(1,2)$ del par. Vale $\sum_i \nu_i = V$. El par lleva $\nu + g$ verticales. Así, $\sum_j v_j = V + \sum_k g_k$.

Ponemos $E = m - 2s - h$ y $x = E - \nu$. La zona de $L$ tiene altura $E$.

Una **disposición** del par fija $t$, $g$ y el contenido $(c, v, z)$ de cada columna. Vale $v_L + v_R = \nu + g$. El par aporta $T = c_L + c_R + g$ ternas.

**Desperdicio.** Es $\kappa = z_L + z_R - t$. Con $t = 0$ coincide con el desperdicio del Teorema P.

**Identidad.** Vale $3T = 2x - \kappa$.

*Prueba.* Las dos zonas tienen $2E + t + 2g$ celdas. Las llenan $T$ ternas, $\nu + g$ verticales y $z_L + z_R$ ceros. Luego $2E + t + 2g = 3T + 2\nu + 2g + z_L + z_R$. Despejamos $3T$. $\square$

En particular, $\kappa \equiv 2x \pmod 3$.

## 3. Tipos

**Estado prohibido.** Es el estado con $x = 0$, $\nu$ impar y $h = 0$. No tiene ninguna disposición. Con $x = 0$ y $h = 0$, la identidad $3T = 2x - \kappa$ da $3T = -\kappa$, y aquí $\kappa = z_L + z_R \ge 0$. Luego $T = 0$ y $z_L = z_R = 0$. Así $c_L = 0$ y $2v_L = E = \nu$. Eso contradice $\nu$ impar. Los §4 a §6 prueban que la construcción nunca lo produce.

**Tabla.** Cada estado con $x \ge 0$ no prohibido recibe la primera fila que cumple. Escribimos $a = (x-1)/3$ y $b = (x-2)/3$. La $R$ con $g = 1$ lleva el colgante después de su contenido.

| Tipo | Condición | $t$ | $g$ | $L$: $(c, v, z)$ | $R$: $(c, v, z)$ | $\kappa$ | Clase |
|---|---|---|---|---|---|---|---|
| Z | $x \equiv 0$, $\nu$ par | 0 | 0 | $(x/3,\ \nu/2,\ 0)$ | $(x/3,\ \nu/2,\ 0)$ | 0 | A |
| Q | $x \equiv 0$, $h \ge 1$ | 1 | 0 | $(x/3,\ \frac{\nu-1}{2},\ 1)$ | $(x/3,\ \frac{\nu+1}{2},\ 0)$ | 0 | A |
| S | $x \equiv 0$, $\nu \ge 3$ | 0 | 0 | $(x/3-1,\ \frac{\nu+3}{2},\ 0)$ | $(x/3+1,\ \frac{\nu-3}{2},\ 0)$ | 0 | D |
| P | $x \equiv 0$, $s \ge 1$ | 0 | 1 | $(x/3-1,\ 2,\ 0)$ | $(x/3,\ 0,\ 0)$ | 0 | D |
| W | $x \equiv 0$ | 0 | 0 | $(x/3-1,\ 1,\ 2)$ | $(x/3,\ 0,\ 1)$ | 3 | A |
| U− | $x \equiv 1$, $h \ge 1$, $\nu$ impar | 1 | 0 | $(a,\ \frac{\nu+1}{2},\ 0)$ | $(a+1,\ \frac{\nu-1}{2},\ 0)$ | −1 | A |
| U− | $x \equiv 1$, $h \ge 1$, $\nu \ge 2$ | 1 | 0 | $(a+1,\ \nu/2-1,\ 0)$ | $(a,\ \nu/2+1,\ 0)$ | −1 | A |
| U | $x \equiv 1$, $\nu$ par | 0 | 0 | $(a,\ \nu/2,\ 1)$ | $(a,\ \nu/2,\ 1)$ | 2 | A |
| U1 | $x \equiv 1$ | 0 | 0 | $(a,\ \frac{\nu+1}{2},\ 0)$ | $(a,\ \frac{\nu-1}{2},\ 2)$ | 2 | A |
| Y | $x \equiv 2$, $\nu \ge 2$ par | 0 | 0 | $(b,\ \nu/2+1,\ 0)$ | $(b+1,\ \nu/2-1,\ 1)$ | 1 | A |
| Y1 | $x \equiv 2$, $\nu$ impar | 0 | 0 | $(b,\ \frac{\nu+1}{2},\ 1)$ | $(b+1,\ \frac{\nu-1}{2},\ 0)$ | 1 | A |
| T | $x \equiv 2$, $h \ge 1$ | 1 | 0 | $(b,\ 0,\ 2)$ | $(b+1,\ 0,\ 0)$ | 1 | D |
| G | $x \equiv 2$, $s \ge 1$ | 0 | 1 | $(b,\ 1,\ 0)$ | $(b,\ 0,\ 1)$ | 1 | G |
| F | $x \equiv 2$ | 0 | 0 | $(b,\ 0,\ 2)$ | $(b,\ 0,\ 2)$ | 4 | A |

Las condiciones se leen en orden. Así, una fila vale solo si fallan las anteriores. Por ejemplo, S pide $\nu$ impar y $h = 0$. W pide $\nu = 1$ y $h = s = 0$. T pide $\nu = 0$. F pide $\nu = h = s = 0$.

**Salida y acceso.** Sea una columna $R$ con sus $2a$ en las filas $0, 3, \dots, 3(e-1)$. Su salida $\operatorname{sal}(R)$ es $e$. El acceso $\operatorname{acc}(L)$ de una columna $L$ es el menor $b$ con la fila $3b$ nula. Si no hay ninguno, vale $\infty$. Las filas del segmento no son nulas. Así, $R_i$ enfrenta a $L_j$ si y solo si $\operatorname{sal}(R_i) \le \operatorname{acc}(L_j)$.

**Clases.** Clase A (autocompatible): $\operatorname{sal}(R) \le \operatorname{acc}(L)$. Clase D (déficit): $\operatorname{sal}(R) = \operatorname{acc}(L) + 1$. Clase G: el acceso de $L$ es $\infty$. Su $R$ tiene $2a$ en las filas $3b$, con $b < c_R$, y en la fila $E - 1$. Esa fila cumple $E - 1 \equiv 1 \pmod 3$.

**Lema T.** Sea un estado con $x \ge 0$, no prohibido. Entonces:

1. La tabla le da una fila. Los contenidos son $\ge 0$ y llenan las zonas.
2. $L$ enfrenta a $R$.
3. $\kappa$ es el de la tabla. Salvo en U−, W y F, $\kappa$ es el menor entero $\ge 0$ con $\kappa \equiv 2x$.
4. La clase es la de la tabla. El tipo P cumple $v_R = z_R = 0$.

*Prueba.* (1) La última fila de cada clase de $x$ no tiene condición extra. Las alturas cumplen $3c_L + 2v_L + z_L = E$ y $3c_R + 2v_R + z_R + 3g = E + t + 2g$. Se revisan fila por fila. Por ejemplo, en U− con $\nu$ impar: $3a + \nu + 1 = x + \nu = E$ y $3a + 3 + \nu - 1 = E + 1$. Las verticales cumplen $v_L + v_R = \nu + g$. Los tipos S, P y W tienen $x \equiv 0$, $\nu$ impar y $h = 0$. Como el estado no es prohibido, vale $x \ge 3$. Luego $x/3 - 1 \ge 0$. Vale $t = 1$ solo en Q, U− y T, que tienen $h \ge 1$. Vale $g = 1$ solo en P y G, con $t = 0$ y $s \ge 1$.

(2) Las $2a$ de $L$ están en las filas $3b$ con $b < c_L$. Si $c_L \le c_R$, $R$ tiene $2a$ en esas filas. Solo U− con $\nu$ par tiene $c_L = c_R + 1$. Allí la fila $3c_R$ de $R$ es la $a$ de su primera vertical, pues $v_R \ge 2$.

(3) Sale de la tabla y de la identidad de la §2.

(4) Sea una columna $L$ con $c$ ternas, $v$ verticales y $z$ ceros. Su acceso vale:

- $c$, si $v = 0$ y $z \ge 1$;
- $c + 1$, si $v \ge 2$, o si $v = 1$ y $z \ge 2$;
- $\infty$ en los demás casos.

Miramos la fila $3c$. Es la $a$ de la primera vertical, un cero suelto, el segmento o no existe. Miramos la fila $3c + 3$. Es el cero de la segunda vertical, un cero suelto, el segmento o no existe. Una fila que no existe no es nula. Eso solo pasa con $s = h = 0$. La salida de $R$ vale $c_R$ sin colgante. En P vale $c_R + 1$: con $v_R = z_R = 0$, la $2a$ del colgante cae en la fila $3c_R = x$. Queda esta tabla:

| Tipo | Acceso de $L$ | Salida de $R$ |
|---|---|---|
| Z | $\infty$ o $x/3 + 1$ | $x/3$ |
| Q | $x/3$, $x/3 + 1$ o $\infty$ | $x/3$ |
| S, P | $x/3$ | $x/3 + 1$ |
| W | $x/3$ | $x/3$ |
| U−, $\nu$ impar | $\infty$ o $a + 1$ | $a + 1$ |
| U−, $\nu$ par | $\infty$ o $a + 2$ | $a$ |
| U | $a$, $a + 1$ o $\infty$ | $a$ |
| U1 | $\infty$ o $a + 1$ | $a$ |
| Y | $b + 1$ | $b + 1$ |
| Y1 | $\infty$ o $b + 1$ | $b + 1$ |
| T | $b$ | $b + 1$ |
| F | $b$ | $b$ |

En G, $L$ tiene $v = 1$ y $z = 0$: el acceso es $\infty$. Su $R$ tiene $2a$ en las filas $3b$ con $b < c_R$. La fila $3c_R = E - 2$ es su cero suelto. El colgante pone su $2a$ en la fila $E - 1$. $\square$

## 4. Parejas

**Paso 1.** La paridad de $q$ es $(k_q \bmod 2,\ h_q \bmod 2)$. Formamos parejas dentro de cada paridad. Como $\sum k_q$ y $\sum h_q$ son pares y $n$ es par, sobran cero o cuatro puntos. Si sobran, hay uno de cada paridad. Formamos las parejas cruzadas $A = \{(1,1), (1,0)\}$ y $B = \{(0,1), (0,0)\}$. Las demás son regulares.

La pareja $\{q, q'\}$ da un par con $s = (k_q + k_{q'})/2$ y $\nu = v_q + v_{q'}$. En una pareja regular, $h = (h_q + h_{q'})/2$. En una cruzada, $h_q + h_{q'}$ es impar. Una de las dos recibe el redondeo hacia arriba: es el par **techo**. La otra recibe el redondeo hacia abajo: es el par **piso**. En la opción 0, $A$ es techo. En la opción 1, $B$ es techo. Así $\sum s = C$, $\sum h = H$ y $\sum \nu = V$.

**Holgura del par.** Sean $\delta_q = m - h_q - 2k_q - 2v_q - 3x_q \ge 0$, $X = x_q + x_{q'}$ y $D = \delta_q + \delta_{q'}$. Ponemos $\tilde D = 2x - 3X$.

- En un par regular, $\tilde D = D$.
- En un par piso, $\tilde D = D + 1$. En un par techo, $\tilde D = D - 1$.
- Vale $\sum_i \tilde D_i = \Delta$.

*Prueba.* Vale $2x = 2m - 4s - 2h - 2\nu$. En un par regular es $\sum_q (m - 2k_q - h_q - 2v_q) = 3X + D$. El redondeo de $h$ suma o resta 1. Además $\sum_i 2x_i = nm - 4C - 2H - 2V$. Restamos $3V_3$. $\square$

Luego todo par tiene $x \ge 0$. En un par regular vale $2x = 3X + D \ge 0$. En un piso vale $2x \ge 1$. En un techo vale $2x \ge -1$.

**Lema D.** Un par regular no es prohibido y cumple $\kappa \le \tilde D$.

*Prueba.* Sea $x = 0$ y $h = 0$. Los términos $m - 2k_q - h_q - 2v_q$ son $\ge 0$ y suman $2x = 0$. Luego valen 0. Como $h_q = h_{q'} = 0$, vale $k_q + v_q = k_{q'} + v_{q'}$. Como $k_q \equiv k_{q'}$, vale $v_q \equiv v_{q'}$. Así $\nu$ es par: el par no es prohibido.

Vale $\tilde D = D \ge 0$ y $\tilde D \equiv 2x \equiv \kappa \pmod 3$. Salvo en W y F, el Lema T da $\kappa \le \tilde D$. En W vale $s = h = 0$ y $\nu = 1$. Entonces $k_q = k_{q'} = h_q = h_{q'} = 0$ y $\{v_q, v_{q'}\} = \{1, 0\}$. De $x = m - 1 \equiv 0$ sale $m \equiv 1$. Luego los dos $\delta$ son $\equiv 2$ y $\equiv 1$. Así $D \ge 3 = \kappa$. En F todos los datos de la pareja son 0 salvo $x_q$ y $x_{q'}$. De $x = m \equiv 2$ salen $\delta_q \equiv \delta_{q'} \equiv 2$. Así $D \ge 4 = \kappa$. $\square$

**Lema X.** Una opción **falla** si $\kappa_A + \kappa_B > \tilde D_A + \tilde D_B$.

1. El par piso no es prohibido y cumple $\kappa \le \tilde D$.
2. El par techo no es prohibido. Si $\kappa > \tilde D$, vale $D = 0$ y $\nu = 0$.
3. Si fallan las dos opciones, tomamos la opción 0. Pasamos una $S$ de $A$ a $B$. Los dos pares quedan de tipo Z.

*Prueba.* (1) El piso tiene $x \ge 1$: no es prohibido. Vale $\tilde D = D + 1 \ge 1$ y $\tilde D \equiv \kappa$. Si $\kappa \in \{1, 2\}$, vale $\tilde D \ge \kappa$. Si $\kappa \in \{0, 3\}$, vale $\tilde D \ge 3 \ge \kappa$. Si $\kappa = -1$, no hay nada que probar. Queda F, con $\kappa = 4$. Allí $s = 0$, así que el par es $B$: los puntos de $A$ tienen $k$ impar. Además $h = 0$, así que $h_q + h_{q'} = 1$. Los puntos son $(0, 1, 0, x_3)$ y $(0, 0, 0, x_4)$. De $m \equiv 2$ salen $\delta_3 \equiv 1$ y $\delta_4 \equiv 2$. Luego $D \ge 3$ y $\tilde D \ge 4$.

(2) El techo tiene $h \ge 1$. No es prohibido, ni W, ni F. Vale $\tilde D = D - 1$. Si $D \ge 1$, vale $\tilde D \ge 0$ y el Lema T da $\kappa \le \tilde D$. Si $D = 0$, vale $\tilde D = -1$. Entonces $2x \equiv -1$, es decir $x \equiv 1$. Hace falta $\kappa = -1$, el tipo U−. Con $h \ge 1$, U− pide $\nu \ge 1$. Si $\nu = 0$, el tipo es U, con $\kappa = 2$.

(3) Si una opción falla, por (1) el techo tiene $\kappa > \tilde D$. Por (2), vale $D = 0$ y $\nu = 0$ en el techo. Si fallan las dos, valen $D_A = D_B = 0$ y $\nu_A = \nu_B = 0$. En la opción 0, $x_A \equiv 1$. En la opción 1, $x_B \equiv 1$. En la opción 0, $B$ tiene una $H$ menos: $x_B \equiv 2$, luego $x_B \ge 2$. Además $s_A \ge 1$. La movida da $A = (s_A - 1, h_A, 0)$ con $x_A + 2 \equiv 0$. Da $B = (s_B + 1, h_B, 0)$ con $x_B - 2 \equiv 0$ y $x_B - 2 \ge 0$. Los dos son Z. El desperdicio queda en $0 \le D_A + D_B = \tilde D_A + \tilde D_B$. $\square$

**Paso 2.** Tomamos la opción 0 si no falla. Si no, la opción 1 si no falla. Si no, aplicamos el punto 3 del Lema X. Por los Lemas D y X, $\sum_i \kappa_i \le \sum_i \tilde D_i = \Delta$.

## 5. Movidas

Una **movida** pasa una o más $S$, $H$ o $V$ entre dos pares. No cambia $C$, $H$ ni $V$. Una movida **sirve** si cumple tres condiciones. Los estados nuevos tienen $x \ge 0$. No son prohibidos. No suben $\sum \kappa$. Escribimos los estados como $(s, h, \nu;\ x)$. El tipo nuevo sale de la tabla.

**M1.** Sean dos pares G, $(s_1, 0, 0;\ x_1)$ y $(s_2, 0, 0;\ x_2)$. Pasamos una $S$ del primero al segundo. Quedan $(s_1 - 1, 0, 0;\ x_1 + 2)$, de tipo U, y $(s_2 + 1, 0, 0;\ x_2 - 2)$, de tipo Z. El desperdicio sigue en 2. Vale $x_2 - 2 \ge 0$.

**Lema F (fusión de déficits).** Sean dos pares de déficit. La movida de la tabla sirve. Los dos pares quedan sin déficit y sin G.

| Déficits | Movida | Estados nuevos | Tipos | $\kappa$ |
|---|---|---|---|---|
| T, T | $H$ del primero al segundo | $(s, h-1, 0;\ x+1)$, $(s', h'+1, 0;\ x'-1)$ | Z, U | $2 \to 2$ |
| T, S | $V$ de S a T | S: $(s, 0, \nu-1;\ x+1)$; T: $(s', h', 1;\ x'-1)$ | U, U− | $1 \to 1$ |
| T, P | $V$ de P a T | P: $(s, 0, 0;\ x+1)$; T: $(s', h', 1;\ x'-1)$ | U, U− | $1 \to 1$ |
| S, S | $3V$ del primero al segundo | $(s, 0, \nu-3;\ x+3)$, $(s', 0, \nu'+3;\ x'-3)$ | Z, Z | $0 \to 0$ |
| S, P | $3V$ de S a P | S: $(s, 0, \nu-3;\ x+3)$; P: $(s', 0, 4;\ x'-3)$ | Z, Z | $0 \to 0$ |
| P, P | $V$ y $S$ del primero al segundo | $(s-1, 0, 0;\ x+3)$, $(s'+1, 0, 2;\ x'-3)$ | Z, Z | $0 \to 0$ |

*Prueba.* T tiene $x \ge 2$, $\nu = 0$ y $h \ge 1$. S y P tienen $x \ge 3$, $h = 0$ y $\nu$ impar. Luego $x' - 1 \ge 1$ y $x' - 3 \ge 0$. Los tipos salen de las clases de $x$ y de $\nu$. En T con S, el par S queda con $h = 0$ y $\nu - 1 \ge 2$ par: U. El par T queda con $h \ge 1$ y $\nu = 1$: U−. En P con P, el primero tiene $s \ge 1$. Ningún estado nuevo es prohibido: los de $x = 0$ tienen $\nu$ par. $\square$

**Par flexible.** Es un par con $h \ge 1$ o $\nu \ge 1$. Un par G no es flexible. Como $H + V \ge 1$ y las movidas conservan $H$ y $V$, siempre hay un par flexible. Si hay un par G, el par flexible es otro.

**Aceptar.** Sea un par G. Las $2a$ de $R_G$ ocupan ciertas filas. Por el Lema T, son las filas $3b$, con $b < c_G = (E_G - 2)/3$, y la fila $E_G - 1$. Un par $j$ acepta al par G si $L_j$ no es nula en esas filas. Decimos que $j$ es un aceptante. El par G no se acepta: su $L$ tiene una vertical en las filas $E_G - 2$ y $E_G - 1$. Luego $L_G$ es nula en la fila $E_G - 1$, donde $R_G$ pone la $2a$ del colgante. Así, un aceptante es siempre otro par.

**Lema G (transferencia).** Sea un par G y otro par flexible $j$. Si $j$ no acepta al par G, la tabla da una movida que sirve. El par G queda sin G y sin déficit. El par $j$ no queda G.

| Caso de $j$ | Movida | G queda | $j$ queda | $\kappa$ |
|---|---|---|---|---|
| $s_j \ge 1$ | T4: $S$ de $j$ a G | Z | ver prueba | no sube |
| $s_j = 0$, $\nu_j \ge 2$, salvo la fila siguiente | T1: dos $V$ de $j$ a G | Z | ver prueba | no sube |
| $s_j = 0$, $h_j = 0$, $\nu_j = 2$, $x_j \equiv 0$ | $j$ acepta al par G | | | |
| $s_j = 0$, $\nu_j = 1$, $x_j \equiv 2$ (Y1) | T2: $V$ de $j$ a G | U1 | Z | $2 \to 2$ |
| $s_j = 0$, $\nu_j = 0$, $x_j \equiv 2$ (T) | T3: $H$ de $j$ a G | U | Z | $2 \to 2$ |
| $s_j = 0$, $\nu_j = 0$, $x_j \equiv 1$, $h_j \ge 2$ (U) | T3 | U | T | $3 \to 3$ |
| $s_j = 0$, $\nu_j = 0$, $x_j \equiv 1$, $h_j = 1$ (U) | T5: $S$ de G a $j$ | U | T | $3 \to 3$ |
| $s_j = 0$, $\nu_j = 1$, $x_j \equiv 1$, $h_j \ge 1$ (U−) | TC: $H$ de $j$ a G y $S$ de G a $j$ | Z | Q o P | $0 \to 0$ |
| $s_j = 0$, $\nu_j = 1$, $x_j \equiv 1$, $h_j = 0$ (U1) | T5 | U | Y1 | $3 \to 3$ |
| $s_j = 0$, $\nu_j = 1$, $x_j \equiv 0$, $h_j \ge 2$ (Q) | T3 | U | U− | $1 \to 1$ |
| $s_j = 0$, $\nu_j = 1$, $x_j \equiv 0$, $h_j = 1$ (Q) | T5 | U | U− | $1 \to 1$ |
| $s_j = 0$, $\nu_j = 1$, $x_j \equiv 0$, $h_j = 0$ (W) | T2 | U1 | U | $4 \to 4$ |
| $s_j = 0$, $\nu_j = 0$, $x_j \equiv 0$ (Z) | $j$ acepta al par G | | | |

*Prueba.* El par G es $(s_G, 0, 0;\ E_G)$, con $s_G \ge 1$, $E_G \ge 2$ y $E_G \equiv 2$. Luego $m = E_G + 2s_G \ge 4$.

*El par G.* T4 lo deja en $(s_G + 1, 0, 0;\ E_G - 2)$ y T1 en $(s_G, 0, 2;\ E_G - 2)$: Z. T2 lo deja en $(s_G, 0, 1;\ E_G - 1)$: U1. T3 lo deja en $(s_G, 1, 0;\ E_G - 1)$: U. T5 lo deja en $(s_G - 1, 0, 0;\ E_G + 2)$: U. TC lo deja en $(s_G - 1, 1, 0;\ E_G + 1)$: Z. Su desperdicio pasa de 1 a 0 o a 2.

*T4 y T1.* El valor $x_j$ sube 2. Por la regla módulo 3, $\kappa_j$ cambia en $+1$, $-2$ o $+4$. El salto $+4$ pide pasar de $\kappa = 0$ a F, o de U− a W. F pide $h = \nu = s = 0$ después de la movida. Con T4, $j$ era $(1, 0, 0)$, que no es flexible. Con T1, $j$ era la fila excluida. W pide $h = 0$, y U− tiene $h \ge 1$. Así $\sum \kappa$ cambia en $0$ o $-3$. El par $j$ no queda G: T4 conserva $h$ y $\nu$ de un par flexible, y T1 deja $s = 0$. No queda prohibido: su $x$ es $\ge 2$.

*Las demás filas.* Allí $s_j = 0$, luego $m = x_j + \nu_j + h_j$. Los estados nuevos de $j$ son:

- T2 con Y1: $(0, h, 0;\ x + 1)$, con $x + 1 \equiv 0$: Z.
- T3 con T: $(0, h - 1, 0;\ x + 1)$, con $x + 1 \equiv 0$: Z.
- T3 con U: $(0, h - 1, 0;\ x + 1)$, con $h - 1 \ge 1$ y $x + 1 \equiv 2$: T.
- T5 con U: $(1, 1, 0;\ x - 2)$, con $x - 2 \equiv 2$: T. Vale $x \ge 4$: con $x = 1$ sería $m = 2$.
- TC con U−: $(1, h - 1, 1;\ x - 1)$, con $x - 1 \equiv 0$. Si $h \ge 2$ es Q. Si $h = 1$ y $x \ge 4$, es P. Con $h = 1$ y $x = 1$ sería $m = 3$.
- T5 con U1: $(1, 0, 1;\ x - 2)$, con $x - 2 \equiv 2$: Y1. Vale $x \ge 4$: con $x = 1$ sería $m = 2$.
- T3 con Q: $(0, h - 1, 1;\ x + 1)$, con $h - 1 \ge 1$ y $x + 1 \equiv 1$: U−.
- T5 con Q: $(1, 1, 1;\ x - 2)$, con $x - 2 \equiv 1$: U−. Vale $x \ge 3$: con $x = 0$ sería $m = 2$.
- T2 con W: $(0, 0, 0;\ x + 1)$, con $x + 1 \equiv 1$: U.

La columna $\kappa$ sale de la tabla de tipos. Ningún estado nuevo es prohibido.

*Las filas de aceptación.* Sea $j$ de tipo Z con $\nu = 0$. Su $L$ tiene solo ternas y segmento. Sus filas nulas son $\equiv 2 \pmod 3$. Las filas de $2a$ de $R_G$ son $\equiv 0$ o $\equiv 1$. Sea ahora $j = (0, 0, 2;\ x)$ con $x \equiv 0$. Su $L$ tiene ternas, una vertical en las filas $x$ y $x + 1$, y el segmento. Su única fila nula fuera de las $\equiv 2$ es $x + 1$. Si fuera $E_G - 1$, valdría $E_G = x + 2 = m$ y $s_G = 0$.

*Las filas T5 nunca se aplican.* En ellas vale $s_j = 0$, luego $m = x_j + \nu_j + h_j$. En U y en Q con $h_j = 1$, $L_j$ tiene ternas, un cero en la fila $m - 2$ y una $H$ en la fila $m - 1$. En U1 con $h_j = 0$, $L_j$ tiene ternas y una vertical con su cero en la fila $m - 1$. Fuera de las filas $\equiv 2$, la única fila nula de $L_j$ es $m - 2$ o $m - 1$. Las filas de $2a$ de $R_G$ son $\equiv 0$ o $\equiv 1$, y valen $\le E_G - 1 \le m - 3$. Luego $j$ acepta al par G, y el Paso 5 no llega a T5. Dejamos esas filas por completitud.

*Cobertura.* Las filas cubren todo par flexible. Con $s_j = 0$ y $\nu_j \le 1$ se separan por $x_j \bmod 3$. Con $\nu_j = 0$ vale $h_j \ge 1$, por ser flexible. W tiene $x \ge 3$, por no ser prohibido. $\square$

## 6. Normalización

Partimos del estado del Paso 2.

- **Paso 3.** Mientras haya dos pares G, aplicamos M1.
- **Paso 4.** Mientras haya dos déficits, aplicamos el Lema F.
- **Paso 5.** Si queda un par G sin aceptante, aplicamos el Lema G con un par flexible.
- **Paso 6.** Si el Paso 5 hizo una movida, repetimos el Paso 4.

**Lema N.** Al final hay a lo sumo un par G, y otro par lo acepta. Hay a lo sumo un déficit. Vale $\sum \kappa \le \Delta$. Ningún estado es prohibido.

*Prueba.* M1 baja en 2 los pares G. El Lema F baja en 2 los déficits. Ninguno crea pares G. El Paso 5 deja sin pares G. Si el Paso 5 no hace nada, el par G tiene un aceptante. Además ya hay a lo sumo un déficit. Toda movida sirve. Por el Paso 2, $\sum \kappa \le \Delta$ al empezar. $\square$

## 7. Orden

**Lema O.** Sea el estado del Lema N. Ordenamos los pares sin G por una clave. En clase A la clave es la salida. En clase D es el acceso más $1/2$. Ponemos el par G justo antes del primer par que lo acepta. Entonces cada $R$ enfrenta a la $L$ siguiente, y el último par no es G.

*Prueba.* Sean $i$ y $j$ dos pares consecutivos sin G. Escribimos $\sigma_i = \operatorname{sal}(R_i)$ y $\alpha_j = \operatorname{acc}(L_j)$. Hace falta $\sigma_i \le \alpha_j$. Si los dos son de clase A, vale $\sigma_i \le \sigma_j \le \alpha_j$. Si $i$ es A y $j$ es D, la clave da $\sigma_i \le \alpha_j + 1/2$. Luego $\sigma_i \le \alpha_j$. Si $i$ es D y $j$ es A, la clave da $\alpha_i + 1/2 \le \sigma_j$. Luego $\sigma_i = \alpha_i + 1 \le \sigma_j \le \alpha_j$. No hay dos déficits. El par anterior al G enfrenta a $L_G$, cuyo acceso es $\infty$. $R_G$ enfrenta a la $L$ de su aceptante. El par G no queda último. $\square$

**Última columna.** Es la $R$ del último par. No lleva colgante, o es de tipo P. En P vale $v_R = z_R = 0$. En los dos casos sus $2a$ están en las filas $3b$ con $b < c + \gamma$. Es lo que pide la regla de la última columna.

## 8. Cuenta

Por la identidad de la §2, la disposición canónica pone $T_{\max} = \sum_i (2x_i - \kappa_i)/3$ ternas. Como $\sum_i 2x_i = \Delta + 3V_3$, vale

$$T_{\max} - V_3 = \frac{\Delta - \sum_i \kappa_i}{3} \ge 0.$$

## 9. Quita

Seguimos el Paso 7 del Teorema P. Recorremos las columnas de izquierda a derecha. En cada una pasamos ternas de abajo a ceros. La terna quitada deja tres ceros al final de los ceros sueltos. Las verticales suben tres filas. Cuando una $R$ con colgante queda sin ternas y falta quitar, soltamos el colgante. Su zona pierde dos filas y su $2a$ pasa a cero. Una vertical de la $L$ del par pasa a dos ceros. Esa $L$ ya no tiene ternas ni $2a$, y su columna anterior tampoco: el recorrido va de izquierda a derecha. Así, el cambio de su vertical no toca la regla de enfrentamiento. Los tipos G y P tienen $v_L \ge 1$. En la última columna soltamos primero el colgante.

Las columnas ya vaciadas no tienen $2a$. La columna en curso conserva sus ternas de arriba y las filas de su colgante. Las columnas siguientes no cambian. Por eso vale la regla de enfrentamiento. La última columna pierde primero el colgante y después ternas de abajo.

Al final hay $V_3$ ternas. Valen $\sum s = C$, $\sum h = H$ y $\sum_j v_j = V + \sum_k g_k$. Es una solución de DS′. $\square$

## 10. Control computacional

**Lemas locales.** [segmentos/tablas_p_mas.py](segmentos/tablas_p_mas.py) los recorre en una caja finita. No reemplaza las pruebas: las controla.

- Lema T: todo estado con $m \le 40$, en total 70.851. Revisa tipo, contenido, enfrentamiento interno, $\kappa$, clase, acceso y salida.
- Lema F: todo par ordenado de estados de déficit con igual $m \le 30$, en total 79.715 pares ordenados.
- Lema G: todo par G con todo par flexible, con $m \le 40$. Incluye los pares que aceptan al par G. La tabla dio T4 301.037 veces, T1 51.708, T3 3.378, T2 1.175, TC 1.126 y T5 108. En esos 108 casos, $j$ también acepta al par G (§5). En los 1.247 casos con "acepta", el par aceptaba.
- M1: 559 pares de pares G.
- Lemas D y X: la caja toma, para cada $3 \le m \le 16$, todo punto $(k, h, v, x)$ con $h + 2k + 2v + 3x \le m$. Cuenta agregados distintos $(s, \sum h, \nu, X, D)$ de parejas. Son 20.591 agregados de parejas de igual paridad y 20.832 casos de pareja cruzada con su rol. El punto 3 del Lema X se probó en 1.502 casos de doble falla: pares de techos malos de A y de B con igual $m$.

**Construcción.** [segmentos/p_mas.py](segmentos/p_mas.py) sigue los Pasos 1 a 7 con una aserción por afirmación. Después construye la cuadrícula con `ds_prima.construir2`. La verifica celda por celda con `ds_alineada.verificar`, para todo $w \ge a$.

| $n$ | $m$ | Perfiles | Fallas |
|---|---|---|---|
| 2 | 3 a 16 | 693 | 0 |
| 4 | 3 a 12 | 246.868 | 0 |
| 6 | 3 a 6 | 395.058 | 0 |
| 8 | 3 a 4 | 55.127 | 0 |
| 10 | 3 | 5.150 | 0 |

Los perfiles recorren todo multiconjunto de puntos con $H + V \ge 1$. Cada punto lleva el mayor $x_q$ posible. Este control no cubre todos los caminos: con un $x_q$ menor, el Paso 2 puede elegir otra opción. La revisión recorrió todo $x$ en sus rangos completos, sin fallas. Los puntos cumplen además $k_q + h_q \le n - 1$, como en el modelo por punto. Aparecieron M1, las seis fusiones y las transferencias T1, T2, T3, T4 y TC. El punto 3 del Lema X apareció en 386 perfiles. T5 no apareció: en sus filas, el par $j$ acepta al par G (§5).

**Azar.** 20.000 perfiles con $n$ par entre 2 y 20 y $m$ entre 4 y 26. En el 30 % de los puntos, $x_q$ baja al azar. No hubo fallas.

**Revisión.** La revisión escribió su propia construcción desde el texto, sin leer `p_mas.py`. Hizo 23.719.161 corridas sobre 12.240.529 perfiles distintos, con todo $x$, más 200.000 al azar. No hubo fallas. Controló además 4.544 ideales 3D en 568 espacios lineales ([REVISION_TEOREMA_P_MAS.md](REVISION_TEOREMA_P_MAS.md), §4).

## 11. Alcance

- La prueba no usa $k_q + h_q \le n - 1$. Usa $H + V \ge 1$ solo para tener un par flexible. Con $p = 1$ eso excluye el tipo G.
- Con $H = V = 0$ rige el Teorema P. Allí, con $p = 1$, hace falta la cota $k_q \le n - 1$ ([SEGMENTOS.md](SEGMENTOS.md), §8).
- **Caso $|Q|$ par del punto 1a.** Los Teoremas P y P+ dan Stanley con $C \ge 1$ y $V_3 \ge 1$. Con $C = 0$ no hay cuadrados: lo cubre [TRES_MAS_UNO.md](TRES_MAS_UNO.md). Con $V_3 = 0$ no hay rectas $(1,3)$: lo cubre [CUATRO.md](CUATRO.md). Su cota de $C$ es automática con $|Q|$ par.
- Falta $n$ impar. Allí DS′ no alcanza ([SEGMENTOS.md](SEGMENTOS.md), §10).

## 12. Intentos fallidos

- **Búsqueda por par.** Elegimos por par una disposición con $L$ que enfrenta a $R$. Buscamos el orden entre permutaciones. Resolvió los casos chicos, pero no da una prueba.
- **Orden sin movidas.** Usamos la tabla de tipos y el orden por clave, sin movidas. Falla cerca del 5 % de los perfiles con $n = 4$. Casi todos tienen G, T, S o P.
- **G al final de su nivel.** Falla: el par G no puede ir último. Tampoco puede ir antes de un par que no lo acepta.
- **Otras preferencias de tipo.** Preferir G sobre T, o P sobre S, da más fallas.
- **Fusión solo de déficits del mismo nivel.** Una versión con esa regla falló: 6 perfiles con $n = 6$, $m = 6$ y 44 con $n = 8$, $m = 4$.
- **Cruzados sin movida.** Elegir la opción de menor desperdicio no alcanza. Con $n = 6$ y $m = 5$, 56 perfiles fallan en las dos opciones. El punto 3 del Lema X los resuelve.
- **Conversión desde el Teorema P.** Partimos de una solución sin $H$ ni $V$. Insertamos $H$ y $V$ en sus ceros. Eso pide paridad de ceros por columna. Quedó abierta.

## 13. Reproducción

Desde `segmentos/`:

```
python3 tablas_p_mas.py 40 16
python3 p_mas.py todo 4 3 12
python3 p_mas.py todo 6 3 6
python3 p_mas.py azar 20000 2 20 4 26 11
```

El programa importa `ds_prima.construir2` y `ds_alineada.verificar`. Verifica cada cuadrícula para todo $w \ge a$.
