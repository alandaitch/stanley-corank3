# Cubo de tres pesos sin rectas arcoíris

7 de diciembre de 2026. Antigravity, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea $N$ un matroide simple de rango tres con sus puntos particionados en tres conjuntos $Q_1, Q_2, Q_3$ de pesos enteros positivos $w_1 \ge w_2 \ge w_3 \ge 1$ cualesquiera (sin restricción de divisibilidad ni de proporción entre pesos). Supongamos que:

1. Ninguna recta de $N$ contiene puntos de los tres conjuntos simultáneamente (sin rectas arcoíris).
2. Toda recta que corta exactamente a dos conjuntos $Q_\alpha$ y $Q_\beta$ ($\alpha < \beta$) contiene a lo sumo dos puntos de cada uno (se permiten simultáneamente rectas de tipos $(2,1)$, $(1,2)$ y $(2,2)$ entre las tres parejas de colores, sin restricción de paridad).
3. Las rectas contenidas en un solo conjunto pueden tener cualquier tamaño.

Entonces el vector $h$ del dual de la expansión ponderada de $N$ es una $O$-sucesión pura.

**Extensión con rectas $(1,3)$ en $(Q_1, Q_2)$.** El teorema sigue valiendo si en la pareja superior $(Q_1, Q_2)$ se reemplazan las rectas $(2,2)$ por rectas $(1,3)$ (un punto de $Q_1$ y tres de $Q_2$, como en el Teorema B de [TRES_MAS_UNO.md](TRES_MAS_UNO.md)), manteniendo todas las rectas $(2,1)$, $(1,2)$ y $(2,2)$ simultáneamente en $(Q_1, Q_3)$ y en $(Q_2, Q_3)$.

**Novedad y antecedentes.** Los resultados previos de tres o más pesos en [COLORES.md](COLORES.md) y [ESCALONES.md](ESCALONES.md) exigían que el color mayor $Q_1$ fuese cerrado por rectas, prohibiendo toda recta $(w_1, w_1, w_2)$ y $(w_1, w_1, w_3)$ (y además exigiendo $w_3 \mid w_2$ en el caso denso de `ESCALONES.md`). Aquí se eliminan ambas restricciones: los tres colores participan simétricamente con rectas de hasta dos puntos por color en cada pareja, y se cubren todos los excesos impares simultáneos mediante una construcción de siete piezas en tres ejes.

Si alguno de los tres conjuntos es vacío bastan [IMPARES.md](IMPARES.md) o [TRES_MAS_UNO.md](TRES_MAS_UNO.md). Suponemos $n_\alpha = |Q_\alpha| \ge 1$ para $\alpha \in \{1, 2, 3\}$ y escribimos $W_\alpha = n_\alpha w_\alpha$, $M = W_1 + W_2 + W_3$.

---

## 1. El cubo de siete piezas y su serie de Hilbert

Definimos el **cubo de tres pesos** $\mathcal{K} \subset \mathbb{Z}_{\ge 0}^3$ como la unión disjunta de siete piezas:

0. **Caja central:** $[0, W_1) \times [0, W_2) \times [0, W_3)$.
1. **Cuadrícula 12** ($n_1 \times n_2$ sobre $(x, y)$, altura en $z$ desde $W_3$): para $0 \le j < n_1$ y $0 \le i < n_2$,
   $$x \in [j w_1, (j+1)w_1),\quad y \in [i w_2, (i+1)w_2),\quad z \in \big[W_3,\, W_3 + h^{(12)}_{ji}\big),$$
   con $h^{(12)}_{ji} = (n_1 - 1 - j)w_1 + (n_2 - 1 - i)w_2 - d^{(12)}_{ji}$.
2. **Cuadrícula 13** ($n_1 \times n_3$ sobre $(x, z)$, altura en $y$ desde $W_2$): para $0 \le j < n_1$ y $0 \le k < n_3$,
   $$x \in [j w_1, (j+1)w_1),\quad z \in [k w_3, (k+1)w_3),\quad y \in \big[W_2,\, W_2 + h^{(13)}_{jk}\big),$$
   con $h^{(13)}_{jk} = (n_1 - 1 - j)w_1 + (n_3 - 1 - k)w_3 - d^{(13)}_{jk}$.
3. **Cuadrícula 23** ($n_2 \times n_3$ sobre $(y, z)$, altura en $x$ desde $W_1$): para $0 \le i < n_2$ y $0 \le k < n_3$,
   $$y \in [i w_2, (i+1)w_2),\quad z \in [k w_3, (k+1)w_3),\quad x \in \big[W_1,\, W_1 + h^{(23)}_{ik}\big),$$
   con $h^{(23)}_{ik} = (n_2 - 1 - i)w_2 + (n_3 - 1 - k)w_3 - d^{(23)}_{ik}$.
4. **Pieza exterior 1:** $G_1 + W_2 e_y + W_3 e_z$, donde $G_1$ es el ideal unitario $G_1^0$ de $Q_1$ dilatado por $w_1$ (vacío si $\operatorname{rk}(Q_1) < 3$).
5. **Pieza exterior 2:** $G_2 + W_1 e_x + W_3 e_z$, dilatación por $w_2$ de $G_2^0$ (vacío si $\operatorname{rk}(Q_2) < 3$).
6. **Pieza exterior 3:** $G_3 + W_1 e_x + W_2 e_y$, dilatación por $w_3$ de $G_3^0$ (vacío si $\operatorname{rk}(Q_3) < 3$).

Las siete piezas ocupan regiones disjuntas determinadas por cuáles de las desigualdades $x \ge W_1$, $y \ge W_2$, $z \ge W_3$ se cumplen (exactamente los siete subconjuntos propios de $\{1, 2, 3\}$, salvo que el octante $x \ge W_1, y \ge W_2, z \ge W_3$ queda vacío).

**Lema 1 (Serie exacta por soportes y pureza de la caja central).** Sea $N_0$ el espacio lineal obtenido a partir de $N$ conservando intactas todas las trazas monocromáticas (tanto las rectas monocromas de $N$ como las intersecciones $L \cap Q_\alpha$ de cada recta mixta $L$, de modo que $N_0|_{Q_\alpha} = N|_{Q_\alpha}$ para todo $\alpha \in \{1, 2, 3\}$) y reemplazando cada par mixto contenido en una recta mixta de tamaño $\ge 3$ por una recta de tamaño dos.

1. Cuando $d^{(12)} = d^{(13)} = d^{(23)} = 0$, la serie de Hilbert de $\mathcal{K}$ coincide exactamente con la del dual de la expansión ponderada de $N_0$, incluso si uno o varios de los colores $Q_\alpha$ tienen rango menor que tres.
2. En cualquiera de las tres cuadrículas $(\alpha, \beta)$ ($\alpha < \beta$), aplicar una rebaja $d$ en cualquier celda resta de la serie exactamente $u^{M - w_\alpha - w_\beta - d}[w_\alpha][w_\beta][d]$. En particular, los bloques $(w_\alpha, 0)$, $(w_\beta, 0)^{\mathsf{T}}$, $(w_\alpha + w_\beta, w_\beta; w_\alpha, 0)$ y $(2w_\beta, w_\beta, 0)^{\mathsf{T}}$ descuentan exactamente los soportes perdidos de las rectas mixtas $(2,1)$, $(1,2)$, $(2,2)$ y $(1,3)$ entre $Q_\alpha$ y $Q_\beta$.
3. La caja central $[0, W_1) \times [0, W_2) \times [0, W_3)$ no introduce ningún maximal de grado menor que $M - 3$.

*Demostración.*
(1) En la [fórmula por soportes](../h-salto/REVISION_SUBSISTEMA.md), la serie de $N_0$ es $u^M / (1 - u)^3$ multiplicado por la suma de $(u^{-1} - 1)^{|S|}$ sobre los conjuntos $S$ de copias de puntos que generan rango tres en $N_0$. Particionamos tales conjuntos $S$ según el conjunto no vacío $I(S) \subseteq \{1, 2, 3\}$ de colores que toca $S$:

- Si $I(S) = \{1, 2, 3\}$: como no hay rectas arcoíris, todo conjunto que toca los tres colores genera rango tres en $N_0$. Multiplicado por $u^M / (1 - u)^3$, la suma sobre todos los $S$ con $I(S) = \{1, 2, 3\}$ es exactamente
  $$u^M \prod_{\alpha=1}^3 \frac{(1 + u^{-1} - 1)^{W_\alpha} - 1}{1 - u} = \prod_{\alpha=1}^3 [W_\alpha],$$
  que es la serie de la caja central.
- Si $I(S) = \{\alpha, \beta\}$ ($\alpha < \beta$): en $N_0$ toda recta mixta tiene tamaño dos; por tanto un conjunto $S$ que toca $Q_\alpha$ y $Q_\beta$ genera rango tres en $N_0$ si y sólo si su soporte simplificado tiene tamaño al menos tres (pues toda recta monocroma de $Q_\alpha$ evita $Q_\beta$, así que dos puntos de $Q_\alpha$ y uno de $Q_\beta$ nunca son colineales, incluso si $Q_\alpha$ es colineal de rango dos). La suma sobre todos esos $S$ coincide con $u^{W_\gamma}\operatorname{gf}(\mathcal{C}_{n_\alpha, n_\beta}(w_\alpha, w_\beta))$ (donde $\{\alpha, \beta, \gamma\} = \{1, 2, 3\}$), como en [ternas mixtas](RESULTADO.md), que es exactamente la serie de la Cuadrícula $\alpha\beta$.
- Si $I(S) = \{\alpha\}$: los conjuntos monocromáticos que generan rango tres en $N_0$ son los del matroide restringido $N|_{Q_\alpha}$, cuya serie multiplicada por $u^{M - W_\alpha}$ es la de la Pieza exterior $\alpha$ (y vale cero si $\operatorname{rk}(Q_\alpha) < 3$).

(2) Por el Lema 1 de [TRES_MAS_UNO.md](TRES_MAS_UNO.md), en la Cuadrícula $\alpha\beta$ (desplazada $W_\gamma$ en el tercer eje), el grado base de la celda $(j, i)$ es $W_\gamma + j w_\alpha + i w_\beta + (n_\alpha - 1 - j)w_\alpha + (n_\beta - 1 - i)w_\beta = M - w_\alpha - w_\beta$, así que una rebaja $d$ descuenta $u^{M - w_\alpha - w_\beta - d}[w_\alpha][w_\beta][d]$.

(3) Todo punto $(x, y, z)$ de la caja central admite sucesor $+e_x$, $+e_y$ o $+e_z$ dentro de la propia caja salvo la esquina $(W_1 - 1, W_2 - 1, W_3 - 1)$, que ya tiene grado $W_1 + W_2 + W_3 - 3 = M - 3$. $\square$

---

## 2. Lema de Unidades Persistentes en Dos Caras

Cuando dos parejas $(Q_1, Q_3)$ y $(Q_2, Q_3)$ presentan simultáneamente exceso impar de cuadrados en el sentido de [IMPARES.md](IMPARES.md), la pieza exterior $G_3^0$ debe suministrar unidades persistentes a la vez en la cara $x_0 = 0$ y en la cara $y_0 = 0$.

**Lema 2 (Unidades persistentes en dos caras de D′).** Sea $Q_3$ un matroide simple de rango tres sobre $n_3 = 2t + 1$ puntos. Supongamos que $Q_3$ posee dos conjuntos **disjuntos** de rectas de tamaño dos de cardinales $C_1 = p_1 t + r_1$ y $C_2 = p_2 t + r_2$ (con $r_1, r_2 \ge 1$ enteros y $2 r_1 \le t$, $2 r_2 \le t$), tales que en el primer grafo cada vértice tiene grado $\le p_1$ y en el segundo grado $\le p_2$ (así $2 r_1 \le p_1$ y $2 r_2 \le p_2$). Entonces existe un ideal de orden puro unitario $G_3^0$ de [D′](../../continuacion-2026-11-27/informe.md) para $Q_3$ que contiene simultáneamente:
$$(0,\, n_3 - 3 - k,\, k) \in G_3^0 \quad (1 \le k \le 2 r_1), \qquad (n_3 - 3 - k,\, 0,\, k) \in G_3^0 \quad (1 \le k \le 2 r_2).\tag{1}$$

*Demostración.* Sin pérdida de generalidad suponemos $r_1 \ge r_2 \ge 1$ (el caso $r_2 > r_1$ es simétrico intercambiando $x_0 \leftrightarrow y_0$). Sean $K$ el tamaño de una recta máxima $L_{\max}$ de $Q_3$, $k = n_3 - K$, $B$ la cantidad total de rectas secundarias de $Q_3$ y $J$ el máximo de $|L| - 2$ sobre las rectas secundarias. Por el argumento de [IMPARES.md, sección 1](IMPARES.md#1-una-unidad-persistente-en-la-pila-de-t) aplicado al primer grafo ya se sabe que $\operatorname{rk}(Q_3) = 3$ y $k \ge 2 r_1 + 1$.

Si $J = 0$, D′ no tiene cadenas y todo piso $s \in [1, k]$ tiene masa $n_3 - s \ge K \ge 2$ formada exclusivamente por unidades libres; en particular $p_1(s) = p_{\text{últ}}(s) = 1$ para todo $1 \le s \le 2 r_1 + 1$, lo que da (1) de inmediato.

Supongamos $J \ge 1$ y escribamos $q = J + 1 \ge 2$. Entonces $K \ge q + 1$, $q \le t$ y $k \le 2t - q$. Sea $C = C_1 + C_2 = (p_1 + p_2)t + r_1 + r_2$; como $p_1 \ge 2 r_1 \ge 2 r_2$ y $p_2 \ge 2 r_2$, tenemos
$$C \ge 2(r_1 + r_2)t + r_1 + r_2 \ge 4 r_2 t + 2 r_2.\tag{2}$$

**Cota inferior reforzada para $B$.** Dividimos las $C$ rectas de tamaño dos dadas en $C_{\text{in}}$ que cortan a $L_{\max}$ y $C_{\text{out}} = C - C_{\text{in}}$ disjuntas de $L_{\max}$. Para cada $v \in L_{\max}$, si $c_v$ de esas rectas pasan por $v$, los restantes $k - c_v$ puntos exteriores se reparten en rectas secundarias por $v$ de tamaño $\le q + 1$ (a lo sumo $q$ puntos exteriores cada una), dando al menos $c_v + (k - c_v)/q$ rectas secundarias por $v$. Sumando sobre $v \in L_{\max}$ y agregando las $C_{\text{out}}$ rectas disjuntas de $L_{\max}$ (que no tocan a las anteriores), como $\sum_{v \in L_{\max}} c_v = C_{\text{in}} \le C$ y $K \ge q + 1$:
$$B \ge C_{\text{out}} + \sum_{v \in L_{\max}} \left(c_v + \frac{k - c_v}{q}\right) = C + \frac{K k - C_{\text{in}}}{q} \ge \frac{q - 1}{q} C + k + \frac{k}{q}.\tag{3}$$
Además sigue valiendo $B \ge q^2 + 1$ por el Lema 1 de D′, y la cota de desperdicio (1) de [IMPARES.md](IMPARES.md):
$$F \le \lfloor k/2 \rfloor + \binom{q}{2} \le t - q + \frac{q^2}{2}.\tag{4}$$

**Afirmación:** $B - F > k + \binom{2 r_2 + 1}{2} = k + 2 r_2^2 + r_2$.

*Prueba de la afirmación.* Distinguimos tres casos según $q$:

- *$q = 2$:* de (3) y (4) resulta $B - k - F \ge \frac{1}{2}C - t + \frac{k}{2}$. Usando (2) y $t \ge 2 r_2$,
  $$\frac{1}{2}C - t \ge (2 r_2 - 1)t + r_2 \ge 4 r_2^2 - r_2 \ge 2 r_2^2 + r_2,$$
  y el término adicional $k/2 > 0$ da desigualdad estricta.
- *$3 \le q \le \min(t, \sqrt{C + 2t})$:* de (3) y (4) resulta $B - k - F > C - t - f(q)$, donde $f(q) = C/q + q^2/2 - q$. Como $f''(q) = 2C/q^3 + 1 > 0$, $f$ es estrictamente convexa en $(0, \infty)$ y alcanza su máximo en uno de los extremos del intervalo:
  - En $q = 3$ (aquí $t \ge 3$): $C - t - f(3) = \frac{2}{3}C - t - \frac{3}{2} \ge (\frac{8}{3}r_2 - 1)t + \frac{4}{3}r_2 - \frac{3}{2}$. Para $r_2 = 1$ ($t \ge 3$) esto es $\ge \frac{5}{3}(3) - \frac{1}{6} = \frac{29}{6} > 3$. Para $r_2 \ge 2$ ($t \ge 2 r_2$) esto es $\ge \frac{16}{3}r_2^2 - \frac{2}{3}r_2 - \frac{3}{2} > 2 r_2^2 + r_2$.
  - En $q = \sqrt{C + 2t}$ (cuando $t \ge \sqrt{C + 2t}$; para $r_2 = 1$ exige $t^2 \ge 6t + 2$, es decir $t \ge 7$):
    $$C - t - f(\sqrt{C + 2t}) = \frac{C}{2} - 2t + \frac{2t}{\sqrt{C + 2t}}.$$
    Para $r_2 = 1$ ($t \ge 7$), esta expresión es creciente en $C$ (su derivada es $\frac{1}{2} - \frac{t}{(C+2t)^{3/2}} > 0$), así que vale al menos $1 + \frac{2t}{\sqrt{6t + 2}} > 3$ (pues $t^2 - 6t - 2 > 0$ para $t \ge 7$). Para $r_2 \ge 2$, usando (2) y $t \ge 2 r_2$: $\frac{C}{2} - 2t \ge (2 r_2 - 2)t + r_2 \ge 4 r_2^2 - 3 r_2 \ge 2 r_2^2 + r_2$, y $+2t/\sqrt{C + 2t} > 0$ da desigualdad estricta.
  - En $q = t$ (cuando $t < \sqrt{C + 2t}$, es decir $C > t^2 - 2t$; el caso $t = 3$ ya quedó cubierto en $q = 3$, así que asumimos $t \ge 4$): $C - t - f(t) = C(1 - 1/t) - t^2/2$.
    - Si $r_2 = 1$ y $t \in \{4, 5, 6\}$, con $C \ge 4t + 2$ se obtiene respectivamente $5{,}5$, $5{,}1$ y $3{,}66\dots$, todos $> 3$. Si $r_2 = 1$ y $t \ge 7$, usando $C > t^2 - 2t$ resulta $(t^2 - 2t)(1 - 1/t) - t^2/2 = t^2/2 - 3t + 2 \ge 5{,}5 > 3$.
    - Si $r_2 \ge 2$ y $t \ge 4 r_2$, usando $C > t^2 - 2t$ resulta $t^2/2 - 3t + 2 \ge 8 r_2^2 - 12 r_2 + 2 \ge 2 r_2^2 + r_2$ (igualdad sólo en $r_2 = 2$, estricta con $+k/t > 0$). Si $r_2 \ge 2$ y $2 r_2 \le t < 4 r_2$, usando $C \ge 4 r_2 t + 2 r_2$ resulta $(4 r_2 t - t^2/2) - 2 r_2 - 2 r_2/t \ge 6 r_2^2 - 2 r_2 - 1 > 2 r_2^2 + r_2$ (porque $4 r_2 t - t^2/2$ es creciente en $[2 r_2, 4 r_2]$ y $2 r_2/t \le 1$).
- *$q > \sqrt{C + 2t}$ (así $q^2 > C + 2t$ y $t \ge q \ge 7$ si $r_2 = 1$):* usamos $B \ge q^2 + 1$, $k \le 2t - q$ y (4):
  $$B - k - F \ge \frac{q^2}{2} + 2q - 3t + 1 > \frac{C}{2} - 2t + 2\sqrt{C + 2t} + 1.$$
  Como vimos en el caso anterior, $\frac{C}{2} - 2t \ge 1$ si $r_2 = 1$ (y $2\sqrt{C + 2t} > 2$) y $\frac{C}{2} - 2t \ge 2 r_2^2 + r_2$ si $r_2 \ge 2$. Esto demuestra la afirmación.

**De la afirmación a (1).** Sea $U$ el multiconjunto de filas libres sin usar al terminar D′, de suma $B - F$. Como $B \ge C_1 + C_2 + 1 \ge p_1 t + r_1 + 6 > p_1 t + r_1 + 1$ y $2 r_1 \le t$, la cota (2) de [IMPARES.md](IMPARES.md) garantiza $B - F > \binom{2 r_1 + 1}{2}$, luego $U$ contiene al menos una fila $\ell_a \ge 2 r_1 + 1$. Al quitar $\ell_a \le k$ de $U$, la suma de las filas restantes en $U \setminus \{\ell_a\}$ es al menos $B - F - k > \binom{2 r_2 + 1}{2}$; como cada largo $1, \dots, 2 r_2 < k$ aparece a lo sumo una vez en la oferta inicial de D′, existe en $U \setminus \{\ell_a\}$ una segunda fila $\ell_b \ge 2 r_2 + 1$.

En cada piso $s \in [1, k]$, la cantidad de unidades libres de $\pi_s$ es al menos el número de filas de $U$ de largo $\ge s$: por tanto hay al menos dos unidades libres en cada piso $1 \le s \le 2 r_2 + 1$, y al menos una en cada piso $2 r_2 + 1 < s \le 2 r_1 + 1$. Colocamos una unidad libre al principio y otra al final del piso $1$. En cada transición $s \to s + 1$ sin marcas afectadas (donde se borra una unidad libre):

- si $s + 1 \le 2 r_2 + 1$, el piso $s + 1$ sigue teniendo $\ge 2$ unidades libres, luego el piso $s$ tenía $\ge 3$ y borramos una unidad libre interior (conservando ambos extremos);
- si $2 r_2 + 1 < s + 1 \le 2 r_1 + 1$, el piso $s + 1$ tiene $\ge 1$ unidad libre, luego el piso $s$ tenía $\ge 2$ y borramos cualquier unidad libre que no sea la última (conservando el extremo derecho).

En las transiciones con marcas afectadas no se borra ninguna unidad libre. Así $p_{\text{últ}}(s) = 1$ para $1 \le s \le 2 r_1 + 1$ y $p_1(s) = 1$ para $1 \le s \le 2 r_2 + 1$. En las coordenadas $(x_0, y_0, z_0)$ de D′ (piso $s$ en $z_0 = s - 1$), esto produce exactamente (1). $\square$

---

## 3. Demostración del Teorema y de la extensión

Construimos las rebajas $d^{(12)}$, $d^{(13)}$ y $d^{(23)}$ en cada una de las tres cuadrículas independientemente:

- Para cada pareja $(\alpha, \beta) \in \{(1, 2), (1, 3), (2, 3)\}$ con $C_{\alpha\beta}$ rectas $(2,2)$, $H_{\alpha\beta}$ rectas $(2,1)$ y $V_{\alpha\beta}$ rectas $(1,2)$: si $C_{\alpha\beta} \le \lfloor n_\alpha/2 \rfloor \lfloor n_\beta/2 \rfloor$, aplicamos la construcción de [CUATRO.md](CUATRO.md) (o [RESULTADO.md](RESULTADO.md) si $C_{\alpha\beta} = 0$), con exceso $r_{\alpha\beta} = 0$; si $C_{\alpha\beta} > \lfloor n_\alpha/2 \rfloor \lfloor n_\beta/2 \rfloor$, entonces $n_\alpha$ y $n_\beta$ son ambos impares y aplicamos [IMPARES.md](IMPARES.md), con exceso $r_{\alpha\beta} = C_{\alpha\beta} - \lfloor n_\alpha/2 \rfloor \lfloor n_\beta/2 \rfloor \ge 1$.
- En la extensión donde $(Q_1, Q_2)$ tiene rectas $(1,3)$ en lugar de $(2,2)$, aplicamos a la Cuadrícula 12 el Teorema B de [TRES_MAS_UNO.md](TRES_MAS_UNO.md), con $ew_{12} \in \{0, 1\}$ y $c_{\text{últ}}^{(12)}$ ternas verticales en la columna $n_1 - 1$.

Por el Lema 1, el ideal resultante tiene exactamente la serie de Hilbert del dual de la expansión de $N$, porque al no haber rectas arcoíris los soportes perdidos de las tres familias de rectas mixtas son disjuntos entre sí y disjuntos de los monocromáticos. Queda verificar cierre y pureza en las tres piezas exteriores:

1. **Pieza exterior 1 ($G_1 + W_2 e_y + W_3 e_z$):** apoya sobre la última fila $i = n_2 - 1$ de la Cuadrícula 12 (cara $y_0 = 0$) y sobre la última fila $k = n_3 - 1$ de la Cuadrícula 13 (cara $z_0 = 0$). En ambas cuadrículas, $w_1$ es el peso mayor, así que en la última fila toda rebaja es a lo sumo $w_1$ (para $j \le n_1 - 3$, pues $G_1^0$ no alcanza $x_0 \ge n_1 - 2$). Por tanto $G_1$ cierra sobre ambas caras sin condiciones. En el caso principal ($ew_{12} = 0$) elegimos cualquier ideal unitario de D′ para $Q_1$ (o $\emptyset$ si $\operatorname{rk}(Q_1) < 3$). En la extensión con $ew_{12} = 1$, necesariamente $n_1 \ge 3$ y $\operatorname{rk}(Q_1) = 3$; elegimos $G_1^0$ con $(n_1 - 3, 0, 0) \in G_1^0$ por el Lema 4 de [TRES_MAS_UNO.md](TRES_MAS_UNO.md), que da el sucesor en $+e_y$ a la esquina $(n_1 - 3, n_2 - 1)$ de la Cuadrícula 12 sin interferir con la Cuadrícula 13.
2. **Pieza exterior 2 ($G_2 + W_1 e_x + W_3 e_z$):** apoya sobre la última columna $j = n_1 - 1$ de la Cuadrícula 12 (cara $x_0 = 0$, donde $w_2$ es el peso menor) y sobre la última fila $k = n_3 - 1$ de la Cuadrícula 23 (cara $z_0 = 0$, donde $w_2$ es el peso mayor). La Cuadrícula 23 sólo pone rebajas $\le w_2$ en su última fila y no impone ninguna condición sobre $G_2^0$.
   - En el caso principal: si $r_{12} = 0$, basta cualquier ideal de D′ para $Q_2$ (o $\emptyset$ si $\operatorname{rk}(Q_2) < 3$). Si $r_{12} \ge 1$, las esquinas $(n_1 - 1, i)$ ($1 \le i \le 2 r_{12}$) de la Cuadrícula 12 tienen sucesor en $+e_x$ en el bloque $(0, i, n_2 - 3 - i) \in G_2^0$, que se obtiene de [IMPARES.md](IMPARES.md) intercambiando $y_0 \leftrightarrow z_0$.
   - En la extensión con Teorema B en $(Q_1, Q_2)$: la columna $n_1 - 1$ de la Cuadrícula 12 exige únicamente que $G_2^0$ evite $(0, 3b, n_2 - 3 - 3b)$ para $0 \le b < c_{\text{últ}}^{(12)}$. Si $\operatorname{rk}(Q_2) = 3$ y $n_2 \ge 4$, esto lo provee el Lema 3 de [TRES_MAS_UNO.md](TRES_MAS_UNO.md) con $(q_1, q_2) = (c_{\text{últ}}^{(12)}, 0)$ (y permutación $(x_0, y_0, z_0) \mapsto (z_0, x_0, y_0)$). Si $\operatorname{rk}(Q_2) < 3$ (incluyendo $n_2 < 3$ y $n_2 = 3$ colineal), entonces $G_2^0 = \emptyset$ cumple trivialmente (y si $n_2 \ge 4$ con $\operatorname{rk}(Q_2) < 3$, además $V_3^{(12)} = 0$ fuerza $c_{\text{últ}}^{(12)} = 0$). Si $n_2 = 3$ con $\operatorname{rk}(Q_2) = 3$, entonces $L_3(Q_2) = 0 \implies V_3^{(12)} = 0 \implies c_{\text{últ}}^{(12)} = 0$, así que $G_2^0 = \{(0, 0, 0)\}$ cumple sin condiciones.
3. **Pieza exterior 3 ($G_3 + W_1 e_x + W_2 e_y$):** apoya sobre la última columna $j = n_1 - 1$ de la Cuadrícula 13 (cara $x_0 = 0$, peso menor $w_3$) y sobre la última columna $i = n_2 - 1$ de la Cuadrícula 23 (cara $y_0 = 0$, peso menor $w_3$). En ambas columnas toda rebaja es $0$ o $w_3$, luego cualquier $G_3^0$ cierra sobre ambas caras. Para la pureza de las esquinas de exceso impar:
   - en la Cuadrícula 13 ($1 \le k \le 2 r_{13}$), la esquina $(W_1 - 1,\, W_2 + (n_3 - 2 - k)w_3 - 1,\, (k+1)w_3 - 1)$ entra por $+e_x$ en el bloque $(0, n_3 - 3 - k, k)$ de $G_3^0$;
   - en la Cuadrícula 23 ($1 \le k \le 2 r_{23}$), la esquina $(W_1 + (n_3 - 2 - k)w_3 - 1,\, W_2 - 1,\, (k+1)w_3 - 1)$ entra por $+e_y$ en el bloque $(n_3 - 3 - k, 0, k)$ de $G_3^0$.
   Si $r_{13} = r_{23} = 0$, sirve cualquier ideal de D′ (o $\emptyset$ si $\operatorname{rk}(Q_3) < 3$). Si exactamente uno es positivo, sirve [IMPARES.md](IMPARES.md) en la cara correspondiente. Si **ambos** $r_{13} \ge 1$ y $r_{23} \ge 1$, los $C_{13}$ pares de $Q_3$ provenientes de cuadrados en $(Q_1, Q_3)$ y los $C_{23}$ pares de $Q_3$ provenientes de cuadrados en $(Q_2, Q_3)$ son dos conjuntos **disjuntos** de rectas de tamaño dos en $Q_3$ (si un mismo par $\{c, c'\} \subset Q_3$ apareciera en ambos, su clausura contendría puntos de $Q_1, Q_2$ y $Q_3$, formando una recta arcoíris prohibida). Además, en cada pareja $(\alpha, 3)$ cada punto de $Q_\alpha$ participa en a lo sumo $t$ cuadrados, dando $V_{\alpha 3} + 2 C_{\alpha 3} \le n_\alpha t = (2 p_\alpha + 1)t$ y por ende $2 r_{\alpha 3} \le t$ ($\alpha \in \{1, 2\}$). Por el Lema 2 existe $G_3^0$ satisfaciendo (1) en ambas caras a la vez.

Las tres cuadrículas no comparten caras interiores entre sí y cada una satisface cierre y pureza por [CUATRO.md](CUATRO.md), [IMPARES.md](IMPARES.md) o [TRES_MAS_UNO.md](TRES_MAS_UNO.md). Queda probado el teorema y su extensión. $\square$

---

## 4. Control computacional

El programa [control_cubo_tres.py](control_cubo_tres.py) construye ideales 3D completos de siete piezas sobre siete familias de espacios lineales reales:

1. **Triple exceso impar simultáneo** ($5 \times 5 \times 5$, $C_{12} = C_{13} = C_{23} = 5$, $r_{12} = r_{13} = r_{23} = 1$) con pesos $(1,1,1)$, $(3,2,1)$ y $(5,3,2)$.
2. **Los nueve tipos mixtos a la vez** ($6 \times 6 \times 6$: $(2,1)$, $(1,2)$ y $(2,2)$ simultáneos en las tres parejas, más rectas monocromas de tamaño $3$ y $4$) con pesos $(1,1,1)$, $(4,3,2)$ y $(5,3,2)$.
3. **Doble exceso impar en $Q_3$ con $J(Q_3) \ge 1$** ($5 \times 5 \times 9$, $r_{13} = r_{23} = 1$, con tres ternas monocromas en $Q_3$).
4. **Doble exceso impar asimétrico en $Q_3$ con $J(Q_3) \ge 1$** ($9 \times 5 \times 9$, $r_{13} = 2, r_{23} = 1$, verificando la transición de dos extremos protegidos a un extremo).
5. **Extensión con Teorema B y $ew_{12} = 1$ en $(Q_1, Q_2)$** ($7 \times 7 \times 3$: plano de Fano y $14$ pares cíclicos en $(Q_1, Q_2)$ junto con $(2,2)$, $(2,1)$ y $(1,2)$ en las otras parejas).
6. **Casos de rango menor que tres** ($3 \times 2 \times 3$ con $Q_1$ y $Q_3$ colineales, y $1 \times 4 \times 4$).

En total pasaron cierre por divisores, pureza en grado $M - 3$ y serie de Hilbert exacta por incidencias reales **16 ideales 3D completos** y **102.319 monomios**. Desde `$R`, con un núcleo y tope interno de 90 segundos, se reproduce con:

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-cubo-tres -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_cubo_tres.py
```

La [revisión independiente](REVISION_CUBO_TRES_PESOS.md) (realizada sin leer `control_cubo_tres.py`) detectó que $2 r_1 \le t$ debía figurar como hipótesis explícita del Lema 2 (con contraejemplo aritmético en $t = 5, p_1 = 6, r_1 = 3, p_2 = 2, r_2 = 1$, mientras sí vale en la Sección 3 por $V_{\alpha 3} + 2 C_{\alpha 3} \le n_\alpha t$), precisó la definición de $N_0$ para conservar trazas monocromáticas en la extensión $(1,3)$ y señaló cuatro detalles menores de rango $< 3$ y bordes de intervalo, todos corregidos en esta versión. Además verificó independientemente **21 ideales 3D completos** (**192.352 monomios**), **12.418.896 tuplas** aritméticas del Lema 2 ($2 \le t \le 30$) y **11.306 puntos extremales** ($31 \le t \le 200$) sin ningún fallo.
