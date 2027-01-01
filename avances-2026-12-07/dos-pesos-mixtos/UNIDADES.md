# Las unidades de la franja

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el punto 1a con $|Q| = n$ impar. La notación es la de [FRANJA.md](FRANJA.md), [BANDAS.md](BANDAS.md) y el [informe de D′](../../continuacion-2026-11-27/informe.md). Con $k \ge 1$ bandas, Stanley pide las unidades $U = \{n - 3 - 2k, \dots, n - 3\}$ de la cara $F$ ([TEOREMA_R_SAT_BANDAS.md](TEOREMA_R_SAT_BANDAS.md)). Hasta ahora las daban un punto bueno o la Conjetura F′ con $n \le 17$. Esta nota las da siempre.

- **Teorema de las unidades.** Sea $Q$ simple de rango tres sobre $n \ge 4$ puntos. Sea $2 \le u \le n - 2$ con $\sum_q \lambda_2(q) \ge nu$. Entonces hay un ideal puro con la serie de $Q$ y las unidades $(n - 3 - i, i, 0)$. Aquí $0 \le i < u$ (§7).
- **Lema de la cota.** Sea la franja con $H \le p - \delta$ y $k \ge 1$ bandas de FRANJA, §2. Entonces $u = 2k + 1$ cumple $\sum_q \lambda_2(q) \ge nu$ (§2).
- **Corolario.** Sea una configuración del punto 1a con $n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Entonces vale Stanley para todo $w \ge a$, sin hipótesis extra (§8).
- **Idea de la prueba.** Hay dos casos. Con $K \ge n - u$, el Lema F₄ aplica en un punto con $\lambda_2 \ge u$ (§3 y §4). Con $K < n - u$, sirve el ideal $\Gamma$ de D′ con $y$ y $z$ intercambiados. Sus pisos $1, \dots, u$ empiezan con una unidad suelta. Lo prueba una cuenta de área sobre las filas libres al final de D′. Ver §5 a §7.
- **Prueba a mano.** Las §2 a §7 no usan z3 ni cómputos. Sobre los reales, z3 confirma la desigualdad del Lema 5. El Corolario hereda las pruebas asistidas de TEOREMA_PAR, de la franja alta y de TEOREMA_IMPAR.
- **Control.** [segmentos/unidades.py](segmentos/unidades.py) construye cada ideal del teorema y lo verifica. Controla también las cotas del caso 2 en las corridas de D′ (§9).
- **Revisión.** Una instancia independiente revisó la nota ([REVISION_UNIDADES.md](REVISION_UNIDADES.md)). No halló errores ni huecos de prueba. Halló un error de hecho en la §10, ya corregido. Su verificador propio comprobó más de un millón de pares $(Q, u)$, sin fallas.

## 1. Notación

- $Q$ es un espacio lineal simple de rango tres sobre $n$ puntos. Cada par de puntos está en una sola recta.
- $\lambda_2(q)$ cuenta las rectas de dos puntos por $q$.
- $L_0$ es una recta mayor, con $K$ puntos. Ponemos $\kappa = n - K$.
- Si existe, $L_1$ es la mayor recta distinta de $L_0$ con tres puntos o más. Tiene $J + 2$ puntos. Así $1 \le J \le K - 2$.
- $b$ es la cantidad de rectas menos uno.
- La **serie de $Q$** es la de BANDAS, §1. Un **ideal puro con la serie de $Q$** es un ideal de orden $G \subset \mathbb{N}^3$. Tiene dos propiedades. Sus maximales tienen grado $n - 3$. Tiene $h_i$ puntos de grado $i$.
- La **unidad de la columna $j$** es $(j, n - 3 - j, 0)$ (BANDAS, §1). Las unidades de $U$ son $(n - 3 - i, i, 0)$ con $0 \le i \le 2k$.
- La **escalera** de una composición $(w_1, \dots, w_d)$ de $S$ es $E = \bigcup_l [0, S - l) \times [0, l)$. Aquí $l$ recorre los **cortes**: las sumas parciales $w_1 + \dots + w_i$ con $i < d$.

**D′.** Es el algoritmo del informe de D′, §2. Usa un tablero de $n - 1$ filas: $K$ de largo $\kappa$ y una de cada largo $1, \dots, \kappa - 1$. Cada etiqueta ocupa una fila de largo mayor o igual. Una etiqueta de nivel 1 ocupa dos filas. Una **reserva** es una fila que retira una salida (paso 4). Las **filas libres al final** son las que D′ nunca retira. El **desperdicio** $W$ es el largo retirado menos el pago ponderado (informe, Lema 2). El nivel 1 pesa dos.

**Pisos.** Son los del informe, §4. El piso $s$ es una composición de $n - s$, para $1 \le s \le \kappa$. Cada cadena con primera etiqueta $\ge s$ aporta un ladrillo de tamaño $1 + \#\{\text{etiquetas} \ge s\}$. Las demás partes valen 1: son las **unidades sueltas**. $\ell_s$ cuenta las unidades sueltas del piso $s$. El informe deja libres el orden inicial y la unidad suelta que se quita. Elegimos así: si hay unidades sueltas, una va primero. Se quita siempre la última. El ideal $\Gamma = \bigcup_s E_s \times \{s - 1\}$ es puro con la serie de $Q$ (informe, Teorema A). Aquí $E_s$ es la escalera del piso $s$.

## 2. Lema de la cota

**Lema 1.** Sea una configuración del punto 1a en la franja, con $H \le p - \delta$. Sea $k \ge 1$ el número de bandas de FRANJA, §2, y $u = 2k + 1$. Entonces $\sum_q \lambda_2(q) \ge nu$.

*Prueba.* Sea $q$ un punto de $Q$. Sean $h_q$, $c_q$, $v_q$ y $t_q$ las rectas $(2,1)$, $(2,2)$, $(1,2)$ y $(1,3)$ por $q$. Cortan el conjunto de peso $a$ en partes disjuntas. Así $h_q + 2c_q + 2v_q + 3t_q \le m$, como en FRANJA, §1. Una recta $(2,2)$ tiene dos puntos de $Q$. Entonces $c_q \le \lambda_2(q)$.

Ponemos $d_q = \mu - c_q \ge 0$. FRANJA, §1, da $\sum_q d_q = \mu - 2 + 2\delta$. La desigualdad de arriba da $3t_q \le 2d_q + 1$. Ponemos $\varphi(0) = 0$ y $\varphi(d) = \lceil (d - 1)/3 \rceil$ para $d \ge 1$. Entonces $d_q - t_q \ge \varphi(d_q)$.

FRANJA, §2, toma $k \ge 1$ solo en su caso A. Allí $k = \max(k_0, \lceil Y/2 \rceil)$.

- Si $k = \lceil Y/2 \rceil$, (Y1) da $2k \le V_3 - 2\delta$. Con $V_3 = \sum_q t_q$ queda $u \le V_3 - 2\delta + 1 = \mu - 1 - \sum_q (d_q - t_q)$.
- Si $k = k_0 = -\delta$, queda $u = 1 - 2\delta = \mu - 1 - \sum_q d_q$.

En los dos casos, $u \le \mu - 1 - \sum_q \varphi(d_q)$. Ponemos $e_q = \max(0, \mu - \lambda_2(q))$. Vale $e_q \le d_q$, y $\varphi$ es creciente. Así $\sum_q \varphi(e_q) \le \mu - 1 - u$. Todo $e \ge 0$ cumple $e \le 1 + 3\varphi(e)$. Entonces $\sum_q e_q \le n + 3(\mu - 1 - u)$. Vale $\lambda_2(q) \ge \mu - e_q$. Sumando,
$$\sum_q \lambda_2(q) \ge n\mu - n - 3(\mu - 1 - u) = (n - 3)(\mu - 1) + 3u \ge nu.$$
La última desigualdad usa $\mu - 1 \ge u$. $\square$

## 3. Lema F₄

Sea $e \in Q$. Ponemos $B(e) = \sum (|L| - 1)$, sobre las rectas $L \ni e$ con $|L| \ge 4$. Sea $K'(e)$ el tamaño de la recta mayor de $Q - e$.

**Lema 2 (F₄).** Sea $e \in Q$ con $Q - e$ de rango tres y $K'(e) \ge B(e)$. Entonces hay un ideal puro con la serie de $Q$ que contiene $(n - 3 - i, i, 0)$ para $0 \le i < \min(\lambda_2(e), n - 2)$.

*Prueba.* Sea $M$ el matroide de $Q$ y $N = M^*$. Como en el Lema F de BANDAS, $e$ no es lazo ni colazo de $N$. Entonces
$$h_i(N) = h_i(N - e) + h_{i-1}(N / e).$$
Vale $N - e = (M/e)^*$ y $N / e = (M - e)^*$.

*La pieza $A$.* $M/e$ tiene rango dos sobre $n - 1$ elementos. Sus clases paralelas son las rectas por $e$ sin $e$, de tamaños $|L| - 1$. Ordenamos esos tamaños así. Primero van $\lambda_2(e)$ unos. Después va un dos por cada recta de tres puntos. Al final van los tamaños $\ge 3$. Sea $A$ la escalera de esa composición, en el plano $z = 0$. Un matroide de rango dos con clases $a_1, \dots, a_d$ sobre $S$ elementos cumple $Z(x) = x^S - 1 - \sum_j (x^{a_j} - 1)$. Así $y^S Z(1/y) = 1 - \sum_j y^{S - a_j} + (d - 1) y^S$. Por el informe, §4, eso es $(1 - y)^2 P_E(y)$. Entonces $A$ tiene la serie de $(M/e)^*$.

Los enteros $l \le \min(\lambda_2(e), n - 2)$ son cortes. Cada uno da el punto $(n - 2 - l, l - 1, 0) \in A$. Son las unidades pedidas, con $i = l - 1$.

$A$ contiene $\{(x, y, 0) : x + y \le n - 4,\ y \le n - 2 - B(e)\}$. En efecto, $(x, y, 0) \in A$ si algún corte $l$ cumple $y + 1 \le l \le n - 2 - x$. Los cortes contienen todo entero de $[1, \min(\lambda_2(e), n - 2)]$. Desde $\lambda_2(e)$ contienen un entero de cada dos, hasta $n - 1 - B(e)$. Si $B(e) \ge 1$, $n - 1 - B(e)$ es un corte. Si $B(e) = 0$, todo par de enteros consecutivos de $[1, n - 2]$ contiene un corte. Con $x + y \le n - 4$, el intervalo $[y + 1, n - 2 - x]$ tiene dos enteros o más. Con $y \le n - 2 - B(e)$, su extremo izquierdo es $\le n - 1 - B(e)$. Así contiene un corte.

*La pieza $G'$.* $Q - e$ tiene $n - 1$ puntos y rango tres. Su recta mayor tiene $K'(e)$ puntos. D′ da su ideal $\Gamma(Q - e)$, puro de grado $n - 4$ con la serie de $(M - e)^*$. Sus pisos son $1, \dots, n - 1 - K'(e)$, en la coordenada $z$. Ponemos $G' = \{(x, z, y) : (x, y, z) \in \Gamma(Q - e)\}$. Así $G' \subseteq \{y \le n - 2 - K'(e)\}$.

*El ideal.* Ponemos $G = A \cup (G' + e_z)$. Las dos piezas son disjuntas. Bajar $x$ o $y$ deja cada punto en su pieza. Bajar $z$ desde $z \ge 2$ deja el punto en $G' + e_z$. Desde $z = 1$ da un punto $(x, y, 0)$ de $G'$. Cumple $x + y \le n - 4$ e $y \le n - 2 - K'(e) \le n - 2 - B(e)$. Así está en $A$. Entonces $G$ es un ideal. Es puro: los maximales de $A$ tienen grado $n - 3$, y los de $G' + e_z$ también. En grado $i$ tiene $h_i(N - e) + h_{i-1}(N/e) = h_i(N)$ puntos. $\square$

## 4. Caso 1

**Teorema 3 (caso 1).** Sea $Q$ simple de rango tres sobre $n \ge 4$ puntos. Sea $2 \le u \le n - 2$ con $\sum_q \lambda_2(q) \ge nu$ y $K \ge n - u$. Entonces hay un ideal puro con la serie de $Q$ y las unidades $(n - 3 - i, i, 0)$. Aquí $0 \le i < u$.

*Prueba.* Por promedio, algún punto $e$ cumple $\lambda_2(e) \ge u$. $Q - e$ no es colineal. Si lo fuera, $Q$ sería un casi lápiz. Allí vale $\sum_q \lambda_2(q) = 2n - 2 < nu$. Vale $n - 1 \ge \lambda_2(e) + B(e)$. Así $B(e) \le n - 1 - u \le K - 1$. Si $K \ge 3$, $L_0 - e$ es una recta de $Q - e$, y $K'(e) \ge K - 1$. Si $K = 2$, vale $B(e) = 0$. En los dos casos $K'(e) \ge B(e)$. El Lema 2 da las unidades con $i < \min(\lambda_2(e), n - 2)$. Vale $u \le \min(\lambda_2(e), n - 2)$. $\square$

## 5. Las filas libres al final de D′

Sea $\Lambda$ el multiconjunto de filas libres al final de D′ en $Q$.

**Lema 4.** Supongamos que D′ forma alguna cadena. Entonces:

- (a) $\operatorname{área}(\Lambda) = b - W$.
- (b) $W \le \lfloor \kappa/2 \rfloor + \binom{J + 1}{2}$. Es la cota (1) de [IMPARES.md](IMPARES.md), §1.
- (c) Para $1 \le s \le \kappa$, $\ell_s \ge \#\{f \in \Lambda : |f| \ge s\}$.
- (d) Sea $u \le \kappa$. Supongamos que $\Lambda$ tiene una fila de largo $\ge u$. Entonces los pisos $1, \dots, u$ empiezan con una unidad suelta.

*Prueba de (a).* Es la identidad (3) del informe, Lema 2, al final de la corrida. Allí la demanda es nula.

*Prueba de (b).* Seguimos el reparto del informe, Lema 2. Una ronda regular desperdicia $(u_0 - u_1) + \sum_{i=0}^{q} (f_i - u_i)$. Los términos $u_0 - u_1$ suman a lo sumo $\lfloor \kappa/2 \rfloor$. El resto se carga a reservas, una unidad por cargo:

- Si $f_i > u_i$, hay al menos $f_i - u_i$ reservas de largo entre $f_p$ y $f_i$. La fila $f_i$ carga una unidad a $f_i - u_i$ de ellas.
- Una salida que paga $v$ con una fila de largo $w$ desperdicia $w - v$. Cada largo de $[v, w)$ es una reserva anterior. La fila de largo $w$ le carga una unidad.

Así, los cargos a una reserva vienen de filas distintas. Cada una es más larga que la reserva y se retira después. Numeramos las reservas por orden de aparición: $r_1, \dots, r_z$. Cada nivel $\ge 2$ reserva a lo sumo una fila, y el nivel 1 dos. Así $z \le J + 1$. Fijamos $r_\ell$.

- Sea una ronda posterior a la creación de $r_\ell$, con $p'$ niveles activos. Supongamos que empieza con a lo sumo $p'$ filas libres más largas que $r_\ell$. Sea $R$ la primera ronda así. Antes de $R$ ninguna ronda regular carga a $r_\ell$. En efecto, un cargo regular pide $f_p < r_\ell$. Entonces hay a lo sumo $p$ filas libres más largas que $r_\ell$. Antes de $R$ solo cargan las salidas. Crean las reservas $r_{\ell+1}, \dots, r_{z'}$, donde $z'$ cuenta las reservas al empezar $R$. Dan a lo sumo $z' - \ell$ cargos. Desde $R$, cada cargo viene de una de las $p'$ filas libres más largas que $r_\ell$. Dan a lo sumo $p'$ cargos. En $R$ el nivel 1 sigue activo. Así $z' \le J - p'$. El total es a lo sumo $J - \ell$.
- Si ninguna ronda posterior a la creación de $r_\ell$ cumple eso, solo cargan las salidas posteriores a $r_\ell$. Dan a lo sumo $z - \ell \le J + 1 - \ell$ cargos.

Sumando sobre $\ell \le z \le J + 1$, $W \le \lfloor \kappa/2 \rfloor + \sum_{\ell=1}^{J+1} (J + 1 - \ell) = \lfloor \kappa/2 \rfloor + \binom{J+1}{2}$.

*Prueba de (c).* Una etiqueta $t \ge s$ ocupa filas de largo $\ge t \ge s$. Su cadena tiene primera etiqueta $\ge s$, porque las etiquetas de una cadena decrecen. El ladrillo de esa cadena en el piso $s$ mide $1 + \#\{\text{etiquetas} \ge s\}$. Es la cantidad de filas que ocupan esas etiquetas: la primera ocupa dos. Así los ladrillos del piso $s$ suman las filas ocupadas por etiquetas $\ge s$. Hay $n - s$ filas de largo $\ge s$, y el piso suma $n - s$. Entonces $\ell_s$ cuenta las filas de largo $\ge s$ sin etiqueta $\ge s$. Entre ellas están las filas libres al final.

*Prueba de (d).* Por (c), $\ell_s \ge 1$ para $1 \le s \le u$. Con $\ell_1 \ge 1$, el piso 1 empieza con una unidad suelta. Del piso $s$ al $s + 1$, con $s < u$:

- Si algún ladrillo pierde, no se quita nada. Las unidades nuevas van detrás de un ladrillo. El frente no cambia.
- Si ningún ladrillo pierde, se quita la última unidad suelta. Si fuera la del frente, sería la única. Quedaría $\ell_{s+1} = 0$: absurdo.

Así los pisos $1, \dots, u$ empiezan con una unidad suelta. $\square$

## 6. Una desigualdad

**Lema 5.** Sean $J \ge 1$, $K \ge J + 2$, $2 \le u \le \kappa - 1$ y $n = K + \kappa$. Entonces
$$\max\Big(\frac{nu}{2} + 1,\ (K - 1)(J + 1) + 1\Big) > \frac{\kappa}{2} + \binom{J + 1}{2} + \binom{u}{2}.$$

*Prueba.* Llamamos $A$, $B$ y $T$ a los tres términos, en orden. Con $n = K + \kappa$ vale
$$2(A - T) = Ku + (\kappa - u)(u - 1) + 2 - J(J + 1).$$

- Si $u \ge J + 1$: vale $Ku \ge (J + 2)(J + 1)$ y $(\kappa - u)(u - 1) \ge 0$. Así $A > T$.
- Si $u \le J$: sumamos las dos diferencias.
$$2(A - T) + 2(B - T) = Ku + 2(J + 1)(K - 1 - J) + 4 + \kappa(u - 2) - 2u(u - 1).$$
Vale $Ku \ge (J + 2)u \ge u^2 + 2u$. Vale $2(J + 1)(K - 1 - J) \ge 2J + 2$. Vale $\kappa(u - 2) \ge (u + 1)(u - 2)$. La suma es al menos $3u + 2J + 4 > 0$. Así $A > T$ o $B > T$. $\square$

El modo `aritmetica` de [segmentos/unidades.py](segmentos/unidades.py) recorre los enteros. Allí controla la cota del Teorema 6, con $\lceil nu/2 \rceil$ y $\lfloor \kappa/2 \rfloor$. También pide a z3 la negación del Lema 5 sobre los reales. z3 responde `unsat` (§9).

## 7. Caso 2 y el teorema

**Teorema 6 (caso 2).** Sea $Q$ simple de rango tres sobre $n \ge 4$ puntos. Sea $2 \le u \le n - 2$ con $\sum_q \lambda_2(q) \ge nu$ y $K \le n - u - 1$. Sea $\Gamma'$ el ideal $\Gamma$ de D′ con $y$ y $z$ intercambiados. Entonces $\Gamma'$ es puro con la serie de $Q$. Contiene las unidades $(n - 3 - i, i, 0)$, para $0 \le i < u$.

*Prueba.* Intercambiar dos coordenadas conserva el ideal, la pureza y la serie. Vale $u \le \kappa - 1$. Basta ver que los pisos $1, \dots, u$ de $\Gamma$ empiezan con una unidad suelta. En efecto, el corte 1 del piso $s$ da el punto $(n - s - 2, 0, s - 1)$ de $\Gamma$. Con $s = i + 1$ es $(n - 3 - i, 0, i)$.

Si ninguna recta distinta de $L_0$ tiene tres puntos, D′ no forma cadenas. Todo piso es de unidades sueltas, y está hecho. Si no, existe $L_1$. Acotamos $b$ de dos maneras:

- Hay $\frac12 \sum_q \lambda_2(q) \ge nu/2$ rectas de dos puntos. Con $L_0$ y $L_1$ queda $b \ge nu/2 + 1$.
- Un punto de $L_0 - L_1$ y uno de $L_1 - L_0$ determinan una recta. Pares distintos dan rectas distintas, y ninguna es $L_0$ ni $L_1$. Hay al menos $(K - 1)(J + 1)$ pares. Así $b \ge (K - 1)(J + 1) + 1$.

Por el Lema 5, $b > \lfloor \kappa/2 \rfloor + \binom{J+1}{2} + \binom{u}{2}$. Por el Lema 4 (a) y (b), $\operatorname{área}(\Lambda) > \binom{u}{2}$. Supongamos que toda fila de $\Lambda$ mide menos de $u$. Como $u \le \kappa - 1$, son filas de la escalera, de largos distintos. Su área es a lo sumo $1 + 2 + \dots + (u - 1) = \binom{u}{2}$: absurdo. Así $\Lambda$ tiene una fila de largo $\ge u$. El Lema 4 (d) termina la prueba. $\square$

**Teorema de las unidades.** Si $K \ge n - u$, vale el Teorema 3. Si no, vale el Teorema 6. $\square$

## 8. Corolario

**Corolario.** Sea una configuración del punto 1a con $n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Entonces vale Stanley para todo $w \ge a$.

*Prueba.* TEOREMA_IMPAR, §4, deja abierto un solo caso: $m$ impar, la franja con $H \le p - \delta$ y $k \ge 1$. FRANJA, §2, da allí R-sat con $k$ bandas, con $k \le p - 1$. El Corolario de TEOREMA_R_SAT_BANDAS da Stanley si $G_Q^0$ contiene $U$. Aquí $G_Q^0$ es cualquier ideal puro con la serie de $Q$ (BANDAS, §5, Teorema S″). Ponemos $u = 2k + 1$. Con $C \ge 1$, una recta tiene exactamente dos puntos de $Q$. Con $n \ge 5$, $Q$ no es colineal. Así $Q$ tiene rango tres. Vale $3 \le u \le n - 2$. El Lema 1 da $\sum_q \lambda_2(q) \ge nu$. El Teorema de las unidades da $G_Q^0$. $\square$

Así el corolario ya no usa la Conjetura F′ ni un punto bueno. Con $n$ par, los Teoremas P y P+ daban Stanley con $C \ge 1$ y $V_3 \ge 1$. Ver [SEGMENTOS.md](SEGMENTOS.md), §8, y [TEOREMA_P_MAS.md](TEOREMA_P_MAS.md).

## 9. Cómputo

[segmentos/unidades.py](segmentos/unidades.py) no usa otros programas. Implementa D′, los pisos, $\Gamma$, el Lema F₄ y la serie de BANDAS, §1. Cada ideal pasa tres controles. Es un ideal de orden. Es puro de grado $n - 3$. Tiene la serie de $Q$.

| modo | qué hace | resultado |
|---|---|---|
| `unidades.py familias 2500 1` | ver abajo | 2.490 espacios; 31.580 ideales (1.627 del caso 1, 29.953 del caso 2) |
| `unidades.py familias 2500 2` | lo mismo, otra semilla | 2.493 espacios; 31.627 ideales (1.635 del caso 1, 29.992 del caso 2) |
| `unidades.py f4 1500 3 6 24` | Lema F₄ en cada punto que lo cumple, con $6 \le n \le 24$ | 9.177 ideales; 3.049 puntos sin F₄ |
| `unidades.py aritmetica 150` | cota del Teorema 6 en los enteros con $n \le 150$; z3 sobre el Lema 5 en los reales | 19.190.605 casos, margen mínimo 4; z3: `unsat` |

El modo `familias` toma espacios de cinco familias. Cuatro son: al azar, rondas de bloques, dos rectas grandes y grillas. La quinta toma subconjuntos de $\mathrm{PG}(2, q)$, con $q \in \{2, 3, 5, 7\}$. En cada espacio controla $b - \operatorname{área}(\Lambda) \le \lfloor \kappa/2 \rfloor + \binom{J+1}{2}$. Esa cota reúne el Lema 4 (a) y (b). Controla también el Lema 4 (c) y la conclusión del Teorema 6. Después construye el ideal del teorema para cada $u$ de 2 a $\min(\lfloor \sum_q \lambda_2(q)/n \rfloor, n - 2)$. Comprueba que contiene las $u$ unidades. Ningún control falló. El margen mínimo de esa cota fue 1.

## 10. Intentos y alcance

- **Las $u$ sueltas del piso 1.** Otra opción pide $\ell_1 \ge u$. Daría las unidades sin intercambiar coordenadas. Pero $\ell_1 \ge u$ falla en el caso 2. Un ejemplo tiene $n = 17$, $L_0 = \{0, \dots, 7\}$ y $L_1 = \{7, \dots, 14\}$. Sus otras rectas grandes son $\{0, 8, 15, 16\}$, $\{1, 9, 15\}$ y $\{2, 10, 16\}$. Allí $u = 8$ y $\ell_1 = 7$. Lo halló la revisión (REVISION_UNIDADES, E1). El Teorema 6 vale allí.
- **F₄ solo.** Con $K < n - u$, la prueba del Teorema 3 no da $K'(e) \ge B(e)$. Por eso el caso 2 usa D′.
- **La cara entera.** El teorema da $U$, no la cara $F$. La Conjetura F′ pide $F$ y sigue abierta. BANDAS, §3, conjetura sin prueba que en $\Gamma$ solo el piso 1 contiene $F$. Esta nota no la decide. $\Gamma'$ tiene a lo sumo $\kappa$ unidades. Así contiene $F$ solo si $K = 2$.
- **Lo que falta.** Esta nota no trata $n = 3$. Fuera del punto 1a siguen abiertos los casos del [prompt vigente](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Por ejemplo, combinar a la vez rectas $(3,1)$, $(2,2)$ y $(1,3)$.

## 11. Reproducción

```
python3 segmentos/unidades.py aritmetica 150
python3 segmentos/unidades.py f4 1500 3 6 24
python3 segmentos/unidades.py familias 2500 1
python3 segmentos/unidades.py familias 2500 2
```

El modo `aritmetica` necesita z3 para la parte real. Los registros son `segmentos/unidades_*.log`.
