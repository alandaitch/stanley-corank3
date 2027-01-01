# La mezcla de rectas (3,1) y (2,2)

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Tratamos dos pesos $w \ge a$ con rectas mixtas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$. [TRES_MAS_UNO.md](TRES_MAS_UNO.md) cubre $(3,1)$ sin $(2,2)$. [UNIDADES.md](UNIDADES.md) cierra el punto 1a con $n$ impar: $(2,2)$ con $(1,3)$. **Esta nota no prueba Stanley para la mezcla en general.** Prueba tres lemas, dos corolarios y una proposición. Prueba además un teorema finito y el caso $m = 2$ para todo $n$.

- **Lema 1 (conversión).** En una cuadrícula válida, dos rectas $(2,1)$ apiladas se convierten en una $(2,2)$ (§2).
- **Lema 2 y Corolario 3.** El vector $(n, m, H_3, H + 2C, V)$ cumple las cotas del Teorema A. Sea una cuadrícula válida para él, con $C$ pares convertibles que no se tocan. Con los $G_Q^0$ y $G_T^0$ de sus unidades, da Stanley (§3).
- **Proposición 4 (obstáculo).** Una configuración realizable con vector $(8, 2, 1, 1, 4, 0)$ no tiene cuadrícula estándar. La prueba es a mano (§4).
- **Lema 5 (patrones de unidades).** Sea $Q$ pavimento: sus rectas tienen a lo sumo tres puntos. Entonces $G_Q^0$ omite y contiene unidades de la cara $z = 0$ casi a gusto (§5).
- **Corolario 6.** La Conjetura F′ de [BANDAS.md](BANDAS.md) vale para todo $Q$ pavimento. Cubre Fano, $\mathrm{AG}(2,3)$, Pappus, Möbius–Kantor y Desargues (§5).
- **Teorema 7 (cómputo).** Sea $n \le 7$ y $m \le 6$, o $n = 8$ y $m \le 4$. Si $Q$ es pavimento, la configuración cumple Stanley (§6).
- **Teorema 8 ($m = 2$).** Sea $m = 2$ y $Q$ pavimento. Entonces la configuración cumple Stanley para todo $n$. La prueba da una cuadrícula explícita (§7).
- **Ideales explícitos.** Siete configuraciones realizables no tienen cuadrícula estándar. Sus ideales 3D pasaron el control de TRES_MAS_UNO con siete pares de pesos (§6). La construcción del Teorema 8 pasó el mismo control en diez configuraciones. Una tiene $\mathrm{AG}(2,3)$ entero en $Q$ (§7).
- **Lo que falta.** Un lema de patrones para $Q$ con rectas de cuatro puntos o más. Una familia de cuadrículas con unidades para $m \ge 3$ (§8).
- **Continuación.** [INDUCCION.md](INDUCCION.md) prueba el caso $m \le 12$ para todo $n$, con $Q$ pavimento. Contiene el Teorema 8 y el caso $Q$ pavimento del Teorema 7.
- **Revisión.** Una instancia independiente revisó la nota ([REVISION_MEZCLA.md](REVISION_MEZCLA.md)). No halló errores. Halló tres fallas menores. Están corregidas.

## 1. Marco

$Q$ tiene $n$ puntos de peso $w$. $T$ tiene $m$ puntos de peso $a$, con $w \ge a$. Una recta $(r, s)$ tiene $r$ puntos en $Q$ y $s$ en $T$. Las rectas mixtas son de los tipos $(3,1)$, $(2,2)$, $(2,1)$, $(1,2)$ y $(1,1)$. Las rectas de $Q$ o de $T$ solos son libres. El **vector** es $(n, m, H_3, C, H, V)$. Cuenta las rectas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$, en ese orden. Suponemos $H_3 \ge 1$ y $C \ge 1$. Con $C = 0$ vale el Teorema A de TRES_MAS_UNO. Con $H_3 = 0$ vale [IMPARES.md](IMPARES.md).

**Cuadrícula.** Usamos la cuadrícula de TRES_MAS_UNO, §1. Tiene $n$ columnas y $m$ filas. La fila $m - 1$ es la de abajo: apoya en la pieza de $Q$. La columna $n - 1$ apoya en la pieza de $T$. La celda $(j, i)$ lleva una rebaja $d(j, i)$. Por el Lema 1 de TRES_MAS_UNO, una recta $(r, s)$ cuesta un bloque de rebajas $r \times s$:

| recta | rebajas |
|---|---|
| $(3,1)$ | $2w$, $w$, $0$ |
| $(2,2)$ | $w + a$, $w$, $a$, $0$ |
| $(2,1)$ | $w$, $0$ |
| $(1,2)$ | $a$, $0$ |

Cada celda resta un término de la serie. El término depende solo de su rebaja (TRES_MAS_UNO, (1)). Así basta el **conteo**. Pide $H_3$ celdas $2w$ y $C$ celdas $w + a$. Pide además $H_3 + C + H$ celdas $w$ y $C + V$ celdas $a$. Las demás llevan $0$.

**Reglas estándar.** Son las de [SEGMENTOS.md](SEGMENTOS.md), §1, y del Lema 2 de TRES_MAS_UNO. Cada una debe valer para todo $w \ge a$.

- (R1) Monotonía horizontal: $d(j, i) - d(j + 1, i) \le w$.
- (R2) Monotonía vertical: $d(j, i) - d(j, i + 1) \le a$.
- (R3) Pureza: una celda con $d > 0$ y altura no nula pide $d(j + 1, i) = d - w$ o $d(j, i + 1) = d - a$.
- (R4) La columna $n - 1$ lleva rebajas $\le a$.
- (R5) La fila de abajo lleva rebajas en $\{0, w, 2w\}$. Un $2w$ en la columna $j$ pide que $G_Q^0$ omita la unidad $(j, n - 3 - j, 0)$.

La altura de $(j, i)$ es $(n - 1 - j)w + (m - 1 - i)a - d(j, i)$. En (R3), $d - w$ y $d - a$ deben ser rebajas como formas en $(w, a)$. Por ejemplo, una $w$ pide un $0$ a su derecha: $w - a$ no es una rebaja. (R5) sigue del Lema 2 (4) de TRES_MAS_UNO y de la pureza. Con $w > a$, una $a$ abajo no tiene sucesor. Una $w + a$ abajo pediría una $a$ a su derecha. La altura no es negativa: lo implican (R1), (R2), (R4) y (R5).

**Unidades.** La **unidad de la columna $j$** es $(j, n - 3 - j, 0)$ (BANDAS, §1). Dos variantes de (R3) usan unidades:

- (R3′) Sea una $w$ abajo, en la columna $j \le n - 3$. Es pura si $G_Q^0$ contiene la unidad de la columna $j$. BANDAS, §1, lo prueba. El punto más alto de la celda tiene su sucesor en la pieza de $Q$.
- (R3″) Sea una $a$ en $(n - 1, i)$, con $i \le m - 3$. Es pura si $G_T^0$ contiene $(0, m - 3 - i, i)$. Es la misma cuenta en la pieza de $T$. El Teorema A la usa con $i = 0$: es su unidad persistente (TRES_MAS_UNO, §4.2).

Una **cuadrícula estándar** cumple las reglas estándar. Es una cuadrícula única o un eje partido $\Gamma(m_1, m_2)$ (TRES_MAS_UNO, §1.2). En el eje partido cada cuadrícula cumple las reglas, y el conteo es conjunto. El Lema 3 de TRES_MAS_UNO (Dos Caras) fija las columnas de los $2w$. En la cuadrícula 1 son $3t$, con $t < q_1$. En la 2 son $3u + \sigma$, con $u < q_2$. El lema elige $\sigma \in \{0, 2\}$ según $Q$. Con $q_2 > 0$, $\sigma$ depende solo de $Q$. Lo muestra el caso 2 de la prueba del Lema 3. Con $q_2 = 0$, $\sigma$ no importa. Una **cuadrícula válida** cumple las reglas estándar, con (R3′) y (R3″) permitidas. Sea una cuadrícula válida. Los Lemas 1 y 2 de TRES_MAS_UNO dan un ideal puro con la serie pedida. Hace falta que $G_Q^0$ y $G_T^0$ tengan las unidades usadas. $G_Q^0$ debe omitir las unidades de (R5). Así vale Stanley.

## 2. Conversión

**Lema 1.** Sea una cuadrícula válida. Supongamos que las filas $i$ e $i + 1$ llevan $(w, 0)$ en las columnas $c$ y $c + 1$. Supongamos además:

- (a) $d(c + 1, i - 1) \ne a$, si $i \ge 1$;
- (b) $d(c, i - 1) \ne w + a$, si $i \ge 1$;
- (c) $d(c - 1, i) \ne 2w$, si $c \ge 1$.

La hipótesis (b) sigue de (a). La celda $(c + 1, i - 1)$ está sobre un $0$: por (R2) y (a), vale $0$. Así (R1) da $d(c, i - 1) \le w$.

Pongamos $d(c, i) = w + a$ y $d(c + 1, i) = a$. La cuadrícula nueva es válida, con las mismas unidades. Su conteo cambia una $w$ y un $0$ por una $w + a$ y una $a$.

*Prueba.* La fila $i$ no es la de abajo, porque la fila $i + 1$ existe. Así (R5) y (R3′) no cambian. La columna $c + 1$ recibe una $a$, y (R4) la admite.

- La celda $(c, i)$ vale $w + a$. Su vecina derecha vale $a = (w + a) - w$: es pura. Debajo hay $w$: $(w + a) - w = a$ cumple (R2). A su derecha: $(w + a) - a = w$ cumple (R1). A su izquierda, toda rebaja es $\le 2w$: cumple (R1). Arriba había una rebaja $y$ con $y - w \le a$. Ahora $y - (w + a) \le 0$.
- La celda $(c + 1, i)$ vale $a$. Debajo hay $0$: es pura y cumple (R2). A su derecha cumple (R1), pues $a \le w$. Arriba había $y' \in \{0, a\}$, por (R2) sobre el $0$. Ahora $y' - a \le 0$.
- Quedan las celdas cuya pureza usaba una celda cambiada. La celda $(c - 1, i)$ la usaba solo si valía $2w$: lo excluye (c). La celda $(c, i - 1)$ la usaba solo si valía $w + a$: lo excluye (b). La celda $(c + 1, i - 1)$ la usaba solo si valía $a$: lo excluye (a). Una celda pura por (R3″) no usa celdas de la cuadrícula.

El conteo cambia como dice el enunciado. $\square$

Un par de filas así es un **par convertible**. Una conversión cambia solo las celdas $(c, i)$ y $(c + 1, i)$. Así se convierten uno tras otro varios pares que no se tocan. Dos pares **no se tocan** si no comparten celdas.

## 3. Reducción al Teorema A

**Lema 2.** Sea una configuración realizable con vector $(n, m, H_3, C, H, V)$, $H_3 \ge 1$ y $C \ge 1$. Entonces el vector $(n, m, H_3, H + 2C, V)$ cumple las cotas 1 a 4 del Teorema A. Están en TRES_MAS_UNO, §3. Además $\operatorname{rk}(Q) = 3$, y $\operatorname{rk}(T) = 3$ si $m \ge 3$.

*Prueba.* Sea un par de un punto de $Q$ y uno de $T$. Está en una sola recta.

1. Una recta $(3,1)$ tiene 3 de esos pares. Una $(2,2)$ tiene 4. Las $(2,1)$ y $(1,2)$ tienen 2. Así $3 H_3 + 4C + 2H + 2V \le nm$. Es la cota 1 para $(H_3, H + 2C, V)$.
2. La cota 2 habla de $H_3$. Su prueba vale igual.
3. Sea $t \in T$. Por $t$ pasan $h_{3,t}$ rectas $(3,1)$, $c_t$ rectas $(2,2)$ y $h_t$ rectas $(2,1)$. Son disjuntas en $Q$. Así $3 h_{3,t} + 2(c_t + h_t) \le n$. Vale $\sum_t (c_t + h_t) = 2C + H$, pues cada recta $(2,2)$ tiene dos puntos de $T$. La envolvente (4) de TRES_MAS_UNO da $2C + H \le \Phi(n, m, H_3)$. Es la cota 3.
4. La cota 4 dice $V \le n \lfloor m/2 \rfloor$. Su prueba vale igual. Las rectas $(1,2)$ por un punto de $Q$ son disjuntas en $T$.

Supongamos $Q$ colineal. Su recta contendría los tres puntos de $Q$ de una recta $(3,1)$. Sería esa recta, y tendría todo $Q$. Una recta $(2,2)$ tendría dos puntos en ella: sería la misma recta, absurdo. Si $T$ fuera colineal con $m \ge 3$, una recta $(2,2)$ tendría dos puntos de $T$. Contendría todo $T$, absurdo. $\square$

**Corolario 3.** Sea una configuración realizable como en el Lema 2. Sea una cuadrícula válida para $(n, m, H_3, H + 2C, V)$. Supongamos que tiene $C$ pares convertibles que no se tocan. Supongamos además que hay $G_Q^0$ y $G_T^0$ puros con las series de $Q$ y $T$. Deben contener las unidades que usa la cuadrícula. $G_Q^0$ debe omitir las de (R5). Entonces la configuración cumple Stanley, con todo $w \ge a$.

*Prueba.* El Lema 1 convierte los $C$ pares. El conteo pasa al del vector $(n, m, H_3, C, H, V)$. Las columnas de los $2w$ y las unidades no cambian. Así sirven los mismos $G_Q^0$ y $G_T^0$. $\square$

Falta hallar esa cuadrícula. La §4 muestra que a veces no hay ninguna estándar.

## 4. Un obstáculo

Sea $Q = \{0, \dots, 7\}$ y $T = \{8, 9\}$. Las rectas mixtas de tres puntos o más son estas:

| tipo | rectas |
|---|---|
| $(3,1)$ | $\{0, 1, 2, 8\}$ |
| $(2,2)$ | $\{3, 4, 8, 9\}$ |
| $(2,1)$ | $\{2, 5, 9\}$, $\{0, 6, 9\}$, $\{1, 7, 9\}$, $\{5, 6, 8\}$ |

Dos de ellas se cortan en a lo sumo un punto. Los demás pares son rectas de dos puntos. Así es un espacio lineal de rango tres. Su vector es $(8, 2, 1, 1, 4, 0)$.

**Proposición 4.** Esa configuración no tiene cuadrícula estándar. Tampoco la tiene con el $2w$ en cualquier columna de la fila de abajo.

*Prueba.* *Eje partido.* Con $m = 2$ vale $m_1 = m_2 = 1$. Cada cuadrícula tiene una sola fila: la de abajo. Por (R5) no lleva $w + a$. Pero $C = 1$ pide una celda $w + a$.

*Cuadrícula única.* Tiene las filas $0$ (arriba) y $1$ (abajo). El conteo pide un $2w$, una $w + a$, seis $w$, una $a$ y siete $0$. Llamamos **grandes** a las celdas $w$, $w + a$ y $2w$.

- El $2w$ está en la fila 1. En efecto, en la fila 0 pediría debajo una rebaja $\ge 2w - a$, por (R2). Para todo $w \ge a$, solo $2w$ sirve, y hay uno solo.
- Sea $j$ la columna del $2w$. Su altura no es negativa: $j \le n - 3 = 5$. Por (R1), $d(j + 1, 1) \ge w$. Por (R5) y la unicidad del $2w$, vale $d(j + 1, 1) = w$.
- En la fila 1, cada $w$ tiene un $0$ a su derecha. En la columna $c \le 5$ lo pide (R3). En la columna 6, (R4) y (R5) ponen $0$ en la columna 7. La columna 7 no lleva $w$, por (R4).
- Sea $k$ la cantidad de $w$ de la fila 1 distintas de $(j + 1, 1)$. La fila 1 tiene el $2w$, $k + 1$ celdas $w$ y sus $k + 1$ ceros. Así $3 + 2k \le 8$, y $k \le 2$.
- Sobre un $0$ solo cabe $0$ o $a$, por (R2). Así toda grande de la fila 0 está sobre una grande de la fila 1.
- La fila 1 tiene $2 + k$ celdas grandes. La fila 0 tiene $5 - k$ celdas $w$ y la $w + a$: son $6 - k$ grandes. Entonces $6 - k \le 2 + k$, y $k = 2$. Toda celda grande de la fila 1 tiene una grande encima.
- La celda $(j, 0)$ está sobre el $2w$, y es grande. Su altura es positiva. Si vale $w$, (R3) pide $d(j + 1, 0) = 0$. Si vale $w + a$, pide $d(j + 1, 0) = a$ o $d(j, 1) = w$. Pero $(j + 1, 0)$ es grande, y $d(j, 1) = 2w$. Las dos opciones fallan.

$\square$

El argumento usa solo el vector. Así ninguna configuración con vector $(8, 2, 1, 1, 4, 0)$ tiene cuadrícula estándar. Una conversión del Lema 1 lleva una cuadrícula estándar a otra estándar. Así ninguna cuadrícula estándar para $(8, 2, 1, 6, 0)$ tiene un par convertible.

## 5. Unidades de la cara $z = 0$

Sea $Q$ **pavimento**: sus rectas tienen a lo sumo tres puntos. Es el matroide pavimento ralo (*sparse paving*). En rango tres, todo matroide simple es pavimento en el sentido usual. Aquí la palabra pide más. Sea $L_3$ la cantidad de rectas de tres puntos de $Q$. Sea $d = n - 3$. Usamos la fórmula de la serie de $Q$ (BANDAS, §1). Da la serie del símplice de grado $\le d$, menos $L_3$ en grado $d$. Así sirve el símplice sin $L_3$ monomios cualesquiera de grado $d$. Es un ideal de orden con la serie de $Q$. Falta la pureza.

**Lema 5.** Sea $Q$ pavimento de rango tres con $n \ge 4$ puntos. Sean $S$ y $K$ conjuntos disjuntos de columnas en $\{0, \dots, n - 3\}$, con $|S| \le L_3$. Entonces hay un ideal puro $G_Q^0$ con la serie de $Q$ que cumple dos cosas. Omite la unidad de cada columna de $S$. Contiene la unidad de cada columna de $K$.

*Prueba.* Sea $A$ el conjunto de monomios $(x, y, z)$ de grado $d$ con $z \ge 1$. Restar 1 a $z$ da una biyección con los monomios de grado $d - 1$. Así $|A| = \binom{n-2}{2}$. Partimos $A$ en tres clases según $y - z \bmod 3$. Sea $R$ una clase de tamaño mínimo. La coloración viene del Lema 3 de TRES_MAS_UNO, caso 1. Sea $X = \{(x, d - 1 - x, 1) : x \in S \text{ y } x + 1 \in S\}$. Borramos las unidades de $S$ y $L_3 - |S|$ puntos de $A \setminus (R \cup X)$. Las unidades de $K$ quedan: no están en $S$ ni en $A$.

*Pureza.* Los monomios de grado $\le d - 2$ conservan sus sucesores. Sea $\mu = (x, y, z)$ de grado $d - 1$.

- Sea $z \ge 1$. Los tres sucesores de $\mu$ están en $A$. Sus valores de $y - z \bmod 3$ son $y - z$, $y - z + 1$ e $y - z - 1$: las tres clases. El sucesor de la clase $R$ queda.
- Sea $z = 0$, es decir $\mu = (x, d - 1 - x, 0)$. Sus sucesores son las unidades de las columnas $x$ y $x + 1$, y $(x, d - 1 - x, 1)$. Si $x \notin S$ o $x + 1 \notin S$, queda una unidad. Si no, el tercero está en $X$ y queda.

*Conteo.* Hacen falta $L_3 - |S|$ puntos en $A \setminus (R \cup X)$. Vale $|A \setminus R| \ge \lceil 2|A|/3 \rceil$ y $|X| \le \max(|S| - 1, 0)$. Basta $L_3 \le \lceil 2|A|/3 \rceil$. Por cada punto pasan a lo sumo $\lfloor (n - 1)/2 \rfloor$ rectas de tres puntos. Así $3 L_3 \le n \lfloor (n-1)/2 \rfloor$.

| $n$ | $\lceil 2 \binom{n-2}{2} / 3 \rceil$ | cota de $L_3$ |
|---|---|---|
| 4 | 1 | 1 |
| 5 | 2 | 2 |
| 6 | 4 | 4 |
| 7 | 7 | 7 |

Con $n = 5$, la cota general da 3. Pero dos rectas de tres puntos cubren los cinco puntos. Una tercera tendría dos puntos en una de ellas. Así $L_3 \le 2$. Con $n \ge 8$, vale $L_3 \le n(n-1)/6 \le (n - 2)(n - 3)/3$. La última desigualdad equivale a $n^2 - 9n + 12 \ge 0$. $\square$

El modo `pavimento` de [segmentos/mezcla.py](segmentos/mezcla.py) controla la construcción. Recorre todo $n \le 13$, todo $L_3$ hasta el empaque de ternas y todo $S$. Pone en $K$ el resto de las columnas. Son 71.728 casos, todos puros, con la serie de $Q$ y con el patrón pedido.

**Corolario 6.** Sea $Q$ pavimento de rango tres con $n \ge 4$ puntos. Entonces hay un ideal puro $G_Q^0$ con la serie de $Q$. Contiene la cara $F$ de BANDAS, §1. Así vale la Conjetura F′ (BANDAS, §3) para $Q$ pavimento.

*Prueba.* El Lema 5 con $S = \emptyset$ y $K = \{0, \dots, n - 3\}$ da todas las unidades. Ellas generan $F$. La Conjetura F′ pide $h'$ O-sucesión pura, fuera del casi lápiz. BANDAS, §3, prueba que equivale a un $G_Q^0$ con $F$. $\square$

BANDAS, §3, comprobó F′ con z3 en Fano, $\mathrm{AG}(2,3)$, Pappus, Möbius–Kantor $8_3$ y Desargues. Todos son pavimento. SEGMENTOS, §9, dice que con rectas de tres puntos la cara $z = 0$ no está completa. El Corolario 6 corrige esa frase para $Q$ pavimento. Allí algún $G_Q^0$ tiene la cara entera.

**Ejemplo.** La configuración de la §4 cumple Stanley, para todo $w \ge a$. Su $Q$ es pavimento con $L_3 = 1$: la única recta de tres puntos es $\{0, 1, 2\}$. Ponemos $G_Q^0$ igual al símplice de grado $\le 5$ menos $(0, 5, 0)$. Es puro: $(0, 4, 0)$ conserva el sucesor $(1, 4, 0)$. Contiene la unidad $(1, 4, 0)$ de la columna 1. Con $m = 2$, $G_T^0$ es vacío. La cuadrícula es

| fila | col. 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 | $w$ | $0$ | $0$ | $0$ | $w$ | $0$ | $w + a$ | $a$ |
| 1 | $2w$ | $w$ | $w$ | $0$ | $w$ | $0$ | $w$ | $0$ |

El conteo es el del vector. Valen (R1), (R2) y (R4). El $2w$ de la columna 0 cumple (R5): $G_Q^0$ omite $(0, 5, 0)$. La $w$ de $(1, 1)$ tiene una $w$ a su derecha: es pura por (R3′). Las demás celdas cumplen (R3). El modo `obstaculo` de mezcla.py controla la Proposición 4 y este ejemplo con z3.

## 6. Cómputo

**Método.** [segmentos/mezcla.py](segmentos/mezcla.py) codifica las reglas en z3. Cada regla es una condición sobre formas $\alpha w + \beta a$, como en SEGMENTOS, §1. El modo `mapa` recorre los vectores con $H_3 \ge 1$ y $C \ge 1$. Pide tres conteos de pares:

$$3 H_3 + 4C + 2H + 2V \le nm, \qquad 3 H_3 + C + H \le \binom{n}{2}, \qquad C + V \le \binom{m}{2}.$$

Después filtra con un **modelo por punto**. Pide enteros $h_{3,p}, c_p, h_p, v_p \ge 0$ por punto $p$, con las sumas del vector y estas cotas:

- en $t \in T$: $3 h_{3,t} + 2 c_t + 2 h_t + v_t \le n$ y $c_t + v_t \le m - 1$;
- en $q \in Q$: $h_{3,q} + 2 c_q + h_q + 2 v_q \le m$ y $2 h_{3,q} + c_q + h_q \le n - 1$.

Toda configuración realizable cumple el filtro. No basta: $(4, 3, 1, 1, 1, 0)$ lo cumple y no es realizable. Un vector que lo cumple recibe la primera clase que le sirve:

- **una**: cuadrícula única estándar, con el $2w$ en las columnas $3t$, $t < \min(H_3, \lfloor n/3 \rfloor)$. Vale para todo $Q$, por el Lema 3 con $q_2 = 0$.
- **eje robusto**: eje partido estándar con $\sigma = 0$, y otro con $\sigma = 2$ o $q_2 = 0$. Vale para todo $Q$.
- **eje $\sigma = 0$**: eje partido estándar solo con $\sigma = 0$. Vale si el Lema 3 da $\sigma = 0$. Así pasa con $Q$ pavimento (TRES_MAS_UNO, Lema 3, caso 1).
- **relajada**: cuadrícula única válida con (R3′) y sin (R3″). El $2w$ va en cualquier columna, sin unidad.

Un `unknown` de z3 cuenta como fracaso. Una función aparte controla en Python, sin z3, cada cuadrícula que z3 devuelve. Revisa las reglas y el conteo. Para la clase relajada, el programa busca también una realización. Si la halla, arma el ideal 3D con el $G_Q^0$ del Lema 5. Lo controla con `controlar_ideal` de [control_tres_mas_uno.py](control_tres_mas_uno.py), en siete pares $(w, a)$.

**Teorema 7.** Sea una configuración con $H_3 \ge 1$ y $C \ge 1$, como en la §1. Supongamos $n \le 7$ y $m \le 6$, o $n = 8$ y $m \le 4$. Supongamos que las rectas de $Q$ tienen a lo sumo tres puntos ($Q$ pavimento). Entonces la configuración cumple Stanley para todo $w \ge a$. Con un vector de las clases una o eje robusto, la cumple para todo $Q$.

*Prueba.* Vale $n \ge 4$. Los dos puntos de $Q$ de una recta $(2,2)$ no están ambos en la $(3,1)$. Vale $m \ge 2$. El vector cumple los conteos y el filtro. El mapa le da una clase (tabla de abajo). Las clases una y eje robusto dan una cuadrícula estándar para todo $Q$. Con $Q$ pavimento, el Lema 3 da $\sigma = 0$. Así sirve la clase eje $\sigma = 0$. En la clase relajada, sea $S$ el conjunto de columnas con $2w$. Vale $|S| \le H_3 \le L_3$, por la cota 2 de TRES_MAS_UNO. Sea $K$ el conjunto de columnas que usan (R3′). Vale $S \cap K = \emptyset$: cada columna tiene una sola celda abajo. El Lema 5 da $G_Q^0$. Si $m \ge 3$, el Lema 2 da $\operatorname{rk}(T) = 3$. Entonces sirve cualquier $G_T^0$ puro con la serie de $T$. Por ejemplo, sirve el de D′ ([informe de D′](../../continuacion-2026-11-27/informe.md)). Si $m = 2$, $G_T^0$ es vacío. La cuadrícula es válida. Así vale Stanley. $\square$

| rango | vectores | fuera del filtro | una | eje robusto | eje $\sigma = 0$ | relajada | realizables en la relajada |
|---|---|---|---|---|---|---|---|
| $n = 4$, $2 \le m \le 6$ | 98 | 12 | 68 | 18 | 0 | 0 | — |
| $n = 5$, $2 \le m \le 6$ | 542 | 44 | 498 | 0 | 0 | 0 | — |
| $n = 6$, $2 \le m \le 6$ | 1.572 | 68 | 1.189 | 310 | 0 | 5 | 0 de 5 |
| $n = 7$, $2 \le m \le 6$ | 3.451 | 183 | 3.227 | 29 | 0 | 12 | 1 de 12, 2 sin decidir |
| $n = 8$, $2 \le m \le 4$ | 751 | 34 | 607 | 101 | 0 | 9 | 6 de 9 |
| total | 6.414 | 341 | 5.589 | 458 | 0 | 26 | 7 de 26, 2 sin decidir |

La clase eje $\sigma = 0$ quedó vacía. Toda clase relajada halló su cuadrícula. La búsqueda de realización del mapa tiene tope de dos minutos. Dejó ocho casos sin decidir. Corridas con tope de dos horas decidieron seis: ninguno es realizable. Quedan sin decidir $(7, 5, 5, 1, 0, 8)$ y $(7, 5, 5, 2, 0, 6)$. El Teorema 7 no depende de eso. La búsqueda pide solo las rectas mixtas, sin condición sobre $Q$. Así un `unsat` excluye toda configuración con ese vector.

El modo `unica` toma los 458 vectores de la clase eje robusto. Busca para cada uno una cuadrícula única relajada. La halla en los 458. Así, con $Q$ pavimento, el mapa entero se cubre con cuadrículas únicas.

**Ideales explícitos.** Siete configuraciones realizables no tienen cuadrícula estándar. Seis tienen $n = 8$: sus vectores son $(8, 2, 1, 1, 4, 0)$, $(8, 2, 2, 1, 3, 0)$, $(8, 3, 4, 2, 2, 0)$, $(8, 4, 1, 5, 4, 0)$, $(8, 4, 5, 3, 2, 0)$ y $(8, 4, 6, 3, 1, 0)$. La séptima tiene vector $(7, 5, 3, 6, 0, 1)$. El programa completa cada una con rectas de dos puntos. Arma su ideal 3D con la cuadrícula relajada. Usa el $G_Q^0$ del Lema 5 y el $G_T^0$ de D′. `controlar_ideal` aprobó los siete ideales con los siete pares $(w, a)$. Controla que el ideal sea de orden y puro. Controla también que tenga la serie de la configuración. Los registros del modo `mapa` marcan esos siete controles con `ideal 3D correcto`.

## 7. Dos puntos de peso $a$

**Teorema 8.** Sea $m = 2$ y $Q$ pavimento: sus rectas tienen a lo sumo tres puntos. Toda configuración con $H_3 \ge 1$ y $C \ge 1$, como en la §1, cumple Stanley para todo $w \ge a$.

*Prueba.* Toda recta $(2,2)$ o $(1,2)$ contiene los dos puntos de $T$. Así $C = 1$ y $V = 0$. Sea $t \in T$. Por $t$ pasan $h_{3,t}$ rectas $(3,1)$, la recta $(2,2)$ y $h_{t}$ rectas $(2,1)$. Son disjuntas en $Q$. Así $3 h_{3,t} + 2 + 2 h_t \le n$. Sumamos sobre $t$:

$$3 H_3 + 2H \le 2n - 4. \tag{N1}$$

Además $h_{3,t} \le (n - 2)/3$, y así $H_3 \le 2(n - 2)/3$. Como $H_3 \ge 1$, vale $n \ge 5$.

*Construcción.* Sea $\beta = \lfloor (n - 1)/2 \rfloor$. Ponemos

$$k = \max(0, H_3 - \beta), \quad b = H_3 - k, \quad x = \min(1 + H, \ n - 1 - 2b), \quad G = 2b + x, \quad t = 1 + H - x.$$

- Fila de abajo: $(2w, w)$ en las columnas $2p$ y $2p + 1$, para $p < b$. Después $w$ en las columnas $2b$ a $G - 1$. Después $0$.
- Fila de arriba: $(2w, w, 0)$ en las columnas $4q$ a $4q + 2$, para $q < k$. Sea $s = 4k - 1$ si $k \ge 1$, y $s = 0$ si $k = 0$. Ponemos $w$ en las columnas $s + 2r$, para $r < t$. Ponemos $w + a$ en la columna $G - 1$ y $a$ en la $G$. El resto lleva $0$.
- $S$ es el conjunto de columnas $2p$ con $p < b$. $K$ tiene las columnas $c \le n - 3$ cuya $w$ de abajo tiene vecina derecha no nula.

*Conteo.* Hay $b + k = H_3$ celdas $2w$, una $w + a$ y una $a$. Hay $(b + x) + (k + t) = H_3 + 1 + H$ celdas $w$.

*Lugar.* Hace falta $G \le n - 1$. Arriba, las ternas piden $4(k - 1) \le 2b - 2$ y $4k \le G$. Las $w$ libres piden $2t \le G - 1 - s$.

- Sea $k = 0$. Vale $2b = 2H_3 \le 2\beta \le n - 1$, y así $G \le n - 1$. Si $x = 1 + H$, vale $t = 0$. Si no, vale $G = n - 1$ y $t = H + 2H_3 + 2 - n$. Por (N1), $2t \le H_3 \le \beta \le n - 2 = G - 1$.
- Sea $k \ge 1$. Vale $b = \beta$ y $x = n - 1 - 2\beta \in \{0, 1\}$. Así $G = n - 1$. Usamos $H_3 \le 2(n - 2)/3$ y $2\beta \ge n - 2$. La primera condición de las ternas equivale a $2H_3 \le 3\beta + 1$. Vale, pues $4(n - 2)/3 \le 3(n - 2)/2 + 1$. La segunda equivale a $4H_3 \le 4\beta + n - 1$. Vale, pues $8(n - 2)/3 \le 3n - 5$. Para las $w$ libres, sea $\rho = n - 1 - 2\beta$. Por (N1), $2t = 2 + 2H - 2\rho \le 2n - 2 - 3H_3 - 2\rho$. Hace falta $2t \le G - 4k = 3n - 3 - 4H_3 - 2\rho$. Basta $H_3 \le n - 1$.

*Reglas.* Abajo, cada $2w$ tiene una $w$ a su derecha. Su columna es $\le 2b - 2 \le n - 3$: la altura no es negativa. (R5) vale con $S$. Cada $w$ con vecina derecha no nula está en una columna $\le G - 2 \le n - 3$. Es pura por (R3′) con $K$. La columna $n - 1$ lleva $0$ abajo. Arriba, cada $2w$ está sobre un $2w$ y tiene una $w$ a su derecha. Su columna es $\le 4k - 4 \le n - 5$: la altura no es negativa. Cada $w$ está sobre una celda grande y tiene un $0$ a su derecha. La $w + a$ está sobre una $w$ y tiene la $a$ a su derecha. La $a$ está sobre un $0$. (R1) vale en las dos filas. Los saltos son $2w \to w$, $w + a \to a$ y otros $\le w$. (R2) vale porque toda celda grande de arriba está sobre una grande. (R4) vale: la columna $n - 1$ lleva a lo sumo la $a$.

*Ideal.* Vale $|S| = b \le H_3 \le L_3$ y $S \cap K = \emptyset$. El Lema 5 da $G_Q^0$. Con $m = 2$, $G_T^0$ es vacío. La cuadrícula es válida. $\square$

El modo `m2` de mezcla.py arma la construcción con $5 \le n \le 200$. Recorre todo vector con (N1) y $H_3 \le 2\lfloor (n - 2)/3 \rfloor$. Toda configuración cumple esa cota, pues $h_{3,t}$ es entero. Son 868.923 vectores. El control directo en Python aprobó todas las cuadrículas. El modo `ideal_m2` arma ideales 3D con esta construcción. Usa diez configuraciones realizables con $8 \le n \le 14$:

- la de la §4;
- dos con $n = 11$ y vector $(11, 2, 6, 1, 0, 0)$. $Q$ tiene la rejilla $3 \times 3$. Sus filas pasan por un punto de $T$. Sus columnas pasan por el otro. En la primera, $L_3 = 6$. En la segunda, $Q$ contiene además las seis diagonales: es $\mathrm{AG}(2,3)$ entero, con $L_3 = 12$;
- siete que z3 halló con `realiza`.

`controlar_ideal` aprobó los diez ideales con los siete pares $(w, a)$.

## 8. Lo que falta

- **Patrones con rectas largas.** Sea $Q$ con una recta de cuatro puntos o más. Entonces $G_Q^0$ no contiene todo el símplice de grado $n - 4$. El Lema 5 no aplica. D′ y el Lema 3 de TRES_MAS_UNO evitan unidades al principio de la cara. [UNIDADES.md](UNIDADES.md) da unidades al final, en las columnas $n - 3 - i$ con $i < u$. Falta combinar las dos cosas.
- **Una familia para $m \ge 3$.** El Teorema 7 es finito. El Teorema 8 usa la fila de abajo con unidades. Allí una $w$ no gasta un $0$. Hace falta llevar esa idea a $m \ge 3$. Después hay que medir la capacidad, como en el Teorema A. El mapa sugería que alcanzan cuadrículas únicas relajadas (§6). Con $m = 11$ no alcanzan: hay dos vectores realizables sin ellas. [INDUCCION.md](INDUCCION.md) resuelve $m \le 12$ con $Q$ pavimento. Falta todo $m$.
- **La mezcla completa.** Después vienen $(3,1)$ con $(1,3)$. TRES_MAS_UNO, §6, registra allí una obstrucción módulo 3.

**Intentos.**

- Una familia estructurada puso los bloques $(3,1)$ al pie de ternas de columnas. Encima puso segmentos de $(2,2)$ y $(2,1)$. Cubrió menos que la búsqueda libre de z3.
- El Corolario 3 no alcanza: la Proposición 4 lo impide con cuadrículas estándar.
- El primer mapa aceptaba $\sigma = 0$ o $\sigma = 2$ a gusto. Es un error: el Lema 3 elige $\sigma$ según $Q$. El mapa actual separa las clases eje robusto y eje $\sigma = 0$.
- El primer control del Lema 5 acotó $L_3$ por $\lfloor n(n-1)/6 \rfloor$. Con $n = 4$ dio $L_3 = 2$, que no existe, y falló. La cota correcta es el empaque de ternas.

## 9. Reproducción

```
python3 segmentos/mezcla.py pavimento 13
python3 segmentos/mezcla.py obstaculo
python3 segmentos/mezcla.py ideal
python3 segmentos/mezcla.py m2 200
python3 segmentos/mezcla.py ideal_m2
python3 segmentos/mezcla.py mapa 4 6 2 6
python3 segmentos/mezcla.py mapa 7 7 2 4
python3 segmentos/mezcla.py mapa 7 7 5 5 1 1
python3 segmentos/mezcla.py mapa 7 7 5 5 2 2
python3 segmentos/mezcla.py mapa 7 7 5 5 3 6
python3 segmentos/mezcla.py mapa 7 7 6 6 1 1
python3 segmentos/mezcla.py mapa 7 7 6 6 2 2
python3 segmentos/mezcla.py mapa 7 7 6 6 3 3
python3 segmentos/mezcla.py mapa 7 7 6 6 4 6
python3 segmentos/mezcla.py mapa 8 8 2 4
python3 segmentos/mezcla.py unica segmentos/mezcla_mapa_*.log
python3 segmentos/mezcla.py realiza 6 6 1 7 2 0 7200000
python3 segmentos/mezcla.py realiza 7 5 3 4 0 5 7200000
python3 segmentos/mezcla.py realiza 7 5 3 5 0 3 7200000
python3 segmentos/mezcla.py realiza 7 5 5 1 0 8 7200000
python3 segmentos/mezcla.py realiza 7 5 5 2 0 6 7200000
python3 segmentos/mezcla.py realiza 7 5 5 3 0 4 7200000
python3 segmentos/mezcla.py realiza 8 4 2 5 3 0 7200000
python3 segmentos/mezcla.py realiza 8 4 6 2 3 0 7200000
```

Los dos últimos números de `mapa` acotan $H_3$. Con $n = 7$ y $C \ge 1$ vale $H_3 \le 6$, por el segundo conteo de pares. Así los tramos cubren todo. `realiza` toma el vector y un tope en milisegundos. Los registros son `segmentos/mezcla_*.log`. El programa necesita z3. Importa `control_tres_mas_uno.py` para los ideales 3D. El modo `ideal` controla tres configuraciones con $n = 8$. Una es la de la §4.
