# Inducción multicolor universal con invariante de proyección

8 de diciembre de 2026. Antigravity, a pedido de Alan Daitch. Ningún humano revisó este texto.

Corrección de Codex del 13 de diciembre de 2026. La primera cuadrícula partida empieza en $A_2$. Ver la [revisión del invariante](REVISION_REDUCCION_PESOS.md). Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ un matroide simple de rango tres con clases de pesos enteros positivos distintos $b_1 < b_2 < \cdots < b_r$ (colores $Q_1, \dots, Q_r$). Llamamos $T_k = \bigcup_{i=1}^k Q_i$ a la unión de los primeros $k$ colores, de masa $D_k = \sum_{p \in T_k} a_p$.

**Definición (Invariante universal $I(D, b)$).** Decimos que un ideal de orden puro $G \subset \mathbb{N}^3$ de grado $D - 3$ satisface $I(D, b)$ si para todo $(x, y, z) \in G$ vale
$$y + z \le D - b - 1.\tag{1}$$

**Teorema (Paso inductivo universal).** Supongamos que $T = T_{k-1}$ tiene masa $D$, pesos $\le b_{\max} = b_{k-1}$ y un ideal puro $G_T$ que realiza el vector $h$ de $(N|_T)^*$ y satisface $I(D, b_{\max})$ (o $G_T = \emptyset$ si $\operatorname{rk}(T) < 3$). Sea $Q = Q_k$ el nuevo color de $n$ puntos de peso $A > b_{\max}$ (sin restricción de divisibilidad ni separación). Supongamos que $Q$ admite una partición $Q = Q^{(1)} \sqcup Q^{(2)}$ tal que:

1. toda recta mixta que toca $Q$ y $T$ en $\ge 3$ puntos pertenece a uno de tres tipos:
   - $(1, r)$ con $r \ge 2$ y su punto de $Q$ en $Q^{(1)}$ (rayos sobre $T$), donde todo rayo $B \subset T$ tiene masa $a(B) \le A + 1$;
   - $(2, 1)$ con ambos puntos de $Q$ en $Q^{(2)}$;
   - $(2, 2)$ con ambos puntos de $Q$ en $Q^{(2)}$ y su par de $T$ de masa $\le A + 1$;
2. escribiendo $p_2 = \lfloor |Q^{(2)}|/2 \rfloor$, $c(t)$ para el número de rectas $(2, 2)$ por $t \in T$ y $h(t)$ para el número de rectas $(2, 1)$ por $t \in T$:
   - para todo $t \in T$, $c(t) + h(t) \le p_2$;
   - el grafo simple $G_T^{\text{sq}}$ de pares $(2, 2)$ sobre $T$ admite una coloración propia de aristas con a lo sumo $p_2$ colores (automático por el Teorema de Vizing siempre que $\Delta(G_T^{\text{sq}}) \le p_2 - 1$, o en grafos bipartitos/clase $1$ con $\Delta = p_2$);
3. (condición de borde en $x = W - 1$) o bien $|Q^{(2)}|$ es impar, o bien el número cromático de aristas de $G_T^{\text{sq}}$ es $< p_2$, o bien $G_T^{\text{sq}}$ admite una $p_2$-coloración donde algún matching tiene todas sus aristas de masa $\le b_{\max}$, o bien existe un punto $q^* \in Q^{(1)}$ cuyos rayos tienen todos masa $\le b_{\max}$.

Entonces el ideal construido $G$ realiza el vector $h$ de $(N|_{T \cup Q})^*$, es puro de grado $W + D - 3$ (o $G = \emptyset$ si $\operatorname{rk}(T \cup Q) < 3$, caso en que además $N|_{T \cup Q}$ es colineal y las hipótesis 1 y 3 sólo admiten $|T| = 1, |Q| \in \{1, 2\}$) y satisface $I(W + D, A)$.

**Corolario (Bases admisibles).** Toda base siguiente satisface $I(D, b_{\max})$ y puede iniciarse con este teorema para agregar un número arbitrario de colores superiores:
- un solo color ($Q_1$ de peso $b_1$),
- dos colores ($w \ge a$, $b_{\max} = w$) con [ternas mixtas](RESULTADO.md), [cuadrados](CUATRO.md), [cierre impar](IMPARES.md), o [tres más uno](TRES_MAS_UNO.md) (tanto el Teorema A como el Teorema B),
- tres colores ($w_1 \ge w_2 \ge w_3$, $b_{\max} = w_1$) sin rectas arcoíris del [cubo de tres pesos](CUBO_TRES_PESOS.md) (incluida la extensión $(1,3)$).

En particular, se eliminan de [COLORES.md](COLORES.md) los requisitos de colores cerrados y de que toda recta mixta superior sea de tipo $(1, 2)$ con pesos consecutivos (y tampoco se requiere $a \mid b$ como en [ESCALONES.md](ESCALONES.md)): aquí se admiten simultáneamente rayos arcoíris $(1, r)$ de longitud arbitraria y rectas arcoíris $(2, 1)$ y $(2, 2)$ de pesos $(A, A, b_u, b_v)$ con $b_u + b_v \le A + 1$ (la única condición sobre los pesos es $a(B) \le A + 1$ en cada rayo o par mixto).

---

## 2. Verificación del invariante $I(D, b_{\max})$ en todas las bases

1. **Un color** ($n_1$ puntos de peso $b_1$, $D = n_1 b_1$, $b_{\max} = b_1$): si $\operatorname{rk} < 3$, $G = \emptyset$. Si $\operatorname{rk} = 3$, $G$ es la dilatación por $b_1$ de un ideal unitario de D′ de grado $\le n_1 - 3$. Todo $(x, y, z) \in G$ proviene de $(x_0, y_0, z_0)$ con $y_0 + z_0 \le n_1 - 3$, luego
   $$y + z \le (y_0 + z_0 + 2)b_1 - 2 \le (n_1 - 1)b_1 - 2 < D - b_1 - 1.$$
2. **Dos colores** ($w \ge a \ge 1$, $D = n w + m a$, $b_{\max} = w$):
   - en la cuadrícula única, para $z \in [ia, (i+1)a)$ la altura sin rebajas es $(n - 1)w + (m - 1 - i)a$, dando $y + z \le (n - 1)w + ma - 2 = D - w - 2 < D - w - 1$, y en la pieza exterior de $Q$ es $G_Q + ma e_z$ con $y_0 + z_0 \le n - 3$, lo que da $y + z \le ma + (n - 1)w - 2 = D - w - 2$;
   - en la cuadrícula de eje partido $\Gamma(m_1, m_2)$ ([TRES_MAS_UNO.md](TRES_MAS_UNO.md)), en la Cuadrícula 1 ($z \in [ia, (i+1)a)$ con $i < m_1$) la altura sin rebajas es $(n - 1)w + A_2 + (m_1 - 1 - i)a$ dando $y + z \le (n - 1)w + A_1 + A_2 - 2 = D - w - 2$, en la Cuadrícula 2 ($y \in [ka, (k+1)a)$ con $k < m_2$) la altura sin rebajas es $A_1 + (n - 1)w + (m_2 - 1 - k)a$ dando $y + z \le A_2 + A_1 + (n - 1)w - 2 = D - w - 2$, y en la pieza exterior $G_Q + A_2 e_y + A_1 e_z$ se obtiene $y + z \le A_2 + A_1 + (n - 1)w - 2 = D - w - 2$;
   - en ambos casos, en $G_T + nw e_x$ vale $y_0 + z_0 \le m - 3$, lo que da $y + z \le (m - 1)a - 2 \le D - w - 1$.
3. **Tres colores sin rectas arcoíris** ($w_1 \ge w_2 \ge w_3 \ge 1$, $D = W_1 + W_2 + W_3$, $b_{\max} = w_1$):
   - en la caja central, $y + z \le W_2 + W_3 - 2 \le D - w_1 - 2$;
   - en la Cuadrícula 12 ($x \in [j w_1, (j+1)w_1), y \in [i w_2, (i+1)w_2)$), $y + z \le (i+1)w_2 - 1 + W_3 + (n_1 - 1 - j)w_1 + (n_2 - 1 - i)w_2 - 1 \le W_3 + (n_1 - 1)w_1 + W_2 - 2 = D - w_1 - 2$;
   - análogamente en la Cuadrícula 13 ($y + z \le W_2 + (n_1 - 1)w_1 + W_3 - 2 = D - w_1 - 2$) y en la Cuadrícula 23 ($y + z \le W_2 + W_3 - 2 \le D - w_1 - 2$);
   - en las piezas exteriores $G_\alpha + W_\beta e_\beta + W_\gamma e_\gamma$: para $\alpha = 1$, $y + z \le W_2 + W_3 + (n_1 - 1)w_1 - 2 = D - w_1 - 2$; para $\alpha \in \{2, 3\}$ (con $\{\alpha, \gamma\} = \{2, 3\}$), $y + z \le (n_\alpha - 1)w_\alpha + W_\gamma - 2 < W_2 + W_3 - 2 \le D - w_1 - 2$.

---

## 3. Construcción del paso inductivo

Ordenamos las $n$ columnas $j = 0, \dots, n - 1$ de $Q$ ($x \in [jA, (j+1)A)$) así:

1. **Coloración de $G_T^{\text{sq}}$ y asignación de $(2,1)$:** elegimos una coloración propia de aristas de $G_T^{\text{sq}}$ que satisfaga la hipótesis 3: si $\chi'(G_T^{\text{sq}}) < p_2$, usamos $< p_2$ matchings y completamos con matchings vacíos hasta $p_2$; en otro caso, si no hay $q^* \in Q^{(1)}$ con rayos $\le b_{\max}$ y $|Q^{(2)}|$ es par, usamos la $p_2$-coloración que posee un matching con todas sus aristas de masa $\le b_{\max}$. Obtenemos así $M_0, \dots, M_{p_2-1}$. Como $c(t) + h(t) \le p_2$, para cada $t \in T$ elegimos $h(t)$ índices $k \in \{0, \dots, p_2 - 1\}$ donde $t$ no incide en $M_k$ y colocamos $t \in H_k$.
2. **Orden de columnas (regla de borde):**
   - Si $|Q^{(2)}| = 0$: por la hipótesis 3 existe $q^* \in Q^{(1)}$ con todos sus rayos de masa $\le b_{\max}$. Ponemos primero los demás puntos de $Q^{(1)}$ y último a $q^*$.
   - Si $|Q^{(2)}| \ge 1$: si $|Q^{(2)}|$ es par y todos los $p_2$ matchings tienen alguna arista de masa $> b_{\max}$, por la hipótesis 3 sacamos $q^* \in Q^{(1)}$ al final (columna $n - 1$). En otro caso ponemos todo $Q^{(1)}$ en las columnas iniciales, luego los $p_2$ pares de $Q^{(2)}$ (colocando al final el matching vacío o de aristas de masa $\le b_{\max}$ si $|Q^{(2)}|$ es par), y por último la columna suelta de $Q^{(2)}$ si $|Q^{(2)}|$ es impar.
3. **Alturas en cada columna:**
   - En una columna simple $j$ correspondiente a $q \in Q^{(1)}$ (o a la columna suelta de $Q^{(2)}$, donde todo bloque es un punto individual): ordenamos $T$ agrupando cada rayo $B$ ($|B| \ge 2$) en bloque contiguo seguido de los puntos de $T$ restantes. Si el bloque que contiene a $z \in [0, D)$ termina en la posición acumulada $\operatorname{pos}(z) \in [z + 1, D]$, la altura es
     $$h_j(z) = (n - 1 - j)A + D - \operatorname{pos}(z).$$
   - En un par $(j, j+1)$ correspondiente a $(M_k, H_k)$: ordenamos $T$ en orden común en ambas columnas: primero los puntos libres $T \setminus (V(M_k) \cup H_k)$, luego los puntos $t \in H_k$, y luego los pares $(t_1, t_2) \in M_k$ (contiguos, de espesores $a(t_1), a(t_2)$). En los libres ponemos alturas $(n - 1 - j)A + D - \operatorname{pos}(z)$ a la izquierda y $(n - 2 - j)A + D - \operatorname{pos}(z)$ a la derecha; en cada $t \in H_k$ rebajamos $A$ a la izquierda (igualando ambas a $(n - 2 - j)A + D - \operatorname{pos}(z)$); y en cada par $(t_1, t_2) \in M_k$ fijamos las cuatro celdas a la altura constante $(n - 2 - j)A + D - \operatorname{pos}_{\text{fin}}(t_1, t_2)$, lo que equivale a las rebajas
     $$\begin{pmatrix} A + a(t_2) & a(t_2) \\ A & 0 \end{pmatrix}.$$
4. **Piezas exteriores:** adjuntamos $G_T + W e_x$ (por $z < D$) y $G_Q + D e_z$, donde $G_Q$ es la dilatación por $A$ de un ideal unitario de D′ para $Q$ (o $\emptyset$ si $\operatorname{rk}(Q) < 3$).

---

## 4. Prueba de validez, pureza, serie de Hilbert e invariante

1. **Monotonía en $z$ y en $x$ (cierre por divisores):**
   - En $z$, las alturas son no crecientes dentro de cada columna por construcción.
   - Entre una columna simple $j$ (o derecha de un par) y la columna siguiente $j + 1$ (simple o izquierda de un par): en una columna simple o en la derecha de un par (interpretando $\operatorname{pos}_j(z) = \operatorname{pos}_{\text{fin}}(t_1, t_2)$ si $z$ cae en $(t_1, t_2) \in M_k$), vale $h_j(z) = (n - 1 - j)A + D - \operatorname{pos}_j(z)$ con $\operatorname{pos}_j(z) \in [z + 1, z + A + 1]$, luego $h_j(z) \ge (n - 2 - j)A + D - z - 1$. Si la columna $j + 1$ es simple o cae en los libres de la izquierda de un par, $\operatorname{pos}_{j+1}(z) \ge z + 1$ da $h_{j+1}(z) = (n - 2 - j)A + D - \operatorname{pos}_{j+1}(z) \le (n - 2 - j)A + D - z - 1 \le h_j(z)$. Si la columna $j + 1$ es la izquierda de un par y $z$ cae en $H_k$ o en un cuadrado $(t_1, t_2) \in M_k$, allí lleva la rebaja adicional $-A$ y $\operatorname{pos}_{j+1}(z) \ge z + 1$ da $h_{j+1}(z) \le (n - 3 - j)A + D - (z + 1) < h_j(z)$.
   - Dentro de un par $(j, j + 1)$: en libres la caída es $A \ge 0$; en $H_k$ y $M_k$ las alturas izquierda y derecha son exactamente iguales.
   - En $z = D - 1$: en toda columna simple $c$ y en la columna derecha $c = j + 1$ de todo par $(j, j + 1)$ se tiene $h_c(D - 1) = (n - 1 - c)A$; en la columna izquierda $c = j$ de un par, $h_c(D - 1)$ vale $(n - 1 - c)A$ si la última fila es libre y $(n - 2 - c)A$ si cae en $H_k$ o $M_k$. Por tanto, en toda columna $c \in \{0, \dots, n - 1\}$ vale $h_c(D - 1) \ge (n - 2 - c)A$. Como $G_Q^0$ es puro de grado $n - 3$ (o $\emptyset$ si $\operatorname{rk}(Q) < 3$), todo $(x_0, y_0, 0) \in G_Q^0$ cumple $x_0 + y_0 \le n - 3$, luego en $G_Q$ toda celda con $x \in [cA, (c+1)A)$ y $z_Q = 0$ cumple $y \le (n - 2 - c)A - 1 < h_c(D - 1)$, asegurando el cierre de $G_Q + D e_z$.
   - En $x = W - 1$: por la regla de borde, en la columna $n - 1$ todo bloque que contiene a $z$ tiene masa $\le b_{\max}$ (ya sea $q^*$ con rayos $\le b_{\max}$, columna suelta con bloques de tamaño $\le b_{\max}$, bloque de $H_k$ de tamaño $\le b_{\max}$, o arista de $M_{p_2-1}$ con $a(t_1) + a(t_2) \le b_{\max}$). Luego $\operatorname{pos}_{n-1}(z) \le z + b_{\max}$ y $h_{n-1}(z) \ge D - b_{\max} - z$. Como $G_T$ satisface $I(D, b_{\max})$, todo $(x_T, y, z) \in G_T$ cumple $y \le D - b_{\max} - 1 - z < h_{n-1}(z)$, asegurando el cierre de $G_T + W e_x$.

2. **Pureza en grado $W + D - 3$:** toda celda de la región central con esquina en un maximal tiene $x = (j+1)A - 1$, $z = \operatorname{pos}(z) - 1$ y $y = h_j(z) - 1$:
   - en una columna simple: $x + y + z = (j+1)A - 1 + (n - 1 - j)A + D - \operatorname{pos}(z) - 1 + \operatorname{pos}(z) - 1 = W + D - 3$;
   - en la izquierda de un par, un maximal de grado $< W + D - 3$ sólo puede ocurrir en $H_k$ o $M_k$ si la celda derecha no tiene la misma altura; pero en $H_k$ y en las 4 celdas de $M_k$, la columna derecha tiene exactamente la misma altura, luego $x = (j+1)A - 1$ tiene sucesor $+e_x$;
   - en la derecha de un par (con altura $(n - 2 - j)A + D - \operatorname{pos}$, entendiendo $\operatorname{pos} = \operatorname{pos}_{\text{fin}}(t_1, t_2)$ en $(t_1, t_2) \in M_k$): $x = (j+2)A - 1$ da $(j+2)A - 1 + (n - 2 - j)A + D - \operatorname{pos} - 1 + \operatorname{pos} - 1 = W + D - 3$;
   - finalmente, las dos piezas exteriores $G_T + W e_x$ y $G_Q + D e_z$ tienen todos sus maximales en grado $(D - 3) + W$ y $(W - 3) + D$ (o son vacías si $\operatorname{rk} < 3$).

3. **Serie de Hilbert por soportes:** sea $N_0$ el matroide obtenido sobre $T \cup Q$ sin rectas mixtas $(2,1), (2,2)$ ni $(1, r)$ ($r \ge 2$) entre $Q$ y $T$ (esto es, reemplazando cada par mixto de una recta mixta que toca ambos por una recta de tamaño $2$, pero conservando $N|_T$ y $N|_Q$). Por la descomposición de soportes de [COLORES.md](COLORES.md) y [REVISION_SUBSISTEMA.md](../h-salto/REVISION_SUBSISTEMA.md):
   - sin rebajas en los pares y con bloques unitarios en $Q^{(1)}$, la región central más $G_T + W e_x$ y $G_Q + D e_z$ realiza exactamente la serie de $N_0^*$;
   - en cada columna de $Q^{(1)}$, agrupar los puntos de un rayo $B$ ($|B| \ge 2$) descuenta exactamente los soportes de $\{q\} \cup S_B$ ($|S_B| \ge 2$, pues todos esos soportes generan rango $3$ en $N_0$ y dejan de generar rango $3$ en $N$);
   - en cada par $k$ de $Q^{(2)}$, cada rebaja $(A, 0)$ de $t \in H_k$ descuenta $u^{W + D - 2A - a(t)}[A][A][a(t)]$, que es exactamente la suma de soportes con ambos puntos de ese par de $Q$ y copias de $t$; y cada rebaja $(A + a(t_2), a(t_2); A, 0)$ de $(t_1, t_2) \in M_k$ descuenta exactamente la región central de la recta $(2,2)$ de pesos $(A, A, a(t_1), a(t_2))$ trasladada a grado $W + D - 2A - a(t_1) - a(t_2)$, es decir todos los soportes de $\ge 3$ puntos dentro de esa recta.
   Como dos rectas distintas no comparten un par de $Q$ junto con puntos de $T$ ni un punto de $Q$ junto con un par de $T$, los descuentos son disjuntos y la serie de $G$ coincide exactamente con la de $(N|_{T \cup Q})^*$.

4. **Conservación del invariante $I(W + D, A)$:**
   - en la región central, $\operatorname{pos}(z) \ge z + 1$ implica $y + z \le (n - 1)A + D - 2 = (W + D) - A - 2 < (W + D) - A - 1$;
   - en $G_T + W e_x$, por hipótesis inductiva $y + z \le D - b_{\max} - 1 < D + (W - A) - 1 = (W + D) - A - 1$;
   - en $G_Q + D e_z$, $(y_0 + z_0 \le n - 3)$ da $y + z \le D + (n - 1)A - 2 = (W + D) - A - 2 < (W + D) - A - 1$. $\square$

---

## 5. Control computacional

El programa [control_induccion_universal.py](control_induccion_universal.py) verifica **18 ideales 3D completos** (**22.709 monomios**) sobre espacios lineales reales con 3 a 5 colores:
- cadena de 5 colores consecutivos $(1, 2, 3, 4, 5)$ sin separación de pesos,
- rectas arcoíris $(2,2)$ de pesos $(A, A, b_u, b_v)$ con $b_u + b_v \le A + 1$ y Vizing en casos impar y par,
- rayos arcoíris $(1, 3)$ y $(1, 4)$ con masa hasta $A + 1$,
- partición mixta $Q_k = Q_k^{(1)} \sqcup Q_k^{(2)}$ en el mismo color y caso par saturado cerrado por $q^* \in Q_k^{(1)}$,
- bases de Teorema A de [TRES_MAS_UNO.md](TRES_MAS_UNO.md), del [cubo de tres pesos](CUBO_TRES_PESOS.md), y casos borde de rango $< 3$.

Desde `$R`, con un núcleo y tope interno de 60 segundos, se reproduce con:

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-ind-univ -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_induccion_universal.py
```

La [revisión independiente](REVISION_INDUCCION_UNIVERSAL.md) (realizada sin leer `control_induccion_universal.py`) detectó la desigualdad invertida en el cierre de $z = D - 1$, un fragmento de borrador en monotonía horizontal, las coordenadas de $\Gamma(m_1, m_2)$ en la Base 2, el caso borde $\operatorname{rk}(T \cup Q) < 3$ y precisiones sobre `COLORES.md`, todos corregidos en esta versión. Además verificó independientemente **37 ideales 3D completos** (**111.616 monomios**) con **0 fallos**.
