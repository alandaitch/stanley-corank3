# Stanley con dos pesos y rectas mixtas de tres más uno

7 de diciembre de 2026. Antigravity, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea $N$ un matroide simple de rango tres con sus puntos particionados en dos conjuntos $Q$ y $T$ de pesos enteros positivos $w$ y $a$ cualesquiera, sin restricción de orden entre $w$ y $a$. Supongamos que toda recta mixta (que corta a $Q$ y a $T$) tiene a lo sumo tres puntos, o bien cuatro puntos con tres en $Q$ y uno en $T$. Las rectas contenidas en un solo conjunto pueden tener cualquier tamaño. Entonces el vector $h$ del dual de la expansión ponderada de $N$ es una $O$-sucesión pura.

Al ordenar los dos pesos con $w \ge a \ge 1$, el enunciado se descompone en dos teoremas complementarios:

- **Teorema A (tres grandes y uno chico):** $w \ge a \ge 1$ y rectas mixtas de tipos $(3,1)$, $(2,1)$ y $(1,2)$.
- **Teorema B (uno grande y tres chicos):** $w \ge a \ge 1$ y rectas mixtas de tipos $(1,3)$, $(2,1)$ y $(1,2)$.

Además, la construcción del Teorema B conserva la cara heredada de [la inducción por colores](COLORES.md). Esto permite reemplazar la base de esa inducción por cualquier configuración del Teorema B en los dos colores inferiores.

**Novedad y antecedentes.** Los resultados previos de dos pesos en [ternas mixtas](RESULTADO.md), [cuatro puntos](CUATRO.md) y [cierre impar](IMPARES.md) exigían a lo sumo dos puntos de cada peso por recta mixta. El caso $m=1$ del Teorema A es el Teorema H para $g_3 \le 3$, conocido en [la recta máxima](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). Aquí resolvemos ambos órdenes de pesos para cantidades arbitrarias $n=|Q|$ y $m=|T|$.

Si alguno de los grupos es vacío vale [D′](../../continuacion-2026-11-27/informe.md) con dilatación. Si no hay rectas mixtas de cuatro puntos alcanza [ternas mixtas](RESULTADO.md). En adelante suponemos $n, m \ge 1$ y al menos una recta mixta de cuatro puntos: $H_3 \ge 1$ en el Teorema A (así $n \ge 3$) y $V_3 \ge 1$ en el Teorema B (así $m \ge 3$). Ponemos $W = nw$, $A = ma$, $M = W + A$ y $[b] = 1 + u + \cdots + u^{b-1}$ con $[0] = 0$.

---

## 1. Identidad universal de rebajas y cuadrícula de eje partido

### 1.1. Identidad universal de rebajas

Partimos de la cuadrícula central $\mathcal{C}_{n,m}(w,a)$ de [ternas mixtas](RESULTADO.md): celdas $(j,i)$ para $0 \le j < n$ y $0 \le i < m$, con $x \in [jw, (j+1)w)$, $z \in [ia, (i+1)a)$ y $0 \le y < h_{ji} = b_{ji} - d_{ji}$, donde
$$b_{ji} = (n - 1 - j)w + (m - 1 - i)a.$$
En toda celda $(j,i)$, aplicar una rebaja $d_{ji} \in [0, b_{ji}]$ resta de la serie de Hilbert exactamente
$$u^{jw + ia + b_{ji} - d_{ji}}[w][a][d_{ji}] = u^{M - w - a - d_{ji}}[w][a][d_{ji}],\tag{1}$$
que **no depende de la posición $(j,i)$**.

**Lema 1 (Rebaja de una recta mixta $(r,s)$).** Sea $L$ una recta mixta con $r \ge 1$ puntos en $Q$ y $s \ge 1$ en $T$, con $r + s \ge 3$. Al restaurar $L$ en el espacio lineal obtenido rompiendo las rectas mixtas, la pérdida en la serie del dual de la expansión (soportes simplificados mixtos de tamaño al menos tres contenidos en $L$, excluidos los monocromáticos ya contados en $G_Q$ y $G_T$) coincide exactamente con la suma de (1) sobre un bloque de $r \times s$ rebajas
$$d_{u,v} = (r - 1 - u)w + (s - 1 - v)a, \qquad 0 \le u < r,\ 0 \le v < s.$$

*Demostración.* En la expansión ponderada, los soportes mixtos contenidos en $L$ que dejan de generar rango tres son los que toman copias de al menos un punto de $L \cap Q$ y al menos uno de $L \cap T$, con al menos tres puntos distintos en total. Por el [cálculo por soportes](../h-salto/REVISION_SUBSISTEMA.md), la suma total sobre todos los subconjuntos mixtos de $L$ de tamaño $\ge 3$ es la serie de $\mathcal{C}_{r,s}(w,a)$ multiplicada por $u^{M - rw - sa}$:
$$\sum_{u=0}^{r-1}\sum_{v=0}^{s-1} u^{M - rw - sa + uw + va}[w][a]\big[(r-1-u)w + (s-1-v)a\big].$$
Pero $M - rw - sa + uw + va = M - w - a - d_{u,v}$. Cada término es exactamente (1) para $d_{u,v}$. $\square$

En particular:

- Una recta $(2,1)$ corresponde a un par horizontal de rebajas $(w, 0)$.
- Una recta $(1,2)$ corresponde a un par vertical de rebajas $(a, 0)^{\mathsf{T}}$.
- Una recta $(3,1)$ corresponde a una terna horizontal de rebajas $(2w, w, 0)$.
- Una recta $(1,3)$ corresponde a una terna vertical de rebajas $(2a, a, 0)^{\mathsf{T}}$.

Los ceros de estos bloques no restan nada de la serie y sólo garantizan monotonía y pureza. Por eso dos bloques pueden compartir una misma celda con rebaja $0$.

**Cierre y pureza en una cuadrícula.** Las alturas $h_{ji} = b_{ji} - d_{ji} \ge 0$ son no crecientes en $x$ y en $z$ si y sólo si
$$d_{j,i} - d_{j+1,i} \le w \quad (j < n-1), \qquad d_{j,i} - d_{j,i+1} \le a \quad (i < m-1).\tag{2}$$
En una celda $(j,i)$ con altura $h_{ji} > 0$, el único candidato a maximal es la esquina $c_{ji} = ((j+1)w - 1,\, h_{ji} - 1,\, (i+1)a - 1)$, de grado $M - 3 - d_{ji}$. Si $d_{ji} = 0$, el grado es $M - 3$. Si $d_{ji} > 0$, el punto $c_{ji}$ tiene sucesor inmediato en la cuadrícula en $+e_x$ si y sólo si $j < n-1$ y $d_{j,i} - d_{j+1,i} = w$, y en $+e_z$ si y sólo si $i < m-1$ y $d_{j,i} - d_{j,i+1} = a$. En los bordes $j = n-1$ o $i = m-1$ el sucesor puede estar en $G_T + W e_x$ o en $G_Q + A e_z$.

### 1.2. Obstrucción de una sola cuadrícula y eje partido $\Gamma(m_1, m_2)$

Para el Teorema A con $w > a$, una sola cuadrícula $n \times m$ no siempre alcanza. Por ejemplo, con $n = 6$, $m = 2$, $H_3 = 1$ y $H = 4$ (realizable por $t_0: \{q_0q_1q_2, q_3q_4\}$ y $t_1: \{q_0q_3, q_1q_4, q_2q_5\}$), la monotonía vertical $d_{j,0} - d_{j,1} \le a < w$ obliga a que toda rebaja $w$ o $2w$ de la fila $0$ tenga debajo una rebaja $\ge w$ en la fila $1$. Una terna $(2w, w, 0)$ en la fila $1$ impide acomodar tres pares $(w, 0)$ en la fila $0$, limitando $H$ a lo sumo a $3$.

Para superar esta obstrucción partimos $m = m_1 + m_2$ con $m_1, m_2 \ge 1$ y ponemos $A_1 = m_1 a$, $A_2 = m_2 a$. Definimos la **cuadrícula de eje partido** $\Gamma(m_1, m_2)$ como la unión disjunta de cinco piezas en $\mathbb{Z}_{\ge 0}^3$:

1. **Caja central:** $[0, W) \times [0, A_2) \times [0, A_1)$.
2. **Cuadrícula 1** ($n \times m_1$ sobre $(x,z)$, altura en $y$ desde $A_2$):
   $$x \in [jw, (j+1)w),\quad z \in [ia, (i+1)a),\quad y \in \big[A_2,\, A_2 + h^{(1)}_{ji}\big),$$
   con $h^{(1)}_{ji} = (n - 1 - j)w + (m_1 - 1 - i)a - d^{(1)}_{ji}$.
3. **Cuadrícula 2** ($n \times m_2$ sobre $(x,y)$, altura en $z$ desde $A_1$):
   $$x \in [jw, (j+1)w),\quad y \in [ka, (k+1)a),\quad z \in \big[A_1,\, A_1 + h^{(2)}_{jk}\big),$$
   con $h^{(2)}_{jk} = (n - 1 - j)w + (m_2 - 1 - k)a - d^{(2)}_{jk}$.
4. **Pieza exterior $G_Q + A_2 e_y + A_1 e_z$:** apoya sobre la fila $i = m_1 - 1$ de la Cuadrícula 1 (cara $z_0 = 0$) y sobre la fila $k = m_2 - 1$ de la Cuadrícula 2 (cara $y_0 = 0$).
5. **Pieza exterior $G_T + W e_x$:** apoya sobre la columna $j = n - 1$ de la caja central y de ambas cuadrículas.

**Lema 2 (Identidad de serie, cierre y pureza de $\Gamma(m_1, m_2)$).**

1. Sin rebajas ($d^{(1)} = d^{(2)} = 0$), la unión de las piezas 1, 2 y 3 tiene exactamente la misma serie de Hilbert que la cuadrícula sin rebajas $\mathcal{C}_{n,m}(w,a)$:
   $$[W][A_1][A_2] + u^{A_2}\operatorname{gf}(\mathcal{C}_{n,m_1}(w,a)) + u^{A_1}\operatorname{gf}(\mathcal{C}_{n,m_2}(w,a)) = \operatorname{gf}(\mathcal{C}_{n,m}(w,a)).\tag{3}$$
   Cada rebaja $d$ en cualquier celda de la Cuadrícula 1 o de la Cuadrícula 2 resta exactamente (1).
2. La caja central no produce ningún maximal de grado menor que $M - 3$.
3. Si en la columna $j = n - 1$ toda rebaja de ambas cuadrículas es a lo sumo $a$, entonces $G_T + W e_x$ cierra sobre el borde $x = W - 1$ sin ninguna condición adicional sobre $G_T^0$.
4. Si en la fila $i = m_1 - 1$ de la Cuadrícula 1 (resp. $k = m_2 - 1$ de la Cuadrícula 2) toda rebaja está en $\{0, a, w\}$ salvo un conjunto $S_1$ (resp. $S_2$) de columnas con rebaja $2w$, entonces $G_Q + A_2 e_y + A_1 e_z$ cierra sobre ambas caras si y sólo si $G_Q^0$ evita $(j, n - 3 - j, 0)$ para todo $j \in S_1$ y $(j, 0, n - 3 - j)$ para todo $j \in S_2$.

*Demostración.*
(1) Para cada $0 \le j < n$ separamos la suma de $\mathcal{C}_{n,m}$ en $0 \le i < m_1$ y $m_1 \le i < m$. Para $i < m_1$:
$$[(n-1-j)w + (m-1-i)a] = [A_2] + u^{A_2}[(n-1-j)w + (m_1-1-i)a].$$
El primer término sumado en $j, i$ da $[W][A_1][A_2]$; el segundo da $u^{A_2}\operatorname{gf}(\mathcal{C}_{n,m_1})$. Para $i = m_1 + k$ ($0 \le k < m_2$), $u^{ia} = u^{A_1 + ka}$, lo que coincide con $u^{A_1}\operatorname{gf}(\mathcal{C}_{n,m_2})$ al intercambiar los papeles de $y$ y $z$. Una rebaja $d$ en la Cuadrícula 1 está desplazada en $A_2 e_y$, y el grado base en la celda es $jw + ia + A_2 + (n-1-j)w + (m_1-1-i)a = M - w - a$, dando exactamente (1); lo mismo vale en la Cuadrícula 2.

(2) Todo punto $(x,y,z)$ de la caja central tiene sucesor en $+e_x$, $+e_y$ o $+e_z$ dentro de la propia caja, salvo la esquina $(W-1, A_2-1, A_1-1)$, cuyo grado es $W + A_2 + A_1 - 3 = M - 3$.

(3) Sea $(0, y_0, z_0) \in G_T^0$ con $y_0 + z_0 \le m - 3 = m_1 + m_2 - 3$. Si $y_0 < m_2$ y $z_0 < m_1$, su bloque dilatado apoya en la caja central. Si $y_0 \ge m_2$, entonces $z_0 \le m_1 - 3 < m_1$ y apoya en la Cuadrícula 1 en la fila $i = z_0$; se requiere $(y_0 + 1)a \le A_2 + (m_1 - 1 - z_0)a - d^{(1)}_{n-1, z_0}$, es decir $d^{(1)}_{n-1, z_0} \le (m - 2 - y_0 - z_0)a$, que vale porque el miembro derecho es al menos $a$. El caso $z_0 \ge m_1$ es simétrico sobre la Cuadrícula 2.

(4) Para $(j, y_0, 0) \in G_Q^0$ (cara $z_0 = 0$) se requiere $A_2 + (y_0 + 1)w \le A_2 + (n - 1 - j)w - d^{(1)}_{j, m_1 - 1}$, es decir $d^{(1)}_{j, m_1 - 1} \le (n - 2 - j - y_0)w$. Como $j + y_0 \le n - 3$, para $d \le w$ vale automáticamente; para $d = 2w$ equivale a $j + y_0 \le n - 4$, es decir evitar $(j, n - 3 - j, 0)$. El borde $y_0 = 0$ es simétrico. $\square$

---

## 2. Dos lemas sobre el ideal unitario de D′

### 2.1. Lema de Dos Caras

**Lema 3 (Lema de Dos Caras).** Sea $Q$ un matroide simple de rango tres sobre $n \ge 4$ puntos, y sea $L_3 = L_3(Q)$ la cantidad de rectas de tamaño tres de $Q$. Sean $q_1, q_2$ enteros no negativos con $q_1 + q_2 \le L_3$, $q_1 \le \lfloor n/3 \rfloor$, y además $q_2 = 0$ o bien $q_2 \le \lfloor n/3 \rfloor - 1$. Entonces existe un ideal de orden puro unitario $G_Q^0 \subset \mathbb{Z}_{\ge 0}^3$ de grado $n - 3$, con la serie de Hilbert de $Q$, tal que:

- $(3t, n - 3 - 3t, 0) \notin G_Q^0$ para todo $0 \le t < q_1$, y
- $(3u + \sigma, 0, n - 3 - 3u - \sigma) \notin G_Q^0$ para todo $0 \le u < q_2$,

donde $\sigma \in \{0, 2\}$ (y $\sigma = 2$ sólo puede aparecer cuando $q_2 > 0$).

*Demostración.* Sea $K' \ge 3$ el tamaño de una recta máxima de $Q$, y sea $k' = n - K' \ge 1$. Llamamos $S_z = \{(3t, n-3-3t, 0) : 0 \le t < q_1\}$ y $S_y = \{(3u, 0, n-3-3u) : 0 \le u < q_2\}$. Distinguimos tres casos.

**Caso 1 ($K' = 3$, matroide pavimento).** Sea $d = n - 3 \ge 1$ y $\Delta_d = \{(x,y,z) \in \mathbb{Z}_{\ge 0}^3 : x+y+z = d\}$. Coloreamos $\Delta_d$ según $y - z \bmod 3$. Todos los puntos de $S_z$ tienen color $d \bmod 3$ y todos los de $S_y$ tienen color $-d \bmod 3$ (pues $x \equiv 0 \pmod 3$). Existe al menos un color $r \in \{0,1,2\}$ distinto de $d \bmod 3$ y $-d \bmod 3$. Ningún punto de $S_z \cup S_y$ pertenece a $C_r = \{m \in \Delta_d : y - z \equiv r \pmod 3\}$. Además $|C_r| \le \lceil |\Delta_d| / 3 \rceil$, de modo que
$$|\Delta_d \setminus C_r| \ge \left\lfloor \frac{2}{3} \binom{d+2}{2} \right\rfloor = \left\lfloor \frac{(n-1)(n-2)}{3} \right\rfloor.$$
Por otro lado, $L_3 \le \lfloor \binom{n}{2}/3 \rfloor = \lfloor n(n-1)/6 \rfloor$. Para todo $n \ge 4$ vale $\lfloor (n-1)(n-2)/3 \rfloor \ge \lfloor n(n-1)/6 \rfloor$ (en $n=4$: $2 \ge 2$; para $n \ge 5$: $2(n-2) > n$). Borramos del símplice de grado $\le d$ exactamente $L_3$ monomios de $\Delta_d \setminus C_r$, incluyendo $S_z \cup S_y$ (posible pues $|S_z \cup S_y| = q_1 + q_2 \le L_3$). El conjunto resultante tiene la serie exacta de $Q$ (que difiere de $U_{3,n}$ en $-L_3 u^d$) y es cerrado por divisores. Para la pureza, todo monomio $(x,y,z)$ de grado $d - 1$ tiene tres sucesores en $\Delta_d$ cuyos valores de $y - z \bmod 3$ son $y-z$, $y-z+1$ y $y-z-1$, es decir los tres residuos módulo $3$. Al menos uno cae en $C_r$ y sobrevive. Aquí $\sigma = 0$.

En los Casos 2 y 3 tenemos $K' \ge 4$. Sea $R_1(Q) = \sum_{L \ne L_{\max}} \max(0, |L| - 2)$ la demanda del primer nivel de [D′](../../continuacion-2026-11-27/informe.md). Aplicamos D′ a $Q$ (o a una versión $Q_r$ obtenida reemplazando $r$ rectas de tamaño $3$ por $3r$ rectas de tamaño $2$, lo que suma $+r u^{n-3}$ a la serie) y apilamos los $k'$ pisos en el eje $x_0 = s - 1$ ($1 \le s \le k'$), permutando las coordenadas $(u,v,w)$ de D′ en $(x_0, y_0, z_0) = (w, v, u)$. Con esta convención:

- ningún monomio de $G_Q^0$ tiene $x_0 \ge k'$, por lo que los puntos de $S_z \cup S_y$ con $x_0 \ge k'$ quedan evitados automáticamente;
- en el piso $s$ ($x_0 = s - 1$), el punto $(s-1, n-2-s, 0)$ queda evitado si y sólo si la última parte $p_{\text{últ}}$ de $\pi_s$ es $\ge 2$;
- en el piso $s$ ($x_0 = s - 1$), el punto $(s-1, 0, n-2-s)$ queda evitado si y sólo si la primera parte $p_1$ de $\pi_s$ es $\ge 2$.

**Caso 2 ($K' \ge 4$ y $R_1(Q) \ge 2k' - 1$).** Corremos D′ sobre $Q$ sin romper rectas. Colocamos la primera cadena $ch_1$ al final del piso $1$ y la segunda $ch_2$ al principio del piso $1$, como en [la sección 4 de RESULTADO_8](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). Como $R_1 \ge 2k' - 1 \ge k'$, la primera cadena tiene primer elemento $\lambda_1^{(1)} = k'$ y evita todos los puntos de $S_z$. Para la segunda cadena, la oferta inicial de la ronda 2 cumple $u_1^{(2)} \ge k' - 1$: en efecto, la ronda 1 parte con $K'$ copias de $k'$ y las filas $1, \dots, k'-1$; si salen $t_1 \le J$ niveles en el prefijo regular de la ronda 1, se retiran $t_1 + 1$ copias de $k'$ y a lo sumo $J - t_1$ filas de largo $\ge k' - t_1$; como $K' \ge J + 2$, quedan al menos $K' - J - 1 + t_1 \ge t_1 + 1$ filas de largo $\ge k' - t_1$, de modo que en orden decreciente $f_0 \ge f_1 \ge \cdots$ la fila $f_{t_1}$ (de índice $t_1 + 1$ desde el principio) mide al menos $k' - t_1$, y la oferta de nivel $1$ en ronda 2 es $\min(k', f_{t_1} + t_1 - 1) \ge k' - 1$. Como el resto de demanda tras la ronda 1 es $R_1 - k' \ge k' - 1$, resulta $\lambda_1^{(2)} \ge k' - 1$.

Si $\lambda_1^{(2)} = k'$, o bien si $q_2 = 0$ o $k' - 1 \not\equiv 0 \pmod 3$, tomamos $\sigma = 0$ y se evitan todos los puntos de $S_y$. Si $\lambda_1^{(2)} = k' - 1$, $q_2 > 0$ y $k' - 1 \equiv 0 \pmod 3$, tomamos $\sigma = 2$: entonces $3u + 2 \equiv 2 \not\equiv 0 \pmod 3$, de modo que ningún $3u + 2$ coincide con $k' - 1$. (Como $q_2 \le \lfloor n/3 \rfloor - 1$, vale $3(q_2 - 1) + 2 \le n - 4 < n - 3$.)

**Caso 3 ($K' \ge 4$ y $R_1(Q) \le 2k' - 2$).** Definimos $r_z = \#\{0 \le t < q_1 : 3t < k'\}$ y $r_y = \#\{0 \le u < q_2 : 3u < k'\}$, con $r_z + r_y \le q_1 + q_2 \le L_3$.

*Subcaso 3A ($R_1(Q) - (r_z + r_y) < k'$).* Rompemos $r = r_z + r_y$ rectas de tamaño $3$ de $Q$ para obtener $Q_r$, que cumple $R_1(Q_r) = R_1(Q) - r < k'$. Al correr D′ sobre $Q_r$, la demanda del primer nivel es menor que $k'$, así que D′ produce **a lo sumo una cadena** $ch_1$, cuya longitud total de bloques es $b_1 \le J + 1 \le K' - 1$ (y $b_1 = 0$ en el piso $k'$, pues $\lambda_1^{(1)} = R_1(Q_r) < k'$). Por tanto, en cada piso $s \in \{1, \dots, k' - 1\}$ la masa $n - s = K' + k' - s$ supera a $b_1(s) \le K' - 1$ en al menos $2$: hay al menos $2$ unidades libres en cada piso $1, \dots, k'-1$. Colocamos una unidad libre al principio y otra al final del piso $1$, y en cada transición sin marcas afectadas eliminamos una unidad libre interior. En el piso $k'$ no hay ningún ladrillo y todas las $K' \ge 4$ partes son unidades.

Al pasar a $(x_0, y_0, z_0)$, eliminamos de $G_{Q_r}^0$ los exactamente $r$ puntos $(S_z \cup S_y) \cap \{x_0 < k'\}$. Todos pertenecen a $G_{Q_r}^0$ (porque $p_1 = p_{\text{últ}} = 1$ en todos los pisos) y son maximales de grado $n - 3$, de modo que la serie coincide con $H_{Q_r} - r u^{n-3} = H_Q$ y se conserva el cierre por divisores. Veamos la pureza: sea $p = (x, n - 3 - x, 0)$ un punto borrado ($x = 3t < k'$). Sus divisores inmediatos son:

- $d_1 = (x - 1, n - 3 - x, 0)$ (si $x > 0$): su sucesor $d_1 + e_y = (x - 1, n - 2 - x, 0)$ está en $G_{Q_r}^0$ (pues $p_{\text{últ}} = 1$ en el piso $x$) y no fue borrado porque $x - 1 \equiv 2 \pmod 3$.
- $d_2 = (x, n - 4 - x, 0)$ (con $n - 3 - x \ge K' - 2 \ge 2$): si $x < k' - 1$, su sucesor $d_2 + e_x = (x + 1, n - 4 - x, 0)$ está en el piso $x + 2 \le k'$ (donde $p_{\text{últ}} = 1$) y no fue borrado porque $x + 1 \equiv 1 \pmod 3$. Si $x = k' - 1$, el piso $k'$ es el triángulo completo $y_0 + z_0 \le K' - 2$ (con $K' \ge 4$), así que $d_2 + e_z = (k' - 1, K' - 3, 1)$ pertenece al piso $k'$ y no fue borrado porque $y_0, z_0 > 0$.

Por simetría de $y_0 \leftrightarrow z_0$, los divisores de todo punto borrado de $S_y$ también conservan un sucesor. Aquí $\sigma = 0$.

*Subcaso 3B ($R_1(Q) - (r_z + r_y) \ge k'$).* Para cada $r \in [0, R_1(Q) - k']$, sea $\lambda(r) = R_1(Q) - r - k'$. Como $R_1(Q) \le 2k' - 2$, tenemos $0 \le \lambda(r) \le k' - 2 < u_1^{(2)}$, donde $u_1^{(2)} \ge k' - 1$ es la oferta inicial de la ronda 2. Por eso D′ sobre $Q_r$ termina a lo sumo en la ronda 2, con $\lambda_1^{(1)} = k'$ y (si $\lambda(r) > 0$) $\lambda_1^{(2)} = \lambda(r)$.

Sea $f(r) = \#\{0 \le u < q_2 : \lambda(r) \le 3u < k'\}$ y $g(r) = f(r) - r$ para $0 \le r \le r_{\max} = \min(q_2, R_1(Q) - k')$. Tenemos $g(0) = f(0) \ge 0$. Al aumentar $r$ en $1$, $\lambda(r)$ baja en $1$, de modo que $f(r)$ sube en $0$ o en $1$; por tanto $g(r + 1) - g(r) \in \{-1, 0\}$. Comprobamos $g(r_{\max}) \le 0$:

- si $r_{\max} = q_2$, entonces $f(q_2) \le r_y \le q_2$, luego $g(q_2) \le 0$;
- si $r_{\max} = R_1(Q) - k'$, entonces $\lambda(r_{\max}) = 0$, $f(r_{\max}) = r_y$, y como estamos en el Subcaso 3B vale $r_y \le r_z + r_y \le R_1(Q) - k' = r_{\max}$, luego $g(r_{\max}) \le 0$.

Por el teorema del valor intermedio discreto, existe $r^* \in [0, r_{\max}]$ con $f(r^*) = r^*$. Corremos D′ sobre $Q_{r^*}$ (con $ch_1$ al final y $ch_2$ al principio si $\lambda(r^*) > 0$). Entonces $ch_1$ evita toda la cara $S_z$, y $ch_2$ evita todos los puntos de $S_y$ con $x_0 < \lambda(r^*)$. En los pisos $\lambda(r^*) < s \le k'$ sólo queda $ch_1$ (al final), así que $p_1 = 1$. Eliminamos los exactamente $f(r^*) = r^*$ puntos de $S_y \cap \{\lambda(r^*) \le x_0 < k'\}$. La serie es $H_{Q_{r^*}} - r^* u^{n-3} = H_Q$.

Falta verificar la pureza de los puntos borrados $p = (x, 0, n - 3 - x)$ con $x = 3u \in [\lambda(r^*), k' - 1]$:

- Para $d_1 = (x - 1, 0, n - 3 - x)$ (si $x > 0$): si $x > \lambda(r^*)$, el piso $x$ tiene $p_1 = 1$, así que $d_1 + e_z = (x - 1, 0, n - 2 - x) \in G_{Q_{r^*}}^0$ y $x - 1 \equiv 2 \pmod 3$. Si $x = \lambda(r^*) > 0$, el piso $x$ es el último donde actúa $ch_2$, por lo que $p_1 = 2$; en las coordenadas de D′ esto incluye $v = 1$ hasta $u = n - x - 3$, es decir $d_1 + e_y = (x - 1, 1, n - 3 - x) \in G_{Q_{r^*}}^0$, con $y_0 = 1 > 0$, que no fue borrado.
- Para $d_2 = (x, 0, n - 4 - x)$: si $x < k' - 1$, $d_2 + e_x = (x + 1, 0, n - 4 - x)$ está en el piso $x + 2$ (con $p_1 = 1$) y $x + 1 \equiv 1 \pmod 3$. Si $x = k' - 1$, en el piso $k'$ la cadena $ch_1$ ocupa $b_1(k') = 1 + c$ unidades al final, donde $c$ es la cantidad de niveles de $ch_1$ que alcanzan $k'$. Afirmamos $c \le K' - 3$: en efecto, toda recta secundaria tiene tamaño $\le K'$, así que el nivel $K' - 2$ sólo se alimenta de rectas secundarias de tamaño $K'$; si $c \ge K' - 2$, habría al menos $k'$ rectas secundarias de tamaño $K'$, aportando $R_1(Q_{r^*}) \ge (K' - 2)k' \ge 2k'$, contradicción con $R_1(Q_{r^*}) \le 2k' - 2$. Por tanto $b_1(k') \le K' - 2$, quedan al menos dos unidades libres al principio del piso $k'$ ($p_1 = p_2 = 1$), y $d_2 + e_y = (k' - 1, 1, K' - 3)$ pertenece al piso $k'$ y no fue borrado.

En todos los casos queda construido $G_Q^0$. $\square$

### 2.2. Lema de la Unidad Persistente Universal

**Lema 4 (Una unidad persistente para todo matroide de rango tres).** Sea $N_0$ un matroide simple de rango tres sobre $m \ge 3$ puntos. Entonces existe un ideal de orden puro unitario $G_0$ de D′ para $N_0$ que contiene $(0, m - 3, 0)$, y otro que contiene $(m - 3, 0, 0)$.

*Demostración.* Sea $K'$ el tamaño de una recta máxima, $k' = m - K' \ge 1$, $B$ la cantidad de rectas secundarias y $J$ el máximo de $|L| - 2$ sobre ellas. Si $J = 0$, no hay cadenas y el piso $1$ tiene $m - 1 \ge 2$ unidades libres. Si $J \ge 1$, sea $q = J + 1 \ge 2$ (así $K' \ge q + 1 \ge 3$). Por el teorema de de Bruijn–Erdős todo espacio lineal simple de rango tres sobre $m$ puntos tiene al menos $m$ rectas, de modo que $B \ge m - 1 = K' + k' - 1$. Por el Lema 1 de D′ (conectando los $\ge K' - 1 \ge q$ puntos de $L_{\max}$ fuera de una recta secundaria de tamaño $q + 1$ con los $\ge q$ puntos de ésta fuera de $L_{\max}$), también vale $B \ge q^2 + 1$. Por la cota (1) de [cierre impar](IMPARES.md), el desperdicio total $F$ de D′ cumple $F \le \lfloor k'/2 \rfloor + \binom{q}{2} \le (k' + q^2 - q)/2$. Promediando las dos cotas inferiores de $B$:
$$B - F \ge \frac{(q^2 + 1) + (K' + k' - 1)}{2} - \frac{k' + q^2 - q}{2} = \frac{K' + q}{2} \ge \frac{5}{2},$$
por lo que $B - F \ge 3 > 0$. Al terminar D′ queda sin usar al menos una fila libre de longitud $\ge 1$, lo que garantiza al menos una unidad libre en el piso $1$. Colocando una unidad libre al final del piso $1$ (y dejando su eliminación para último lugar) obtenemos $p_{\text{últ}}(1) = 1$, luego $(0, m - 3, 0) \in G_0$. Colocándola al principio obtenemos $p_1(1) = 1$, luego $(m - 3, 0, 0) \in G_0$. $\square$

---

## 3. Cotas universales de incidencia

En un matroide simple de rango tres $N$ sobre $Q \sqcup T$ ($|Q| = n$, $|T| = m$):

**Envolvente cóncava.** Si cada uno de $n$ puntos puede empaquetar $c_j$ ternas y $v_j$ pares disjuntos dentro de $m$ incidencias ($3 c_j + 2 v_j \le m$), con suma $\sum_{j=1}^n c_j = C_3 \le n \lfloor m/3 \rfloor$, entonces el máximo posible de $\sum_{j=1}^n v_j$ es
$$\Phi(m, n, C_3) = \frac{n m - 3 C_3 - \omega(m, n, C_3)}{2},\tag{4}$$
donde, escribiendo $q = \lfloor m/3 \rfloor$ y $K_m = 2\lfloor q/2 \rfloor$ si $m$ es par o $K_m = q - (1 - (q \bmod 2))$ si $m$ es impar, el número mínimo de restos impares $m - 3 c_j$ es
$$\omega(m, n, C_3) = \begin{cases}
(C_3 \bmod 2) & \text{si } m \text{ par y } C_3 \le K_m n, \\
C_3 - K_m n & \text{si } m \text{ par y } C_3 > K_m n, \\
n - C_3 & \text{si } m \text{ impar y } C_3 \le n, \\
((C_3 - n) \bmod 2) & \text{si } m \text{ impar y } n < C_3 \le K_m n, \\
C_3 - K_m n & \text{si } m \text{ impar y } C_3 > K_m n.
\end{cases}\tag{5}$$
En efecto, $v_j \le \lfloor (m - 3 c_j)/2 \rfloor = (m - 3 c_j - r_j)/2$ con $r_j = (m - 3 c_j) \bmod 2 \in \{0, 1\}$. El número de $j$ con $r_j = 1$ es el número de $c_j$ de paridad distinta de $m$. Como $0 \le c_j \le q$, si $m$ es par hay a lo sumo $K_m n$ unidades en valores pares, forzando al menos $C_3 - K_m n$ impares cuando $C_3 > K_m n$; si $m$ es impar, un valor $c_j = 0$ da $r_j = 1$ (forzando al menos $n - C_3$ impares cuando $C_3 < n$) y el mayor impar $\le q$ es $K_m$ (forzando al menos $C_3 - K_m n$ pares cuando $C_3 > K_m n$). La cota (4) se alcanza con un vector no decreciente $0 \le c_0 \le \cdots \le c_{n-1} \le q$ explícito (empaquetando de a $2$ desde la derecha dentro de $[0, K_m]$ si $m$ es par, o dentro de $[1, K_m]$ si $m$ es impar).

De las incidencias mixtas de $N$ se siguen inmediatamente:

- **En el Teorema A** ($H_3$ rectas $(3,1)$, $H$ rectas $(2,1)$, $V$ rectas $(1,2)$):
  1. $3 H_3 + 2 H + 2 V \le n m$,
  2. $H_3 \le m \lfloor n/3 \rfloor$ y $H_3 \le L_3(Q)$ (pues $L \cap Q$ es una recta de tamaño exactamente $3$ en $Q$, distinta para cada $(3,1)$-recta),
  3. $H \le \Phi(n, m, H_3)$ (por cada punto de $T$, sus $(3,1)$ y $(2,1)$-rectas son disjuntas en $Q$),
  4. $V \le n \lfloor m/2 \rfloor$ (por cada punto de $Q$, sus $(1,2)$-rectas son disjuntas en $T$).
- **En el Teorema B** ($V_3$ rectas $(1,3)$, $H$ rectas $(2,1)$, $V$ rectas $(1,2)$):
  1. $3 V_3 + 2 H + 2 V \le n m$,
  2. $H \le m \lfloor n/2 \rfloor$,
  3. $V_3 \le n \lfloor m/3 \rfloor$ y $V_3 \le L_3(T)$ (cada $(1,3)$-recta induce una recta de tamaño $3$ distinta en $T$),
  4. $V \le \Phi(m, n, V_3)$ (por cada punto de $Q$, sus $(1,3)$ y $(1,2)$-rectas son disjuntas en $T$).

Además, para los casos de rango bajo:

- En el Teorema A ($H_3 \ge 1$): si $\operatorname{rk}(Q) < 3$, todos los $n \ge 3$ puntos de $Q$ son colineales; como toda recta mixta tiene a lo sumo $3$ puntos de $Q$, esto fuerza $n = 3$ (con $G_Q^0 = \emptyset$). Si $\operatorname{rk}(T) < 3$ y $m \ge 3$, entonces $V = 0$ (cualquier $(1,2)$-recta contendría a toda la recta $T$ de tamaño $m \ge 3$).
- En el Teorema B ($V_3 \ge 1$): si $\operatorname{rk}(T) < 3$, entonces $m = 3$ (con $G_T^0 = \emptyset$). Si $\operatorname{rk}(Q) < 3$ y $n \ge 3$, entonces $H = 0$ (cualquier $(2,1)$-recta contendría a toda la recta $Q$ de tamaño $n \ge 3$).

---

## 4. Demostración del Teorema A: $(3,1) + (2,1) + (1,2)$ con $w \ge a$

### 4.1. Bloques en una cuadrícula de $m_0$ filas

En una cuadrícula $n \times m_0$ agrupamos las $n$ columnas en $q$ ternas de columnas consecutivas, $p = \lfloor (n - 3q)/2 \rfloor$ pares de columnas y $\rho = (n - 3q) \bmod 2$ columna suelta, en cualquier orden de izquierda a derecha (si usamos desplazamiento $\sigma = 2$ con $p \ge 1$, colocamos un par en $(0,1)$ y las $q$ ternas a partir de la columna $2$).

- En cada terna $k$ ($0 \le k < q$) ponemos $r_k$ bloques $(2w, w, 0)$ en las $r_k$ filas inferiores (dejando $l_k = m_0 - r_k$ filas superiores), y encima de ellos $s_k \le l_k$ bloques $(w, 0)$ en sus dos primeras columnas. En las filas libres superiores colocamos bloques verticales $(a, 0)^{\mathsf{T}}$: en la primera columna caben $\lfloor (l_k - s_k)/2 \rfloor$, en la segunda caben $\lceil (l_k - s_k)/2 \rceil$ si $s_k \ge 1$ (aprovechando el cero de $(w, 0)$ en la fila $l_k - s_k$) o $\lfloor l_k/2 \rfloor$ si $s_k = 0$, y en la tercera caben $\lceil l_k/2 \rceil$ si $r_k \ge 1$ (aprovechando el cero de $(2w, w, 0)$ en la fila $l_k$) o $\lfloor m_0/2 \rfloor$ si $r_k = 0$.
- En cada par ponemos $t_j \le m_0$ bloques $(w, 0)$ en las filas inferiores; arriba caben $2\lfloor m_0/2 \rfloor$ verticales si $t_j = 0$, o $m_0 - t_j$ si $t_j \ge 1$.
- En la columna suelta (si $\rho = 1$) caben $\lfloor m_0/2 \rfloor$ verticales.

**Verificación de cierre y pureza.** La última columna de cada terna, par o columna suelta sólo lleva rebajas en $\{0, a\}$, así que al pasar de un grupo al siguiente la caída de rebaja es a lo sumo $a \le w$. Dentro de cada grupo, $(2w, w, 0)$ tiene saltos horizontales exactos $w$ y $w$; $(w, 0)$ tiene salto horizontal exacto $w$; cada rebaja $a$ tiene un $0$ inmediatamente debajo (salto vertical exacto $a$). Verticalmente, arriba de $2w$ hay $w$, $a$ o $0$, y arriba de $w$ hay $w$, $a$ o $0$: las diferencias son $\le 0 \le a$. Así se cumplen (2) y la pureza de toda celda interior. En el borde $j = n - 1$ sólo aparecen rebajas en $\{0, a\}$. En la fila inferior $i = m_0 - 1$, las únicas celdas con rebaja $2w$ son las primeras columnas de las $q_{\text{act}} = \#\{k : r_k > 0\} \le \min(q, h_3)$ ternas no vacías (ordenadas primero para ocupar posiciones consecutivas $3t + \sigma$, $0 \le t < q_{\text{act}}$).

**Capacidad vertical de una cuadrícula.** Fijados $q$, $h_3 \le m_0 q$ y $h \le P_{\text{una}}(m_0, q, h_3) := m_0 p + (m_0 q - h_3)$, distribuimos $h_3 = \sum_{k=0}^{q-1} r_k$ maximizando los $l_k = m_0 - r_k$ pares: si $m_0$ es par, llenamos con múltiplos de $2$ hasta $m_0$ (a lo sumo un $r_k$ impar: $\delta = h_3 \bmod 2$); si $m_0$ es impar, damos primero $1$ a $\min(q, h_3)$ ternas y luego sumamos de a $2$ (si $q \le h_3$, a lo sumo un $l_k$ impar: $\delta = (h_3 - q) \bmod 2$). Luego damos $1$ bloque $(w, 0)$ a cada grupo impar (los $p$ pares si $m_0$ es impar y los $\delta$ bloques de ternas con $l_k$ impar) hasta agotar $h$, y repartimos el resto sin exceder $m_0$ ni $l_k$. Llamando $O = p(m_0 \bmod 2) + \delta$ a la cantidad de grupos impares, la capacidad vertical obtenida (cuando $q \le h_3$ si $m_0$ es impar) es
$$V_{\max}(m_0, q, h_3, h) = \frac{n m_0 - 3 h_3 - 2 p(m_0 \bmod 2) - \rho(m_0 \bmod 2) - \delta}{2} - h + \min(h, O).\tag{6}$$
En particular, cuando $h \ge O$:
$$V_{\max}(m_0, q, h_3, h) = \frac{n m_0 - 3 h_3 - 2 h + \delta - \rho(m_0 \bmod 2)}{2}.\tag{7}$$

### 4.2. Caso $H = 0$ (una sola cuadrícula y a lo sumo una unidad persistente)

Tomamos una sola cuadrícula $n \times m$ con $q = \min(H_3, \lfloor n/3 \rfloor)$ ternas. Como $H = 0$, sólo distribuimos $H_3$ y $V$.

- Si $m$ es par, (6) da $V_{\max} = (nm - 3 H_3 - \delta)/2 = \lfloor (nm - 3 H_3)/2 \rfloor \ge V$.
- Si $m$ es impar y $q = H_3$ ($H_3 < \lfloor n/3 \rfloor$), entonces $\delta = 0$ y $2p + \rho = n - 3 H_3$, de modo que (6) da $V_{\max} = (nm - 3 H_3 - (n - 3 H_3))/2 = n(m - 1)/2 = n\lfloor m/2 \rfloor \ge V$.
- Si $m$ es impar y $q = \lfloor n/3 \rfloor$, escribimos $s = n - 3q \in \{0, 1, 2\}$. La fórmula (6) da $V_{\max} = (nm - 3 H_3 - s - \delta)/2$. Como $nm - 3 H_3 \equiv s + \delta \pmod 2$:
  - si $s = 0$, $V_{\max} = \lfloor (nm - 3 H_3)/2 \rfloor \ge V$;
  - si $s = 1$ y $\delta = 0$, $nm - 3 H_3$ es impar y $V_{\max} = (nm - 3 H_3 - 1)/2 = \lfloor (nm - 3 H_3)/2 \rfloor \ge V$;
  - en los tres casos restantes ($(s,\delta) \in \{(1,1), (2,0), (2,1)\}$), $V_{\max}$ queda exactamente $1$ por debajo de $\lfloor (nm - 3 H_3)/2 \rfloor$. Si $V = V_{\max} + 1$, entonces $V \ge 1$ y $m \ge 3$ es impar, lo que fuerza $\operatorname{rk}(T) = 3$. Por el Lema 4 elegimos $G_T^0$ con $(0, m - 3, 0) \in G_T^0$. Como $s \ge 1$ y $H = 0$, la última columna $j = n - 1$ está libre de horizontales; reemplazamos en ella el patrón vertical por rebajas $a$ en la fila $0$ y en las filas impares $1, 3, \dots, m - 2$ (en total $(m + 1)/2$ verticales, sumando $+1$ a $V_{\max}$). La única celda con dos $a$ seguidas es $(n-1, 0)$, cuya altura es $(m - 2)a$ y cuya esquina $(W-1, (m-2)a - 1, a - 1)$ tiene sucesor inmediato en $+e_x$ dentro del bloque $(0, m - 3, 0) \in G_T^0$, manteniendo pureza y cierre.

### 4.3. Caso $H \ge 1$ (cubrimiento algebraico en tres ramas)

Si $m = 1$, entonces $V = 0$ y $3 H_3 + 2 H \le n$; una sola fila $n \times 1$ con $q = H_3$ ternas y $H$ pares basta. Suponemos ahora $m \ge 2$ y $H \ge 1$.

Sea $q_{\max} = \lfloor n/3 \rfloor$, $q_s = \min(H_3, q_{\max})$ y $P_s = P_{\text{una}}(m, q_s, H_3)$. Definimos la partición cóncava $(m_1, m_2, q_1, q_2, h_{3,1}, h_{3,2})$ que realiza $\Phi(n, m, H_3)$:

- Si $n$ es par y $H_3 \le K_n m$: $k = \lfloor (H_3 - 1)/(2m) \rfloor$, $q_2 = 2k$, $q_1 = 2k + 2$, $m_1 = \lceil (H_3 - 2km)/2 \rceil$, $m_2 = m - m_1$, $h_{3,1} = H_3 - m_2 q_2 = m_1 q_1 - \eta$ ($\eta \in \{0, 1\}$), $h_{3,2} = m_2 q_2$.
- Si $n$ es impar y $H_3 \le m$: $q_1 = 1$, $q_2 = 0$, $m_1 = m$, $m_2 = 0$, $h_{3,1} = H_3$, $h_{3,2} = 0$, $\eta = m - H_3$.
- Si $n$ es impar y $m < H_3 \le K_n m$: $k = \lfloor (H_3 - m - 1)/(2m) \rfloor$, $q_2 = 2k + 1$, $q_1 = 2k + 3$, $m_1 = \lceil (H_3 - q_2 m)/2 \rceil$, $m_2 = m - m_1$, $h_{3,1} = m_1 q_1 - \eta$ ($\eta \in \{0, 1\}$), $h_{3,2} = m_2 q_2$.
- En la cola $H_3 > K_n m$ (sólo existe cuando $n \equiv 1 \pmod 3$, pues $K_n = q_{\max} - 1$): $q_1 = q_{\max}$, $q_2 = q_{\max} - 1$, $m_1 = H_3 - q_2 m$, $m_2 = m - m_1$, $h_{3,1} = m_1 q_1$ ($\eta = 0$), $h_{3,2} = m_2 q_2$.

Ponemos $p_i = \lfloor (n - 3 q_i)/2 \rfloor$, $\rho_i = (n - 3 q_i) \bmod 2$ ($i = 1, 2$), $O_1 = p_1(m_1 \bmod 2) + \eta$, $O_2 = p_2(m_2 \bmod 2)$, $P_1 = m_1 p_1 + \eta$ y $P_2 = m_2 p_2$. Observamos que $P_1 + P_2 = \Phi(n, m, H_3) \ge H$ y $q_2 \le q_1 - 1 \le q_{\max} - 1$.

**Rama 1 ($H \le P_s$).** Usamos una sola cuadrícula $n \times m$ con $q = q_s$. Si $m$ es par, como $H \ge 1 \ge \delta$, (7) da $V_{\max} = (nm - 3 H_3 - 2H + \delta)/2 \ge \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$. Si $m$ es impar y $H \ge O = p_s + \delta$, (7) da $V_{\max} = (nm - 3 H_3 - 2H + \delta - \rho_s)/2$; cuando $\delta - \rho_s = -1$ ($\delta = 0, \rho_s = 1$), $nm - 3 H_3 - 2H \equiv (3q_s + 1) - 3q_s \equiv 1 \pmod 2$ es impar, así que $(nm - 3 H_3 - 2H - 1)/2 = \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$. Si $m$ es impar y $1 \le H < p_s + \delta$, (6) da $V_{\max} = (nm - 3 H_3 - 2p_s - \rho_s - \delta)/2$: si $q_s = H_3$ vale $\delta = 0$ y $V_{\max} = n\lfloor m/2 \rfloor \ge V$; si $q_s = q_{\max}$ entonces $2p_s + \rho_s = n - 3 q_{\max} \in \{0, 1, 2\}$, y en los tres casos (con $1 \le H \le p_s + \delta$) se verifica directamente $2p_s + \rho_s + \delta \le 2H + 1$ salvo $(2p_s + \rho_s, \delta, H) = (2, 1, 1)$ donde $nm - 3H_3 - 2H$ es impar y $(nm - 3H_3 - 3)/2 = \lfloor (nm - 3H_3 - 2)/2 \rfloor \ge V$.

**Rama 2 ($H > P_s$, $m_2 > 0$ y $H \ge O_1 + O_2$).** Usamos $\Gamma(m_1, m_2)$ con $q_1, h_{3,1}$ en la Cuadrícula 1 y $q_2, h_{3,2}$ en la Cuadrícula 2. Como $O_i \le P_i$ y $O_1 + O_2 \le H \le P_1 + P_2$, elegimos $h_1 = \min(P_1, H - O_2)$ y $h_2 = H - h_1$, que cumplen $O_1 \le h_1 \le P_1$ y $O_2 \le h_2 \le P_2$. Además $\rho_2 = 0$ en todos los casos, y $\rho_1 = 1$ únicamente en la cola (donde $\eta = 0$ y $n = 3 q_1 + 1$). En la Cuadrícula 2 todas las $q_2$ ternas son llenas ($r_k = m_2$, $\delta_2 = 0$), así que vale (7). En la Cuadrícula 1 distinguimos dos casos:

- Si $(m_1, \eta) = (1, 1)$ (entonces estamos fuera de la cola, luego $\rho_1 = 0$, $h_{3,1} = q_1 - 1 < q_1$ y $P_1 = O_1 = p_1 + 1 = h_1$): la Cuadrícula 1 tiene una sola fila, de modo que su capacidad vertical real es $V_1 = 0$, y $n m_1 - 3 h_{3,1} - 2 h_1 = n - 3(q_1 - 1) - 2(p_1 + 1) = 1$. Sumando $V_1 = 0$ y (7) en la Cuadrícula 2:
  $$V_1 + V_2 = 0 + \frac{n m_2 - 3 h_{3,2} - 2 h_2}{2} = \frac{n m - 3 H_3 - 2 H - 1}{2}.$$
  Como $n m - 3 H_3 - 2 H = 1 + (n m_2 - 3 h_{3,2} - 2 h_2)$ es impar (pues $n - 3 q_2 = 2 p_2$ es par), resulta $V_1 + V_2 = \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$, y asignamos $v_1 = 0, v_2 = V$.
- En todos los demás casos vale $q_1 \le h_{3,1}$ (pues $m_1 = 1, \eta = 0$ da $h_{3,1} = q_1$, y $m_1 \ge 2$ da $h_{3,1} = m_1 q_1 - \eta \ge 2 q_1 - 1 \ge q_1$), con $\delta_1 = \eta$. Sumando (7) en ambas cuadrículas:
  $$V_1 + V_2 = \frac{n m - 3 H_3 - 2 H + \eta - \rho_1 (m_1 \bmod 2)}{2}.$$
  Si $\rho_1(m_1 \bmod 2) = 1$, en la cola tenemos $nm - 3 H_3 = (3q_1 + 1)(m_1 + m_2) - 3(m_1 q_1 + m_2(q_1 - 1)) = m_1 + 4 m_2 \equiv 1 \pmod 2$, luego $V_1 + V_2 = \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$. En los demás casos $V_1 + V_2 \ge \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$. Repartimos $V = v_1 + v_2$ con $v_1 \le V_1$ y $v_2 \le V_2$.

Los números de ternas activas cumplen $q_1' + q_2' \le h_{3,1} + h_{3,2} = H_3 \le L_3(Q)$, $q_2' \le q_2 \le q_{\max} - 1$, y además $q_1' > q_2'$ siempre: en la cola $h_{3,1} = m_1 q_1$ activa las $q_1$ ternas ($q_1' = q_1 = q_2 + 1 > q_2'$); fuera de la cola $q_1 = q_2 + 2$, así que si $m_1 = 1$ vale $q_1' = q_1 - \eta \ge q_2 + 1 > q_2'$, y si $m_1 \ge 2$ vale $h_{3,1} = m_1 q_1 - \eta > m_1(q_1 - 1)$, que activa todas las $q_1$ ternas ($q_1' = q_1 > q_2 \ge q_2'$). Aplicamos el Lema 3 a $Q$ con $(q_1', q_2')$; si devuelve $\sigma = 2$, como $n - 3 q_2 \ge 3$ tenemos $p_2 \ge 1$ y colocamos un par en cols $(0, 1)$ de la Cuadrícula 2. Por el Lema 2, el ideal es cerrado, puro y tiene la serie exacta.

**Rama 3 ($H > P_s$ y no vale la Rama 2).** Afirmamos que en esta rama siempre valen: (i) $H_3 \le K_n m$ (por lo que $\rho_1 = 0$), (ii) $q_1 \le H_3$, (iii) $P_s \ge p_1$ (así $H \ge p_1 + 1 \ge p_1 + \delta_1$), y (iv) $H \le P_{\text{una}}(m, q_1, H_3)$. Con (i)–(iv), una sola cuadrícula $n \times m$ con $q = q_1$ cumple $h = H \ge O = p_1(m \bmod 2) + \delta_1$ y $\rho_1 = 0$, así que (7) da $V_{\max} = (nm - 3 H_3 - 2H + \delta_1)/2 \ge \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$.

*Verificación de (i)–(iv).*
- *(i) La cola nunca cae en la Rama 3:* si $H_3 > K_n m$, entonces $n = 3 q_{\max} + 1$, $q_1 = q_{\max} = q_s$, $p_1 = 0$, $\eta = 0$, $p_2 = 2$, $P_s = m - m_1 = m_2$ y $O_1 + O_2 = 2(m_2 \bmod 2)$. Si $m_2 = 0$, $P_s = 0 = \Phi(n, m, H_3)$; si $m_2 \ge 1$, $P_s = m_2 \ge 2(m_2 \bmod 2) - 1 = O_1 + O_2 - 1$, luego $H > P_s$ implica $H \ge O_1 + O_2$ (Rama 2).
- *(ii) $q_1 \le H_3$:* si $q_1 \ge 3$, $H_3 > (q_1 - 2)m \ge 2(q_1 - 2)$, luego $H_3 \ge q_1$; si $q_1 = 1$, $H_3 \ge 1$. Sólo falta $q_1 = 2$ con $H_3 = 1$ ($n$ par): entonces $q_s = 1$, $P_s = m(n-2)/2 - 1 \ge n - 3$ (pues $m \ge 2$), mientras $O_1 + O_2 = (n-6)/2 + 1 + (n/2)(m_2 \bmod 2) \le n - 2$, luego $H > P_s$ implica $H \ge O_1 + O_2$ (Rama 2).
- *(iii) $P_s \ge p_1$:* como $q_1 \le H_3$ y $q_1 \le K_n \le q_{\max}$, vale $q_s \ge q_1$. Si $q_s = q_1$, $P_s = m p_1 + (m q_1 - H_3) \ge m p_1 \ge p_1$. Si $q_s \ge q_1 + 1$, usando $H_3 \le m q_1$ y $p_1 = p_s + (3(q_s - q_1) + \rho_s)/2$:
  $$P_s - p_1 \ge m p_s + m(q_s - q_1) - p_1 = (m - 1) p_s + \left(m - \tfrac{3}{2}\right)(q_s - q_1) - \tfrac{\rho_s}{2} \ge 0 + \tfrac{1}{2} - \tfrac{1}{2} = 0.$$
- *(iv) $H \le P_{\text{una}}(m, q_1, H_3)$:* si $m_2 = 0$, entonces $P_{\text{una}}(m, q_1, H_3) = \Phi(n, m, H_3) \ge H$. Si $m_2 \ge 1$, estamos fuera de la Rama 2, luego $H \le O_1 + O_2 - 1$. Como $q_2 = q_1 - 2$ y ambos tienen $\rho_i = 0$, resulta $p_2 = p_1 + 3$ y $m q_1 - H_3 = 2 m_2 + \eta$. Por tanto:
  $$P_{\text{una}}(m, q_1, H_3) - (O_1 + O_2 - 1) \ge (m - 2)p_1 + \big(2 m_2 - 3(m_2 \bmod 2) + 1\big) \ge 0.$$

Esto completa la demostración del Teorema A. $\square$

---

## 5. Demostración del Teorema B: $(1,3) + (2,1) + (1,2)$ con $w \ge a$

Usamos **una sola cuadrícula** $n \times m$ con $w \ge a$. Escribimos $q = \lfloor m/3 \rfloor \ge 1$, $d = m \bmod 3 \in \{0, 1, 2\}$, $p = \lfloor n/2 \rfloor$ y $\epsilon = n \bmod 2 \in \{0, 1\}$.

### 5.1. Geometría de rebajas, validez en ambos regímenes de pesos y cara heredada

Agrupamos las primeras $2p$ columnas en $p$ pares $(2k, 2k+1)$ ($0 \le k < p$), y dejamos la columna $n - 1$ suelta si $\epsilon = 1$.

1. **Bloques horizontales:** en el par $k$ ponemos $r_k \in [0, m]$ bloques $(w, 0)$ en las $r_k$ filas inferiores, con $r_0 \ge r_1 \ge \cdots \ge r_{p-1} \ge 0$. Opcionalmente, cuando $\epsilon = 1$ y $r_{p-1} \ge 1$, ponemos un bloque extra $ew = 1$ de tipo $(w, 0)$ en la última fila $i = m - 1$, columnas $(n - 2, n - 1)$ (total $\sum r_k + ew = H$).
2. **Alturas efectivas verticales:** llamamos $l_k = m - r_k$ al prefijo libre del par $k$. En la columna $2k$, la altura efectiva es $E_{2k} = l_k$. En la columna $2k + 1$, si $r_k \ge 1$ y no ocurre $(ew = 1, k = p - 1, r_{p-1} = 1)$, la fila $l_k$ tiene rebaja $0$ (derecha de $(w, 0)$), que sirve de cero final para los bloques verticales: la altura efectiva es $E_{2k+1} = l_k + 1$; en otro caso $E_{2k+1} = l_k$. Si $\epsilon = 1$, $E_{n-1} = m$. Llamando $s_{\text{zb}}$ al número de pares que ganan el $+1$, vale la identidad exacta
   $$\sum_{j=0}^{n-1} E_j = n m - 2 H + s_{\text{zb}} + 2\cdot ew.\tag{8}$$
3. **Bloques verticales:** en cada columna $j$ elegimos $c_j \in [0, M_j]$ donde $M_j = \lfloor E_j/3 \rfloor$, con $\sum_{j=0}^{n-1} c_j = V_3$, y $v_j \in [0, v_j^{\max}]$ donde $v_j^{\max} = \lfloor (E_j - 3 c_j)/2 \rfloor$, con $\sum_{j=0}^{n-1} v_j = V$. Colocamos desde la fila $0$ primero $c_j$ bloques $(2a, a, 0)^{\mathsf{T}}$ (así $d_{j, 3b} = 2a$ para $0 \le b < c_j$) y luego $v_j$ bloques $(a, 0)^{\mathsf{T}}$.

**Condición exacta de cierre y pureza para todo $w \ge a$.**

- *Monotonía vertical y pureza vertical:* cada $2a$ tiene debajo $a$, cada $a$ tiene debajo $0$, y si la fila $m - 1$ de la columna $n - 2$ lleva $w$ ($ew = 1$), la fila $m - 2$ lleva $0$ ($0 - w \le a$). En la columna $2k$, arriba de $w$ hay $0$ ($0 - w \le a$).
- *Monotonía horizontal:* la única rebaja que puede superar $w$ es $2a$ (cuando $a \le w < 2a$). Para que $d_{j-1, 3b} - d_{j, 3b} = 2a - d_{j, 3b} \le w$ valga para todo $w \ge a$, basta que $d_{j, 3b} \ge a$ siempre que $b < c_{j-1}$. Esto se cumple automáticamente si exigimos la **regla limpia de saltos**:
  - para todo $1 \le j < n$, $c_{j-1} - c_j \le 1$;
  - si $c_{j-1} = c_j + 1$, en la fila $3 c_j$ de la columna $j$ hay una rebaja $w$ o bien $v_j \ge 1$ (que pone rebaja $a$ en la fila $3 c_j$).
  Llamamos $\operatorname{req}(c)$ a la cantidad de columnas $j$ con $c_{j-1} = c_j + 1$ que requieren $v_j \ge 1$. Si $\operatorname{req}(c) \le V \le V_{\max}(c) := \sum_{j=0}^{n-1} v_j^{\max}$ y cada columna requerida cumple $v_j^{\max} \ge 1$, asignamos $v_j \ge 1$ a esas columnas y repartimos el resto de $V$ libremente.
- *Pureza de los horizontales y borde $G_Q$:* cada $w$ en $(2k, i)$ tiene $0$ a su derecha, salvo cuando $ew = 1$ en la celda $(n - 3, m - 1)$, que tiene $w$ a su derecha en $(n - 2, m - 1)$. Allí $h_{n-2, m-1} = 0$ (celda vacía) y $h_{n-3, m-1} = w$; la esquina $((n-2)w - 1, w - 1, A - 1)$ tiene sucesor en $+e_z$ dentro de $G_Q + A e_z$ si y sólo si $(n - 3, 0, 0) \in G_Q^0$. Como sólo usaremos $ew = 1$ cuando $n \ge 3$ es impar y $H \ge 2$, vale $\operatorname{rk}(Q) = 3$, y el Lema 4 provee $G_Q^0$ con $(n - 3, 0, 0) \in G_Q^0$. En la fila $m - 1$, toda columna $j \le n - 3$ tiene rebaja $\le w$, y $G_Q^0$ no tiene puntos con $x_0 \ge n - 2$; por tanto $G_Q + A e_z$ cierra siempre.
- *Borde $G_T$:* en la columna $n - 1$ no hay rebajas $w$, y las únicas rebajas $2a$ están en las filas $3b$ ($0 \le b < c_{n-1}$). Como $c_{n-1} \le \min(V_3, q) \le \min(L_3(T), \lfloor m/3 \rfloor)$, si $m \ge 4$ (así $\operatorname{rk}(T) = 3$) aplicamos el Lema 3 a $T$ con $(q_1, q_2) = (c_{n-1}, 0)$ (y permutación $x_0 \leftrightarrow z_0$) para que $G_T^0$ evite $(0, m - 3 - 3b, 3b)$; si $m = 3$, $G_T^0 = \emptyset$ cierra trivialmente.
- *Cara heredada de COLORES.md:* todas las rebajas sólo disminuyen la altura de la cuadrícula central respecto de $\mathcal{C}_{n,m}(w,a)$, y las piezas exteriores no cambian de grado. Por tanto el ideal resultante satisface exactamente el invariante de proyección en $(z,y)$ de [la inducción por colores](COLORES.md) para todas las fusiones disjuntas de la palabra $[a^m, w^n]$.

### 5.2. Capacidad $V_3$, emparejamiento óptimo y el lema de ordenamiento

**Lema 5 (Capacidad exacta de un par).** Para un par con $r \in [0, m]$ horizontales (con $+1$ activo si $r \ge 1$), la capacidad $C(r) = M_{2k} + M_{2k+1}$ viene dada por la fórmula unificada
$$C(r) = 2q - \left\lceil \frac{2 \max(0, r - d)}{3} \right\rceil.\tag{9}$$

*Demostración.* Si $r = 0$, $C(0) = 2\lfloor m/3 \rfloor = 2q$. Si $1 \le r \le d$, entonces $m - r \in [3q, 3q + 1]$, así que $M_{2k} = M_{2k+1} = q$ y $C(r) = 2q$. Si $r > d$, escribimos $r - d = 3t + u$ con $u \in \{0, 1, 2\}$; entonces $m - r = 3(q - t) - u$, dando $(M_{2k}, M_{2k+1}) = (q-t, q-t)$ para $u = 0$, $(q-t-1, q-t)$ para $u = 1$, y $(q-t-1, q-t-1)$ para $u = 2$. En los tres casos la pérdida es $2t + u = \lceil 2(3t+u)/3 \rceil$. $\square$

**Lema 6 (División de pares activos y lema de ordenamiento).** Supongamos dados $s \le p$ pares activos con alturas $(l_k, l_k + 1)$ ($0 \le k < s$, con $l_0 \le \cdots \le l_{s-1}$), sumas de par no decrecientes $0 \le S_0 \le \cdots \le S_{s-1}$ con $S_k \le C_k = M_{2k} + M_{2k+1}$, y en las $n' = n - 2s$ columnas restantes (de altura $m$) un vector no decreciente $c_{2s} \le \cdots \le c_{n-1} \le q$. En cada par activo $k$, escribiendo $u = \lfloor S_k/2 \rfloor$, asignamos:

- si $S_k = 2u$ es par: $(c_{2k}, c_{2k+1}) = (u, u)$ (exactamente $1$ resto impar);
- si $S_k = 2u + 1$ es impar: $(c_{2k}, c_{2k+1}) = (u, u + 1)$ si $u \equiv l_k \pmod 2$, y $(u + 1, u)$ si $u \not\equiv l_k \pmod 2$ (exactamente $0$ restos impares).

Entonces:
1. $0 \le c_j \le M_j$ para todo $j$, $c_{j-1} - c_j \le 1$ para todo $1 \le j < 2s$, y toda columna $j < 2s$ con salto $c_{j-1} = c_j + 1$ cumple $v_j^{\max} \ge 1$.
2. Si además $c_{2s-1} \le c_{2s}$ (sin salto en la frontera $2s$) y $M_0 \le \cdots \le M_{n-1}$ (o bien todo $c_j \le \min_i M_i$), entonces el vector ordenado $c^{\text{ord}} = \operatorname{sort}(c)$ satisface $c^{\text{ord}}_j \le M_j$, $\operatorname{req}(c^{\text{ord}}) = 0$, y
   $$V_{\max}(c^{\text{ord}}) \ge \operatorname{req}(c).\tag{10}$$
   En consecuencia, siempre que $V_{\max}(c) \ge V$, o bien $c$ cumple $\operatorname{req}(c) \le V \le V_{\max}(c)$, o bien $V < \operatorname{req}(c)$ y entonces $c^{\text{ord}}$ cumple $0 = \operatorname{req}(c^{\text{ord}}) \le V < \operatorname{req}(c) \le V_{\max}(c^{\text{ord}})$.

*Demostración.*
(1) Si $S_k = 2u + 1$ y $u \not\equiv l_k \pmod 2$, no puede ser $u = M_{2k}$ con $M_{2k+1} = M_{2k} + 1$, pues esto forzaría $l_k = 3 M_{2k} + 2 \equiv M_{2k} = u \pmod 2$. Por tanto $u + 1 \le M_{2k}$, el par $(u+1, u)$ es válido, y $E_{2k+1} - 3u = l_k + 1 - 3u \ge 4$, dando $v_{2k+1}^{\max} \ge 2 \ge 1$. Entre pares consecutivos $k, k+1$, como $u_k \le u_{k+1}$, sólo hay salto si $u_k = u_{k+1}$, $c_{2k+1} = u_k + 1$ y $c_{2k+2} = u_k$ (ambos pares de suma $2u_k + 1$ en orden $(u_k, u_k + 1)$); allí $l_{k+1} - 3 u_k$ es par y no puede ser $0$ (pues $C_{k+1} \ge 2 u_k + 1$ implica $l_{k+1} \ge 3 u_k + 2$), luego $l_{k+1} - 3 u_k \ge 2$ y $v_{2k+2}^{\max} \ge 1$.

(2) Agrupamos los pares activos según $u = \lfloor S_k/2 \rfloor$ en bloques de nivel $B_u$. Entre bloques distintos no hay saltos. Dentro de $B_u$, tras un prefijo de pares $(u, u)$ vienen $t_u$ pares de suma $2u + 1$, cada uno igual a $(u, u+1)$ o $(u+1, u)$. Así los saltos de $c$ dentro de $B_u$ ocurren únicamente en esos $2 t_u$ lugares y cada salto aterriza en uno de sus $t_u$ valores $u$; luego el número de saltos en $B_u$ es a lo sumo $t_u$. Al ordenar $c$ en $c^{\text{ord}}$ (lo que preserva $c^{\text{ord}}_j \le M_j$ porque $M$ es no decreciente o $c_j \le \min M_i$, y sólo reordena los $2t_u$ lugares de cada bloque porque $c_{2s-1} \le c_{2s}$), cada uno de los $t_u$ valores $u$ de esos $2 t_u$ lugares queda en una columna de altura $E_j \ge 3u + 2$ (pues $C_k \ge 2u + 1$ fuerza $l_k \ge 3u + 2$), aportando $\lfloor (E_j - 3u)/2 \rfloor \ge 1$ a $V_{\max}(c^{\text{ord}})$. Sumando en $u$ resulta $V_{\max}(c^{\text{ord}}) \ge \sum_u t_u \ge \operatorname{req}(c)$. $\square$

### 5.3. Cierre en cinco ramas para todo $(n, m, H, V_3, V)$

Definimos $\Delta = nm - 2H - 3 V_3 - 2V \ge 0$ y $\operatorname{imp}(c) = \#\{j : E_j - 3 c_j \text{ impar}\}$. Por (8) y el hecho de que $V_{\max}(c) = (\sum E_j - 3 V_3 - \operatorname{imp}(c))/2$, tenemos la equivalencia exacta (ambos lados con la misma paridad):
$$V_{\max}(c) \ge V \iff \operatorname{imp}(c) \le \Delta + s_{\text{zb}} + 2\cdot ew.\tag{11}$$
Además, de (4) y $V \le \Phi(m, n, V_3)$ se sigue $2V \le nm - 3 V_3 - \omega(m, n, V_3)$, luego
$$\Delta + s_{\text{zb}} \ge \omega(m, n, V_3) - 2 H + s_{\text{zb}}.\tag{12}$$

Si **$H = 0$**, ponemos $r = 0$, $ew = 0$ y tomamos en las $n$ columnas el vector no decreciente óptimo que alcanza $\Phi(m, n, V_3) \ge V$ con $0$ saltos. Suponemos ahora $H \ge 1$ (luego $n \ge 2, p \ge 1$).

**Observación clave cuando $s = p$ (todos los pares activos, $r_k \ge 1$).** Asignando $c_{n-1} = \min(q, V_3)$ si $\epsilon = 1$, distribuyendo $A = V_3 - \epsilon c_{n-1}$ en sumas de par no decrecientes $S_0 \le \cdots \le S_{p-1} \le C_k$ (posible en cuanto $\sum C_k + \epsilon q \ge V_3$), y aplicando el Lema 6:
- No hay salto en la frontera $2p$ (si $V_3 < q$, $A = 0$; si $V_3 \ge q$, $c_{n-1} = q \ge M_{2p-1} \ge c_{2p-1}$).
- Si $ew = 0$, $s_{\text{zb}} = p$ y cada par aporta $\le 1$ resto impar (y la columna suelta $\le \epsilon$), luego $\operatorname{imp}(c) \le p + \epsilon \le p + 1$. Si $\Delta \ge 1$ esto es $\le \Delta + p$; si $\Delta = 0$, la paridad $\operatorname{imp}(c) \equiv p \pmod 2$ fuerza $\operatorname{imp}(c) \le p = \Delta + p$.
- Si $ew = 1$ ($\epsilon = 1$): como veremos en la Rama B4, $ew = 1$ se activa únicamente cuando $V_3$ satura la capacidad total $\sum_{j=0}^{n-1} M_j$, por lo que $c_j = M_j$ en todas las columnas (vector no decreciente sin saltos, con $S_{p-1} = 2q$ par). Si el último par conserva $+1$, $s_{\text{zb}} + 2 = p + 2 > p + 1 \ge \operatorname{imp}(c)$. Si el último par pierde $+1$ (es decir $r_{p-1} = 1$ y $d = 1$), $s_{\text{zb}} + 2 = p + 1$, el último par tiene alturas $(3q, 3q)$ con $c_{2p-2} = c_{2p-1} = q$ ($0$ restos impares), dando $\operatorname{imp}(c) \le (p - 1) + 0 + 1 = p < p + 1 \le \Delta + p + 1$.

Por tanto, **toda elección con $s = p$, $M$ no decreciente (o $c_j \le \min M_i$) y capacidad $\ge V_3$ cierra automáticamente por (11) y el Lema 6**. Sólo falta construir $(ew, r)$ y verificar la capacidad $V_3$ (y el caso $s < p$) en cinco ramas:

1. **Rama B1 ($d = 0$ y $H \ge 3p$).** Tomamos $ew = 0$, arrancamos con $r_k = 3$ en todos los $p$ pares y repartimos $H - 3p$ en bloques de $3$ (hasta $m$) más a lo sumo un resto $H \bmod 3$ en un par. Así $s = p$, a lo sumo un par tiene $r_k \not\equiv 0 \pmod 3$ (luego a lo sumo uno tiene $l_k \equiv 2 \pmod 3$ y $M$ es no decreciente), y por (9) la capacidad es $n q - \lceil 2H/3 \rceil \ge V_3$ (pues $3 V_3 + 2H \le 3nq$). Cierra por $s = p$.

2. **Rama B2 ($d = 0$, $H < 3p$, $m$ impar y $V_3 < n'_{\text{pack}} := n - 2\lceil H/m \rceil$).** Tomamos $ew = 0$. Si $H < p$ ponemos $r = (1^H, 0^{p-H})$ ($s = H$, $n' = n - 2H$). Si $p \le H < 3p$, arrancamos con $r_k = 1$ en los $p$ pares y sumamos de a $2$ (y un $1$ si $H - p$ es impar) hasta completar $H$ ($s = p$).
   - Comprobamos que la capacidad es $\ge V_3$ y que $c_j \le \min M_i$ (para el Lema 6): como $m = 3q$ es impar, $q$ es impar. Si $q = 1$ ($m = 3$), entonces $V_3 \le L_3(T) \le 1$, luego $V_3 = 1$; para $H < 3p$ con $3 + 2H \le 3n$ la capacidad es $n - H \ge 1$ (si $H < p$) o $n - \lceil (H+p)/2 \rceil \ge 1$ (si $p \le H < 3p$, pues la igualdad a $0$ exige $n = 2p, H = 3p - 1$, que viola $3 + 2H \le 6p$), y $c = (0,\dots,0,1)$ ya está ordenado. Si $q \ge 3$, todo $r_k \le 3$ da $M_j \ge q - 1 \ge 2$, la capacidad es al menos $nq - \lceil (H+p)/2 \rceil \ge nq - n \ge 2n > n'_{\text{pack}} > V_3$. Si $s = p$, como $A = V_3 - \epsilon \min(q, V_3) < 2p$, cada par recibe $S_k \le 2$ y toda entrada de $c_{\text{act}}$ es $\le 1 < 2 \le M_j$ (y $c_{n-1} \in \{V_3, q\}$ si $\epsilon = 1$, por lo que $\operatorname{sort}(c)$ sólo reordena $c_{\text{act}}$), cerrando por $s = p$. Si $s = H < p$, ponemos $B = \min(V_3, q n')$ y $A = V_3 - B$ (mismo argumento para $c_{\text{act}} \le 1 < 2$, y $c_{2s-1} \le c_{2s}$): si $V_3 \le n'$, entonces $A = 0$, $\operatorname{imp}(c) = s + (n' - V_3) = n - V_3 - s = \omega(m, n, V_3) - s \le \Delta + s$ por (12); si $V_3 > n'$, entonces $B \in [n', q n']$ da $\operatorname{imp}_{\text{inact}}(B) \le 1$ (y $0$ si $B = q n'$), luego $\operatorname{imp}(c) \le s + 1$, que cumple (11) por paridad.

3. **Rama B3 ($d = 0$, $H < 3p$, fuera de la Rama B2).** Tomamos $ew = 0$ y empaquetamos $H$ en múltiplos de $3$ (hasta $m$) con a lo sumo un resto $H \bmod 3$, dejando $s = \lceil H/m \rceil \le p$ pares activos. Por (9) la capacidad es $nq - \lceil 2H/3 \rceil \ge V_3$, y $M$ es no decreciente (a lo sumo un par con $r_k \not\equiv 0 \pmod 3$). Si $s = p$, la rama cierra directamente por la observación clave $s = p$. Si $s < p$, quedan $n' = n - 2s \ge 2$ columnas inactivas de altura $m$. Ponemos $B = \min(V_3, q n')$ y $A = V_3 - B$ (así $c_{2s-1} = 0$ o $c_{2s} = q \ge c_{2s-1}$, sin salto en la frontera). Como $d = 0$, $q$ y $m$ tienen la misma paridad, luego $K_m = q$. Si $m$ es par, $\operatorname{imp}_{\text{inact}}(B) \le 1$ para todo $B \in [0, q n']$. Si $m$ es impar, al estar fuera de la Rama B2 vale $V_3 \ge n'$, luego $B \in [n', q n']$ y también $\operatorname{imp}_{\text{inact}}(B) \le 1$ (y $0$ si $B = q n'$). En ambos casos $\operatorname{imp}(c) \le s + 1$ (y $\le s$ si $B = q n'$), que satisface (11) por paridad.

4. **Rama B4 ($d \in \{1, 2\}$ y $H \ge p$).** Sea $R = \max(0, H - pd)$. Tomamos $ew = 1$ únicamente si $\epsilon = 1$, $R \ge 1$ y $V_3 > n q - \lceil 2R/3 \rceil$; en otro caso $ew = 0$. Comprobamos la capacidad: como $3 V_3 + 2H \le 3nq + (2p + \epsilon)d$, para $R = 0$ basta $nq \ge V_3$, y para $R \ge 1$ vale $3 V_3 \le 3nq - 2R + \epsilon d$. Cuando $\epsilon = 0$, $V_3 \le nq - \lceil 2R/3 \rceil$. Cuando $\epsilon = 1$ y $V_3 > nq - \lceil 2R/3 \rceil$, necesariamente $(d, R \bmod 3) \in \{(1, 2), (2, 1), (2, 2)\}$, y en los tres casos la cota $3 V_3 \le 3nq - 2R + d$ fuerza la igualdad exacta $V_3 = nq - \lceil 2R/3 \rceil + 1 = nq - \lceil 2(R - 1)/3 \rceil$; además $H = pd + R \ge p + 1 \ge 2$, así que con $ew = 1$ tenemos $H_{\text{eff}} = H - 1 \ge pd \ge p$ y $R' = R - 1 \ge 0$. Asignamos $r_k \ge 1$ a los $p$ pares (hasta $d$ en cada uno) y repartimos $R'$ en bloques de $3$ más a lo sumo un resto. Así $s = p$, $M$ es no decreciente (si $ew = 1$ y $r_{p-1} = 1$, entonces $d = 1$ y $E_{2p-1} = 3q$ conserva $M_{2p-1} = q$), y la capacidad es $nq - \lceil 2R'/3 \rceil$, que iguala exactamente $V_3$ cuando $ew = 1$ y es $\ge V_3$ cuando $ew = 0$. Cierra por $s = p$.

5. **Rama B5 ($d \in \{1, 2\}$ y $1 \le H < p$).** Tomamos $ew = 0$ y $r = (1^H, 0^{p-H})$, con $s = H$ pares activos de alturas $(m - 1, m)$ (capacidad $C_k = 2q$ cada uno; $M$ es no decreciente) y $n' = n - 2s \ge 1$ columnas inactivas de altura $m$. Sea $A^* = s \cdot \min(2q, 2 K_m + 1)$. Dividimos $V_3 = A + B$ en cuatro tramos:
   - *Tramo 1 ($V_3 \le K_m n'$):* $A = 0$, $B = V_3$. No hay salto en $2s$ ($c_{2s-1} = 0$). Si $m$ es impar y $V_3 < n'$, $\operatorname{imp}(c) = s + (n' - V_3) = n - V_3 - s = \omega(m, n, V_3) - s \le \Delta + s$ por (12). En otro caso $\operatorname{imp}_{\text{inact}}(B) \le 1$, luego $\operatorname{imp}(c) \le s + 1$, que cumple (11) por paridad.
   - *Tramo 2 ($K_m n' < V_3 \le K_m n' + A^*$):* $B = K_m n'$, $A = V_3 - B$ (tope $\min(2q, 2K_m + 1)$ por par). Todas las columnas inactivas valen $K_m$, luego $\operatorname{imp}_{\text{inact}}(B) = 0$ y $\operatorname{imp}(c) \le s \le \Delta + s$. Comprobamos $c_{2s-1} \le K_m = c_{2s}$: si $K_m = q$ es obvio; si $K_m = q - 1$, entonces $q \not\equiv m \pmod 2$, de modo que un par activo con $S_k = 2q - 1$ ($u = q - 1, l_k = m - 1 \not\equiv u \pmod 2$) elige $(q, q - 1)$, dando $c_{2s-1} = q - 1 = K_m$.
   - *Tramo 3 ($K_m n' + A^* < V_3 \le q n' + A^*$):* sólo existe cuando $K_m = q - 1$, en cuyo caso $A^* = s(2q - 1)$. Ponemos $A = s(2q - 1)$ y $B = V_3 - A \in ((q-1)n', q n']$. Cada par activo tiene $S_k = 2q - 1$ en orden $(q, q - 1)$, con $0$ restos impares y $c_{2s-1} = q - 1 \le c_{2s}$. Por tanto
     $$\operatorname{imp}(c) = 0 + \big(B - (q - 1)n'\big) = V_3 - s(2q - 1) - (q - 1)(n - 2s) = V_3 - (q - 1)n - s = \omega(m, n, V_3) - s \le \Delta + s$$
     por (12).
   - *Tramo 4 ($V_3 > q n' + A^*$):* sólo existe cuando $K_m = q - 1$, con $V_3 = nq - s + t$ ($1 \le t \le s$). Ponemos $B = q n'$ ($c_{2s} = q \ge c_{2s-1}$, con $n'$ restos impares) y $A = s(2q - 1) + t$ ($t$ pares con $S_k = 2q$ y $1$ resto impar; $s - t$ pares con $S_k = 2q - 1$ y $0$ restos impares). Resulta
     $$\operatorname{imp}(c) = t + n' = (V_3 - nq + s) + (n - 2s) = V_3 - (q - 1)n - s = \omega(m, n, V_3) - s \le \Delta + s.$$

En las cinco ramas se cumplen (11) y las hipótesis del Lema 6. Esto completa la demostración del Teorema B. $\square$

---

## 6. Control computacional, revisión independiente y obstrucciones

El programa [control_tres_mas_uno.py](control_tres_mas_uno.py) implementa todas las piezas anteriores y construye ideales 3D completos sobre 24 espacios lineales reales (incluyendo el contraejemplo $6 \times 2$ de cuadrícula única, $\mathrm{AG}(2,3)$, subconjuntos de $\mathrm{AG}(2,4)$ y $\mathrm{PG}(2,3)$ que activan $\sigma = 2$ y el TVI discreto con $r^* = 1$, el caso $(m_1, \eta) = (1, 1)$ con $V = 1$, casos forzados de unidad persistente en $G_T^0$ y en $G_Q^0$ —incluido $ew = 1, r_{p-1} = 1$ sobre Fano—, casos de rango $2$, Rama B3 con $s = p$ y $n' \in \{0, 1\}$, casos con saltos $c_{j-1} = c_j + 1$ en el régimen $a < w < 2a$, y casos que activan el respaldo ordenado $c^{\text{ord}}$). Verifica cierre por divisores, pureza en grado $M - 3$, serie de Hilbert exacta por incidencias reales y, en todos los casos del Teorema B, la cara heredada de [COLORES.md](COLORES.md). En total se verificaron **52 ideales 3D completos** y **70.197 monomios**, cubriendo todas las ramas de los Teoremas A y B y todos los casos del Lema de Dos Caras.

Desde `$R`, con un núcleo y tope interno de 90 segundos, se reproduce con:

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-tres-uno -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_tres_mas_uno.py
```

La [revisión independiente](REVISION_TRES_MAS_UNO.md) (realizada por otra instancia sin leer `control_tres_mas_uno.py`) detectó dos errores en fórmulas locales del borrador inicial —el caso $(m_1, \eta) = (1, 1)$ de la Rama 2 y el subcaso $s = p$ de la Rama B3— junto con cinco precisiones menores, todos corregidos en esta versión, y verificó independientemente 82 ideales 3D completos (289.123 monomios), 170 matroides reales para los Lemas 3 y 4 y 82.934 configuraciones aritméticas extremales.

**Obstrucción registrada para combinar $(3,1)$ y $(1,3)$ a la vez.** Si se intenta meter simultáneamente bloques $(3,1)$ y $(1,3)$ en una misma cuadrícula al borde de saturación (por ejemplo $n = 20, m = 60, H_3 = 59, V_3 = 341$), existe una obstrucción de coloración módulo $3$ para embaldosar con triminós $3 \times 1$ y $1 \times 3$ disjuntos. La extensión simultánea a todas las rectas mixtas de hasta cuatro puntos (incluyendo $(3,1)$, $(2,2)$ y $(1,3)$ juntos) requerirá o bien técnicas de borde/persistencia, o bien repartos en ejes múltiples que rompan esa obstrucción.
