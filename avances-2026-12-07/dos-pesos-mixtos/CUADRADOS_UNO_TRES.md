# Cuadrados junto a rectas de uno grande y tres chicos

8 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto. Una instancia independiente lo revisó: [REVISION_CUADRADOS_UNO_TRES.md](REVISION_CUADRADOS_UNO_TRES.md).

## Resultados

Sea $N$ un matroide simple de rango tres. Sus puntos se parten en $Q$ y $T$, con $|Q| = n$ y $|T| = m$. Cada punto de $Q$ pesa $w$ y cada punto de $T$ pesa $a$, con $w \ge a \ge 1$. Una recta mixta corta a $Q$ y a $T$. Su tipo es $(|L \cap Q|, |L \cap T|)$. Suponemos que toda recta mixta de tres o más puntos tiene tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Llamamos $C$, $V_3$, $H$ y $V$ a la cantidad de rectas de cada tipo. Las rectas monocromas tienen cualquier tamaño.

Antecedentes. El [Teorema B](TRES_MAS_UNO.md) cubre $C = 0$. [Los cuadrados](CUATRO.md) y [el cierre impar](IMPARES.md) cubren $V_3 = 0$. Esta nota mezcla $C \ge 1$ con $V_3 \ge 1$. Es el punto 1a de la prioridad vigente.

- **Teorema I.** Vale Stanley si $V_3 \ge 1$ y $H \ge 2\lfloor n/2 \rfloor + 2(n \bmod 2)$. La forma fina pide menos: alcanza con $K \ge C$ en alguna disposición del Teorema B. $K$ cuenta los lugares de conversión de esa disposición (§2). Para $w > a$ la construcción conserva la cara heredada de [COLORES.md](COLORES.md).
- **Proposición O (obstrucción de paridad).** Sea $w > 3a$. Supongamos $H = V = 0$, $4C + 3V_3 = nm$, $n$ impar y $m \not\equiv 0 \pmod 3$. Entonces el modelo M0 no tiene solución (§3). M0 toma toda la pureza de la cuadrícula. Hace falta un recurso fuera de ella: la unidad $(n-3, 0, 0)$ de $G_Q^0$ o unidades de $G_T^0$.
- **Estrella de Möbius–Kantor.** Es un espacio lineal con $n = 5$, $m = 8$, $C = 4$ y $V_3 = 8$. No es representable sobre $\mathbb{R}$. Cae fuera del Teorema I y dentro de la Proposición O. Con la unidad de $G_Q^0$ tiene una cuadrícula válida para todo $w \ge a$ (§4). Vale Stanley para ella y para su variante con $q_1, \dots, q_4$ colineales. La variante es el plano proyectivo $\mathrm{PG}(2,3)$.
- **Lo que falta.** El caso con $K < C$ en toda disposición. La §6 aísla el lema exacto.

## 1. Marco

Usamos la cuadrícula de [TRES_MAS_UNO.md](TRES_MAS_UNO.md), §1 y §5. Ponemos $W = nw$, $A = ma$ y $M = W + A$. La columna $j$ representa un punto de $Q$ y la fila $i$ un punto de $T$. La celda $(j, i)$ tiene base $b_{j,i} = (n-1-j)w + (m-1-i)a$, rebaja $d_{j,i} \ge 0$ y altura $h_{j,i} = b_{j,i} - d_{j,i}$. El ideal es

$$G = \{(x, y, z) : jw \le x < (j+1)w,\ ia \le z < (i+1)a,\ y < h_{j,i}\} \cup (G_Q + A e_z) \cup (G_T + W e_x).$$

Aquí $G_Q$ dilata por $w$ un ideal unitario $G_Q^0$ de D′ para $Q$, y $G_T$ dilata por $a$ uno $G_T^0$ para $T$.

**Serie.** Por el Lema 1 de TRES_MAS_UNO, cada rebaja $d > 0$ resta un término que depende solo de $d$. Una recta mixta $(r, s)$ aporta las rebajas $(r-1-u)w + (s-1-v)a$, con $0 \le u < r$ y $0 \le v < s$. La serie de $G$ es exacta si las rebajas no nulas forman el multiconjunto

$$\mathcal{M} = w^{H + C}\, a^{V + C + V_3}\, (w+a)^{C}\, (2a)^{V_3}.$$

Un cuadrado aporta $\{w+a, w, a\}$. Una recta $(1,3)$ aporta $\{2a, a\}$. Una recta $(2,1)$ aporta $w$ y una $(1,2)$ aporta $a$.

**Reglas locales.** Cada celda cumple $d_{j,i} \le b_{j,i}$, es decir $h_{j,i} \ge 0$. El ideal cierra si además $d_{j,i} - d_{j+1,i} \le w$ y $d_{j,i} - d_{j,i+1} \le a$, junto con los bordes. Sea una celda con $d > 0$ y $h > 0$. Su esquina máxima tiene grado $M - 3 - d$. Necesita un sucesor: $d_{j+1,i} = d - w$ (derecha) o $d_{j,i+1} = d - a$ (abajo). En el borde el sucesor puede estar en $G_Q$ (fila $m - 1$) o en $G_T$ (columna $n - 1$). Una celda con $h = 0$ está vacía y no pide sucesor.

**Bordes.** Usamos los de TRES_MAS_UNO, §5.1:

- Fila $m - 1$: rebaja $\le w$. Una $w$ en $(n-3, m-1)$ con $w$ a su derecha es pura si y solo si $(n-3, 0, 0) \in G_Q^0$. El Lema 4 da ese ideal si $\operatorname{rk}(Q) = 3$. Llamamos a ese punto **la unidad de $G_Q^0$**.
- Columna $n - 1$: rebaja $\le a$, salvo $2a$ en las filas $3b$ con $b < c_{n-1}$. Aquí $c_{n-1}$ cuenta las ternas de la última columna. El Lema 3 da $G_T^0$ que evita $(0, m-3-3b, 3b)$ si $c_{n-1} \le \min(L_3(T), \lfloor m/3 \rfloor)$. El Lema 3 pide $m \ge 4$ y $\operatorname{rk}(T) = 3$.

**Validez para todo $w \ge a$.** Escribimos cada rebaja como $\alpha w + \beta a$. Una desigualdad $\alpha w + \beta a \le 0$ vale para todo $w \ge a \ge 1$ si y solo si $\alpha \le 0$ y $\alpha + \beta \le 0$. Una igualdad de pureza no universal vale para una sola razón $w/a$. Por eso la pureza para todo $w \ge a$ exige una igualdad universal: $(d, d_{\text{der}}) \in \{(w, 0), (w+a, a)\}$ o $(d, d_{\text{abajo}}) \in \{(a, 0), (2a, a), (w+a, w)\}$.

## 2. Teorema I

**Disposiciones del Teorema B.** Sea $p = \lfloor n/2 \rfloor$. Las ramas B1 a B4 de TRES_MAS_UNO, §5.3, reparten las horizontales entre los $p$ pares de columnas. Dan $r = (r_0, \dots, r_{p-1})$ y $ew \in \{0, 1\}$. Esas ramas dejan libre el reparto de los bloques de tres filas entre los pares. Llamamos **disposición** a cada resultado que construye la prueba del Teorema B.

**Teorema I (forma fina).** Supongamos $V_3 \ge 1$. Sea $(r, ew)$ una disposición del Teorema B para $(n, m, H + 2C, V_3, V)$. Sea $e_k = 1$ si $ew = 1$ y $k = p - 1$; si no, $e_k = 0$. Sea

$$K = \sum_{k \,:\, r_k \ge 1} \left\lfloor \frac{\max(0,\ r_k - 1 - e_k)}{2} \right\rfloor .$$

Si $K \ge C$, el vector $h$ del dual de la expansión ponderada de $N$ es una $O$-sucesión pura.

**$K$ depende del reparto.** Primer ejemplo: $n = 4$, $m = 7$, $H = 2$, $C = 3$, $V_3 = 1$. El reparto voraz da $r = (7, 1)$ y $K = 3 = C$. El reparto parejo da $r = (4, 4)$ y $K = 2 < C$. Segundo ejemplo: $n = 4$, $m = 8$, $H = 2$, $C = 4$, $V_3 = 1$. El voraz da $r = (8, 2)$ y $K = 3 < C$. El parejo da $r = (5, 5)$ y $K = 4 = C$. Ambos vectores pasan el modelo por punto de §5 con $0 \le V \le 4$. Ningún reparto domina al otro.

**Corolario.** Si $V_3 \ge 1$ y $H \ge 2\lfloor n/2 \rfloor + 2(n \bmod 2)$, vale Stanley. Para $n \le 3$ la hipótesis es vacía, pues $H + C \le \binom{n}{2}$.

*Prueba del corolario.* Si $C = 0$ vale el Teorema B. Sea $C \ge 1$ y sea $(r, ew)$ cualquier disposición. El Teorema B cumple $\sum_k r_k = H + 2C - ew$. Sea $s \le p$ la cantidad de pares con $r_k \ge 1$. Si $ew = 1$, vale $r_{p-1} \ge 1$ y $n$ es impar. Para todo entero $x$ vale $\lfloor \max(0, x)/2 \rfloor \ge (x-1)/2$. Entonces

$$K \ge \sum_{r_k \ge 1} \frac{r_k - 2 - e_k}{2} = \frac{H + 2C - 2ew - 2s}{2} \ge C + \frac{H - 2p - 2(n \bmod 2)}{2} \ge C. \qquad \square$$

**Observación.** Si $K \ge C \ge 1$, entonces $H \ge 1$. En efecto, $K \le (H + 2C - ew - s)/2$. Luego $K \ge C$ da $H \ge s + ew \ge 1$. La rama B5 da $r_k \le 1$ y $K = 0$. Por eso el Teorema I nunca la usa.

### 2.1. Hipótesis del Teorema B con $H' = H + 2C$

La prueba del Teorema B (§5.3 de TRES_MAS_UNO) usa solo cinco hechos. Los verificamos con $H'$ en lugar de $H$.

1. $3V_3 + 2H' + 2V \le nm$. Cada recta mixta usa pares $(q, t)$ propios. Un cuadrado usa cuatro, una $(1,3)$ usa tres y las demás usan dos.
2. $H' \le m \lfloor n/2 \rfloor$. Sea $t \in T$. Sus rectas $(2,1)$ y $(2,2)$ son disjuntas fuera de $t$. Cada una toma dos puntos de $Q$. Sean $h_t$ y $k_t$ sus cantidades. Luego $h_t + k_t \le \lfloor n/2 \rfloor$. La suma sobre $t$ da $H + 2C$.
3. $V_3 \le n \lfloor m/3 \rfloor$ y $V_3 \le L_3(T)$. No cambian.
4. $V \le \Phi(m, n, V_3)$. Sea $q \in Q$. Sus rectas $(1,3)$, $(1,2)$ y $(2,2)$ son disjuntas en $T$. Sean $x_q$, $v_q$ y $k_q$ sus cantidades. Luego $3x_q + 2v_q + 2k_q \le m$. En particular $3x_q + 2v_q \le m$, y vale la cota (4) de TRES_MAS_UNO. De ahí sale (12) con $\Delta' = nm - 2H' - 3V_3 - 2V$.
5. Rango. Supongamos $\operatorname{rk}(T) < 3$. Entonces $T$ está en una recta. La recta $(1,3)$ contiene dos puntos de $T$, luego es esa recta. Un cuadrado también contiene dos puntos de $T$, luego también es esa recta. Pero la recta $(1,3)$ tiene un punto de $Q$ y el cuadrado tiene dos. Es imposible. Luego $\operatorname{rk}(T) = 3$ y $m \ge 4$, como pide el Lema 3. Si $n = 2$, vale $H + C \le 1$; con $C \ge 1$ queda $H = 0$, y la Observación da $K < C$. Así $K \ge C \ge 1$ implica $n \ge 3$. Supongamos $Q$ colineal. Un cuadrado contiene dos puntos de $Q$, luego es la recta de $Q$. Tendría $n \ge 3$ puntos de $Q$. Es imposible. Luego $\operatorname{rk}(Q) = 3$.

Por lo tanto el Teorema B da $r$, $ew$, $c$ y $v$. Su cuadrícula $d^B$ pone $w$ en $(2k, i)$ para $i \ge l_k := m - r_k$. Pone $0$ en $(2k+1, i)$ para esas filas, salvo $d^B_{n-2, m-1} = w$ si $ew = 1$. Arriba pone ternas $(2a, a, 0)^{\mathsf T}$ y pares $(a, 0)^{\mathsf T}$. Cierra y es pura para todo $w \ge a$, con los bordes de §1.

### 2.2. Conversión

En el par $k$ con $r_k \ge 1$ elegimos filas $(i, i+1)$ con $l_k + 1 \le i$ e $i + 1 \le m - 1 - e_k$. Tomamos $i = l_k + 1, l_k + 3, \dots$. Convertimos cada par de filas elegido:

$$\begin{pmatrix} d_{2k,i} & d_{2k+1,i} \\ d_{2k,i+1} & d_{2k+1,i+1} \end{pmatrix} = \begin{pmatrix} w & 0 \\ w & 0 \end{pmatrix} \longmapsto \begin{pmatrix} w+a & a \\ w & 0 \end{pmatrix}.$$

El par $k$ admite $\lfloor \max(0, r_k - 1 - e_k)/2 \rfloor$ conversiones. Hacemos $C \le K$ en total. Cada conversión cambia $\{w, w\}$ por $\{w+a, w, a\}$. El resultado tiene $w^{H' - C} = w^{H + C}$, $(w+a)^C$, $a^{V + V_3 + C}$ y $(2a)^{V_3}$. Es $\mathcal{M}$.

La fila $l_k$ no se convierte. Su $0$ en la columna $2k+1$ puede cerrar un bloque vertical de esa columna. Es el $+1$ de la altura efectiva del Teorema B. Si $e_k = 1$, la fila $m - 1$ tampoco se convierte. Allí $d_{n-2, m-1} = w$.

### 2.3. Reglas locales después de la conversión

Sea un bloque convertido en las filas $(i, i+1)$ del par $k$. Cambian dos celdas: $(2k, i)$ pasa a $w + a$ y $(2k+1, i)$ pasa a $a$. Revisamos toda regla que las toca.

- Base: $w + a \le b_{2k,i}$, pues $2k \le n - 2$ e $i \le m - 2$. También $a \le b_{2k+1,i}$.
- Dentro del bloque: $(w+a) - a = w \le w$, $w - 0 \le w$, $(w+a) - w = a \le a$ y $a - 0 \le a$.
- Arriba: la fila $i - 1$ tiene $w$ en la columna $2k$. Es la fila $l_k$ o el pie de un bloque anterior. Vale $w - (w+a) \le a$. La columna $2k+1$ tiene $0$ en la fila $i - 1$. Vale $0 - a \le a$.
- Abajo: la fila $i + 2$ tiene $w$ o $w + a$ en la columna $2k$. Vale $w - w \le a$ y $w - (w+a) \le a$. En la columna $2k+1$ hay $0$, $a$ o la $w$ de $ew$. Vale $0 - d \le a$.
- Izquierda: la columna $2k - 1$ no cambia. Sus filas $i, i+1$ caen en el tramo horizontal del par $k - 1$, pues $l_{k-1} \le l_k$. Allí solo hay $0$ o la $a$ de un bloque. Ninguna depende de la columna $2k$ para su pureza. La diferencia $d_{2k-1,i} - d_{2k,i}$ solo baja.
- Derecha: $a - d_{2k+2, i} \le a \le w$. Si $2k + 1 = n - 1$, la rebaja $a$ respeta el borde de $G_T$.
- Pureza: $(2k, i) = w + a$ tiene $w$ abajo. $(2k, i+1) = w$ conserva el $0$ a su derecha. $(2k+1, i) = a$ tiene $0$ abajo. Las tres sirven también si la celda queda vacía.
- Fila $m - 1$: nunca cambia, pues $i \le m - 2$. La unidad de $G_Q^0$ sigue sirviendo a $(n-3, m-1)$ si $ew = 1$.
- Saltos: las rebajas $2a$ del par $k$ están en filas menores que $l_k$. La conversión solo sube rebajas a la derecha de otras celdas.

Todas las reglas valen para todo $w \ge a$. Las desigualdades usadas son universales en el sentido de §1.

### 2.4. Serie y cara

Las piezas $G_Q^0$ y $G_T^0$ son las del Teorema B. Tienen las series de $Q$ y de $T$. La cuadrícula tiene el multiconjunto $\mathcal{M}$. Por el Lema 1, la serie de $G$ es la de $N$. El cierre y la pureza salen de §2.3 y del Teorema B. Las rebajas solo bajan alturas de la cuadrícula. Por eso, para $w > a$, vale la cara heredada de COLORES.md, como en TRES_MAS_UNO, §5.1. $\square$

## 3. Proposición O: obstrucción de paridad

**Modelo M0.** Una sola cuadrícula como en §1, con el multiconjunto $\mathcal{M}$. Cada celda cumple $d \le b$. Valen las desigualdades de cierre y los bordes de §1. Toda celda con $d > 0$ y $h > 0$ es pura por la cuadrícula: su vecina derecha tiene $d - w$ o su vecina de abajo tiene $d - a$. Ni $G_Q$ ni $G_T$ aportan sucesores. Así M0 no usa la unidad de $G_Q^0$ ni unidades de $G_T^0$.

**Proposición O.** Sea $w > 3a$. Supongamos $H = V = 0$ y $\Delta := nm - 4C - 3V_3 = 0$. Si $n$ es impar y $m \not\equiv 0 \pmod 3$, el modelo M0 no tiene solución.

*Prueba.* Paso 1: reglas para $w > 3a$. Los valores posibles son $0$, $a$, $2a$, $w$ y $w + a$. El cierre vertical fuerza $w$ o $w + a$ debajo de $w$ y de $w + a$, pues $w - 2a > a$. Por eso la columna $n - 1$ no tiene $w$ ni $w + a$: la racha llegaría a $(n-1, m-1)$, donde $b = 0$. En una celda no vacía la pureza fuerza:

- $a$ con $0$ abajo, pues $a - w < 0$;
- $2a$ con $a$ abajo, pues $2a - w < 0$;
- $w$ con $0$ a la derecha, pues $w - a \notin \{0, a, 2a, w, w+a\}$;
- $w + a$ con $a$ a la derecha o $w$ abajo.

Las celdas vacías cumplen las mismas reglas. Una celda vacía con rebaja $d \in \{a, 2a, w, w+a\}$ tiene $b = d$. Fuera de la columna $n - 1$ vale $b \ge w$. En la columna $n - 1$ no hay $w$ ni $w + a$. Quedan cuatro casos, y en cada uno el cierre y $d \le b$ fuerzan la vecina pedida:

- $(n-1, m-2) = a$: abajo $b = 0$, luego $0$;
- $(n-1, m-3) = 2a$: abajo $b = a$ y el cierre pide $d \ge a$, luego $a$;
- $(n-2, m-1) = w$: a la derecha $b = 0$, luego $0$;
- $(n-2, m-2) = w + a$: abajo $b = w$ y el cierre pide $d \ge w$, luego $w$.

Paso 2: fila inferior. Una $a$ o una $2a$ allí no tiene sucesor. Una $w + a$ necesitaría una $a$ a su derecha, también sin sucesor. Esas celdas no están vacías, pues $b \ge w$ fuera de la columna $n - 1$ y $b = 0$ en ella. Luego la fila $m - 1$ solo tiene $0$ y $w$.

Paso 3: segmentos. Por el Paso 1, una celda $w$ o $w + a$ inicia una racha de $w$ y $w + a$ hasta la fila $m - 1$. Llamamos **segmento** a esa racha inferior de la columna. Su última celda es $w$. Esa $w$ necesita $0$ a su derecha en la fila $m - 1$. Luego la columna siguiente no tiene segmento. La columna $n - 1$ tampoco tiene segmento (Paso 1). Llamamos L a las columnas con segmento y R a la columna siguiente a cada L. Las L son no consecutivas y están en $\{0, \dots, n-2\}$. Si hay $r$ columnas L, quedan $f = n - 2r$ columnas libres. Como $n$ es impar, $f \ge 1$.

Paso 4: cuadrados apilados. Una $w + a$ no tiene $w + a$ debajo. Si la tuviera, su pureza pediría $a$ a la derecha. Esa $a$ pediría $0$ debajo. Pero la $w + a$ de abajo pide rebaja $\ge a$ a su derecha. Entonces debajo de cada $w + a$ hay una $w$. Hay $C$ celdas $w$ y $C$ celdas $w + a$. Luego cada $w$ está debajo de una $w + a$. Cada segmento es una pila de $s_j$ cuadrados $[w+a;\ w]$. En la columna R, la fila de cada $w$ tiene $0$. La fila de cada $w + a$ tiene rebaja $\ge a$ por el cierre horizontal. El cierre vertical con el $0$ de abajo da rebaja $\le a$. Por eso es exactamente $a$.

Paso 5: bloques. Las celdas $0$ son $nm - 3C - 2V_3$. Las celdas $a$ son $C + V_3$. La diferencia es $\Delta = 0$. Cada $a$ tiene un $0$ propio debajo. Entonces cada $0$ está debajo de una $a$. Leamos una columna de arriba abajo, fuera de su segmento. Cada $2a$ sigue con $a$, cada $a$ sigue con $0$ y cada $0$ sigue a una $a$. La celda sobre un segmento es $0$. Luego la parte libre se parte en bloques $T = [2a; a; 0]$ y $P = [a; 0]$. Sean $T_j$ y $P_j$ sus cantidades en la columna $j$. Vale $\sum T_j = V_3$ y $\sum P_j = (C + V_3) - V_3 = C$.

Paso 6: congruencias. Una columna sin segmento cumple $3T_j + 2P_j = m$. Luego $P_j \equiv 2m \pmod 3$. Una columna L con $s$ cuadrados cumple $3T_j + 2P_j = m - 2s$. Luego $P_j \equiv 2m - s \pmod 3$. Como $m \not\equiv 0$, cada columna libre tiene $P_j \ge 1$.

Paso 7: cada par aporta al menos $s$. En la columna R de una L con $s$ cuadrados, las $2s$ filas inferiores son $s$ copias de $[a; 0]$. Solo la $a$ superior puede ser el centro de un bloque $T$: el **colgante**, con una $2a$ justo arriba. Luego $P_R \ge s - 1$. Supongamos $P_L + P_R \le s - 1$. Entonces $P_L = 0$ y $P_R = s - 1$. El Paso 6 da $s \equiv 2m$ y $s - 1 \equiv 2m \pmod 3$. Es imposible. Luego $P_L + P_R \ge s$.

Paso 8: suma. Vale $C = \sum_j P_j \ge \sum_{\text{pares}} s + f \ge C + 1$. Es una contradicción. $\square$

La prueba no usa $C \ge 1$.

**Observaciones.**

1. La cota $w > 3a$ es justa para el ejemplo de §4. Con z3 la estrella de Möbius–Kantor tiene solución de M0 para $w/a \in \{1, 3/2, 2, 5/2, 3\}$. Esas cuadrículas respetan el borde del Lema 3. No la tiene para $w/a \in \{7/2, 4, 5\}$, como predice la proposición. La revisión confirmó también $13/4$ y $9/2$. Con $w \le 3a$ una $w$ puede estar sobre una $2a$, y los segmentos no llegan al pie.
2. En particular, el modelo M0 no tiene patrón válido para todo $w \ge a$. M0 excluye la unidad de $G_Q^0$ y las unidades de $G_T^0$.
3. La unidad de $G_Q^0$ rompe M0 en una sola celda: $(n-3, m-1)$ puede tener $w$ a su derecha. Así la columna $n - 2$ puede llevar un segmento. Llamamos **es** a ese recurso: un cuadrado en la columna $n - 3$ encadenado con otro en la columna $n - 2$. Es la versión con cuadrados del $ew$ del Teorema B.
4. Las unidades $(0, m-3-i, i)$ de $G_T^0$, como en [IMPARES.md](IMPARES.md), también rompen M0. Con ellas la estrella tiene un patrón uniforme sin la unidad de $G_Q^0$ (§5).

## 4. La estrella de Möbius–Kantor

**Espacio lineal.** Sea $T = \mathbb{Z}_8$ con las ocho ternas $\{i, i+1, i+3\}$. Cubren los pares de diferencia $1$, $2$ y $3$. Quedan libres los cuatro pares $\{b, b+4\}$. Sea $Q = \{q_0, \dots, q_4\}$. Para $h = 1, \dots, 4$ y $b = h - 1$ tomamos el cuadrado $\{q_0, q_h, b, b+4\}$. La hoja $q_h$ toma las ternas con $i = b + 2$ e $i = b + 6$. Son disjuntas y cubren $T \setminus \{b, b+4\}$. Cada terna se usa una vez. Todo par $(q, t)$ queda en una sola recta. Resulta $C = 4$, $V_3 = 8$ y $H = V = 0$. La variante agrega la recta $\{q_1, q_2, q_3, q_4\}$. Ambas cumplen $\Delta = 40 - 16 - 24 = 0$, $n$ impar y $m \equiv 2 \pmod 3$.

**Representación.** Las ternas de $T$ forman la configuración de Möbius–Kantor. Esa configuración no se realiza sobre $\mathbb{R}$. Por eso ninguna de las dos estrellas es representable sobre $\mathbb{R}$. La variante tiene 13 puntos y 13 rectas de cuatro puntos, y cada par de puntos está en una sola recta. Es el plano proyectivo de orden 3, $\mathrm{PG}(2,3)$.

**Cuadrícula con es.** Filas $i = 0, \dots, 7$ y columnas $j = 0, \dots, 4$:

| $i$ | $j=0$ | $j=1$ | $j=2$ | $j=3$ | $j=4$ |
|---|---|---|---|---|---|
| 0 | $2a$ | $a$ | $a$ | $2a$ | $2a$ |
| 1 | $a$ | $0$ | $0$ | $a$ | $a$ |
| 2 | $0$ | $2a$ | $a$ | $0$ | $0$ |
| 3 | $2a$ | $a$ | $0$ | $2a$ | $2a$ |
| 4 | $a$ | $0$ | $w+a$ | $a$ | $a$ |
| 5 | $0$ | $2a$ | $w$ | $0$ | $0$ |
| 6 | $w+a$ | $a$ | $w+a$ | $w+a$ | $a$ |
| 7 | $w$ | $0$ | $w$ | $w$ | $0$ |

Hay cuatro $w + a$, cuatro $w$, doce $a$ y ocho $2a$. Es $\mathcal{M}$.

**Lectura.** La columna 0 tiene un cuadrado al pie. Su R es la columna 1, con un colgante en la fila 5. La columna 2 ($= n - 3$) tiene dos cuadrados. El superior usa como mitad R el centro de la terna de la columna 3 en las filas 3 a 5: otro colgante. El inferior se encadena con el cuadrado de la columna 3 en las filas 6 y 7. La $w$ de $(2, 7)$ tiene $w$ a su derecha y usa la unidad $(2, 0, 0) \in G_Q^0$. La columna 4 sirve de R a la columna 3. Lleva $2a$ solo en las filas 0 y 3.

**Validez para todo $w \ge a$.** Revisamos cada regla con las formas de §1.

- Pureza: cada $2a$ tiene $a$ abajo. Cada $a$ tiene $0$ abajo. Cada $w + a$ tiene $w$ abajo. Las $w$ de $(0,7)$, $(2,5)$ y $(3,7)$ tienen $0$ a la derecha. La $w$ de $(2,7)$ usa la unidad.
- Cierre horizontal: nunca hay $2a$ ni $w + a$ frente a $0$. La fila 5 tiene $2a$ frente a $w$: $2a - w \le w$. La fila 6 tiene $w + a$ frente a $a$: diferencia $w$.
- Cierre vertical: debajo de cada $w$ hay $w + a$ o nada. Debajo de cada $w + a$ hay $w$. Debajo de cada $2a$ hay $a$.
- Bordes: la fila 7 tiene solo $0$ y $w$. La columna 4 tiene rebaja $\le a$, salvo $2a$ en las filas 0 y 3.

El Lema 3 da $G_T^0$ con $c_{n-1} = 2$, pues $2 \le \min(L_3(T), \lfloor 8/3 \rfloor)$. En la estrella simple $Q$ no tiene tres puntos colineales. Entonces todo $G_Q^0$ contiene $(2, 0, 0)$. La variante tiene $\operatorname{rk}(Q) = 3$, y el Lema 4 da $G_Q^0$ con $(2, 0, 0)$. Luego vale Stanley para ambas estrellas y todo $w \ge a$. $\square$

El programa comprueba las reglas con formas lineales. También comprueba que el patrón falla sin la unidad. Construye los ideales 3D para $(w, a) \in \{(1,1), (2,1), (3,2), (5,2), (7,2)\}$.

## 5. Evidencia computacional

[control_cuadrados_uno_tres.py](control_cuadrados_uno_tres.py) construye ideales 3D completos. Verifica cierre por divisores, pureza en grado $M - 3$, serie de Hilbert exacta por incidencias reales y la cara de COLORES.md. Usa espacios lineales concretos:

- las dos estrellas de §4;
- un caso con $ew = 1$: $n = 5$, $m = 8$, $H = 6$, $C = 1$, $V_3 = 8$, armado sobre las ternas de Möbius–Kantor;
- espacios al azar de dos generadores. Uno agrega rectas mixtas sin repetir pares. Otro asigna ternas de Fano, Möbius–Kantor, $\mathrm{AG}(2,3)$, Desargues, $\mathrm{STS}(13)$ o empaquetamientos voraces.

Cada caso del Teorema I se prueba con $(w, a) \in \{(1,1), (2,1), (3,2), (5,2), (7,2)\}$. El último par cumple $w > 3a$.

Resultado con 600 configuraciones del Teorema I: 3.015 ideales 3D completos y 28.361.222 monomios, sin fallas. Se usaron las ramas B1, B2, B3 y B4 del Teorema B, con y sin el respaldo ordenado, y $ew = 1$. De las 600 configuraciones, 370 cumplen además la hipótesis del corolario. El programa usa el reparto voraz: llena los pares en orden con bloques de tres filas, hasta $m$ por par.

**Modelo por punto.** Acota los vectores $(n, m, H, C, V, V_3)$ sin construir un espacio lineal. Pide:

- $H + C \le \binom{n}{2}$, $C + V + 3V_3 \le \binom{m}{2}$, $2H + 4C + 2V + 3V_3 \le nm$, y que $V_3$ no supere el máximo de ternas disjuntas en aristas de $K_m$;
- para cada $q \in Q$, enteros $h_q, k_q, v_q, x_q \ge 0$ con $h_q + 2k_q + 2v_q + 3x_q \le m$, $k_q \le C$, $h_q \le H$ y $h_q + k_q \le n - 1$; sus sumas valen $2H$, $2C$, $V$ y $V_3$;
- para cada $t \in T$, enteros $h_t, k_t, v_t, x_t \ge 0$ con $2h_t + 2k_t + v_t + x_t \le n$ y $v_t + k_t + 2x_t \le m - 1$; sus sumas valen $H$, $2C$, $2V$ y $3V_3$.

z3 decide la existencia de esos enteros. El código está en [busquedas_cuadrados/barrido.py](busquedas_cuadrados/barrido.py).

**Barridos de factibilidad (evidencia, no prueba).** Para cada vector factible con $C \ge 1$, $V_3 \ge 1$ y holgura $\Delta \le 1$, z3 buscó una cuadrícula de un peso. El modelo de búsqueda es el del lema de §6. Primero buscó sin unidad y después con la unidad de $G_Q^0$. Ningún vector del rango tiene $C > \lfloor n/2 \rfloor \lfloor m/2 \rfloor$, así que no hizo falta ninguna unidad de $G_T^0$. El programa es [busquedas_cuadrados/clasifica.py](busquedas_cuadrados/clasifica.py).

- Rango completo: $2 \le n \le 6$ con $3 \le m \le 10$, y $n = 7$ con $m \le 9$. Son 6.518 vectores.
- Con $w/a = 7/2$, todos tienen cuadrícula. En 70 no apareció cuadrícula sin unidad en 60 s. Los 70 tienen $n$ impar. Con la unidad, z3 la encontró en los 70.
- Con $w/a = 3/2$, todos tienen cuadrícula. Cuatro usaron la unidad dentro de los 60 s. Dos de ellos ($n = 6$) salen sin unidad con 600 s.
- Extensión cortada por tiempo. Con $w/a = 3/2$ se completaron $n = 7$ con $m = 10$ (1.593 vectores) y $n = 8$ con $m \le 9$ (2.694 vectores). Tres usaron la unidad. Otros tres, con $n = 7$ y $m = 10$, quedaron sin decidir: z3 agotó 60 s sin unidad y 90 s con ella. Los demás tienen cuadrícula sin unidad.
- Con $w/a = 7/2$, el tramo $n = 7$, $m = 10$ quedó a medio recorrer: 23 vectores usaron la unidad y 7 quedaron sin decidir. Con $w/a = 3/2$, el tramo $n = 8$, $m = 10$ quedó a medio recorrer: 10 usaron la unidad y 12 quedaron sin decidir. Los vectores sin decidir no cuentan como evidencia.

Estos barridos usan un solo peso por vez. No prueban validez uniforme.

**Alcance del Teorema I.** En el rango ($3 \le n \le 8$, $3 \le m \le 10$, holgura $\le 1$) hay 13.177 vectores factibles. La forma fina con el reparto voraz cubre 9.746, el 74 %. El corolario cubre 6.332. Otros repartos cubren vectores adicionales (§2). El resto depende del lema de §6. Lo cuenta [busquedas_cuadrados/alcance_I.py](busquedas_cuadrados/alcance_I.py).

El modelo por punto admite vectores sin espacio lineal. Ejemplo: $n = 3$, $m = 7$, $C = 3$, $V_3 = 3$. Las cuentas por punto cierran. Pero los tres cuadrados usan pares de $T$ disjuntos, y la terna de $q_0$ contiene el par de $T$ del cuadrado $\{q_1, q_2\}$. Ese par quedaría en dos rectas.

**Unidades de $G_T$.** Quitamos la unidad de $G_Q^0$ y permitimos las unidades $(0, m-3-i, i)$ de $G_T^0$. Entonces z3 encuentra cuadrículas para la estrella con $w/a = 7/2$ y $w/a = 4$ ([mk_unidadesT.py](busquedas_cuadrados/mk_unidadesT.py)). La revisión independiente halló además un patrón válido para todo $w \ge a$. Usa unidades de $G_T$ en las filas 1, 2, 4 y 5 de la última columna. La revisión construyó con z3 un $G_T^0$ puro con la serie de $T$. Contiene $(0,4,1)$, $(0,3,2)$, $(0,1,4)$ y $(0,0,5)$, y evita $(0,5,0)$ y $(0,2,3)$. Con él pasaron 14 ideales 3D: siete pesos por cada estrella. Ese $G_T^0$ no sale de D′, y nadie verificó su cara de COLORES.md. Así las unidades de $G_T$ son un recurso alternativo, todavía sin lema general.

## 6. Lo que falta: el lema exacto

El Teorema I falla cuando $H$ es chico frente a $C$. La conversión necesita una horizontal superior por par activo. La Proposición O muestra que el modelo M0 no alcanza. La estrella muestra el recurso que falta: colgantes y es.

**Lema de reequilibrio (abierto).** Sea $N$ como en el marco, con $V_3 \ge 1$, $C \ge 1$ y $K < C$ en toda disposición. Sean $w \ge a \ge 1$. Entonces existe una cuadrícula con el multiconjunto $\mathcal{M}$ tal que:

1. cumple $d \le b$, el cierre y los bordes de §1 para esos pesos;
2. toda celda con $d > 0$ y $h > 0$ tiene su sucesor en la cuadrícula, salvo $(n-3, m-1)$, que puede usar la unidad de $G_Q^0$;
3. su columna $n - 1$ tiene rebaja $\le a$, salvo $2a$ en filas $3b$ con $b < \min(V_3, \lfloor m/3 \rfloor)$;
4. su fila $m - 1$ tiene rebaja $\le w$.

El punto 2 prohíbe sucesores en $G_T$. Con el lema, los Lemas 1, 3 y 4 cierran el caso 1a como en §2.4. Una versión uniforme en $w \ge a$ sería más fuerte; la estrella la cumple. Una versión con unidades de $G_T$ pediría un lema nuevo sobre $G_T^0$. Los barridos de §5 apoyan el lema peso por peso en su rango.

**Estructura conocida.** Para $w > 3a$ la prueba de la Proposición O fija la forma de toda solución de M0. Cada columna L tiene al pie una pila de cuadrados $S = [w+a;\ w]$ y horizontales $[w]$. Su columna R tiene $[a; 0]$ frente a cada $S$ y $0$ frente a cada $[w]$. Una horizontal superior regala el $+1$ del Teorema B. Un cuadrado superior admite un colgante. El colgante cambia un bloque $P$ de la columna R por el centro de una terna. Las partes libres se parten en ternas, pares y holgura.

**Dificultad.** Las ternas imponen congruencias módulo 3. Los pares y los cuadrados imponen congruencias módulo 2. El Teorema B resuelve la mezcla con el $+1$ de cada horizontal superior. Sin horizontales hay que repartir colgantes y es. Falta una regla de reparto que funcione para todo $(n, m, H, C, V, V_3)$ realizable.

## 7. Intentos fallidos

1. **Convertir también la horizontal superior.** Rompe el $+1$: la columna R pierde el $0$ que cierra su bloque más bajo. El Teorema B cuenta con ese $0$.
2. **Promediar por franjas.** Emparejar dos columnas y promediar sus segmentos, por ejemplo $(0, 6) \to (3, 3)$, deja alturas libres impares. Si el contenido son solo bloques de dos celdas, se pierde un lugar por columna.
3. **Búsqueda uniforme en M0.** Para la estrella da insatisfacible. Esto motivó la Proposición O.
4. **Cuadrícula de un peso como prueba general.** Una solución para $w/a = 7/2$ falló con $w < 2a$: tenía $2a$ frente a $0$. Por eso las búsquedas de patrones exigen dos razones a la vez.

## 8. Reproducción

Ejecutá desde esta carpeta:

```
python3 control_cuadrados_uno_tres.py 5400 600
```

El primer argumento es el tope de segundos. El segundo es la cantidad de configuraciones distintas del Teorema I. El programa usa un núcleo y tarda menos de un minuto. Importa las piezas de [control_tres_mas_uno.py](control_tres_mas_uno.py).

Los barridos están en [busquedas_cuadrados/](busquedas_cuadrados/). Necesitan z3. Ejecutá desde esa carpeta:

```
python3 clasifica.py 7 2 8 10 1 14000 2
python3 clasifica.py 3 2 8 10 1 14000 2
python3 cuenta_barrido.py
python3 alcance_I.py
```

Los argumentos de `clasifica.py` son $w$, $a$, $n$ máximo, $m$ máximo, holgura máxima, tope en segundos y $n$ mínimo. Solo imprime los vectores que usan la unidad o quedan sin decidir. El tope de 14.000 s corta ambas corridas dentro de la extensión. `cuenta_barrido.py` da la cantidad de vectores por tablero.
