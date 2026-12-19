# Inducción en $n$ para la mezcla

12 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

Actualización de Codex del 13 de diciembre de 2026. Ningún humano revisó este texto.

## Resultados

Seguimos el marco de [MEZCLA.md](MEZCLA.md): rectas mixtas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$, con $H_3 \ge 1$ y $C \ge 1$. El vector es $(n, m, H_3, C, H, V)$. **Esta nota no prueba Stanley para la mezcla con todo $m$.** Prueba el caso $m \le 12$, con $Q$ pavimento y todo $n$. Aquí $Q$ pavimento pide rectas de $Q$ con a lo sumo tres puntos (MEZCLA, §5).

- **Lema 1 (región).** El vector de una configuración cae en una región $R_m(n)$. Seis cotas agregadas la definen (§1).
- **Lema 2 (anteponer).** Ponemos a la izquierda una terna, un par o una columna nula. La cuadrícula sigue relajada (§2).
- **Lema 3 (reducción).** Sea $n \ge 2m + 4$. Todo vector de $R_m(n)$ baja a $R_m(n - k)$, con $k \le 3$. Basta quitar una terna, un par o una columna (§3).
- **Teorema 4 (asistido por cómputo).** Sea $2 \le m \le 12$ y $Q$ pavimento: sus rectas tienen a lo sumo tres puntos. Las rectas mixtas son $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$, con $H_3 \ge 1$ y $C \ge 1$. Entonces la mezcla cumple Stanley para todo $n$ y todo $w \ge a$. La base $n \le 2m + 3$ es un cómputo con testigos controlados. Con $m = 9$, la base excluye $v_5$. Con $m = 10$, excluye los dos vectores del Lema 6. Con $m = 11$, excluye doce vectores de los Lemas 6 y 7. Otros dos vectores de $m = 11$ usan un eje partido. Con $m = 12$, excluye ocho vectores del Lema 6, con $n = 25$ (§4).
- **Lema 5 (un vector no realizable).** El vector $v_5 = (10, 9, 7, 17, 0, 0)$ está en $R_9(10)$. Ninguna configuración lo tiene. La prueba es a mano. z3 no le halla cuadrícula relajada (§4).
- **Lema 6 (carga justa).** Sea una configuración con carga $nm$ y $V = 0$. Cada $h_{3,t}$ tiene la paridad de $n$. Así ninguna configuración tiene $(19, 10, 54, 5, 4, 0)$ ni $(19, 10, 54, 6, 2, 0)$. Los dos están en $R_{10}(19)$ (§4).
- **Lema 7 (cota por punto de $Q$).** Las rectas mixtas por un punto $q \in Q$ son disjuntas fuera de $q$. Eso da dos cotas por punto: una en $T$ y otra en $Q$. Sumadas sobre $q$, dan las cotas (e) y (d). Por punto y en enteros, son más fuertes. Así ninguna configuración tiene 375 vectores de $R_{11}(10)$, según la revisión. Cinco de ellos no tienen cuadrícula relajada (§4).
- **Lema 8 (el Lema 6 y el paso).** Si el Lema 6 descarta el vector reducido del Lema 3, descarta también el original. Así el paso puede llegar a vectores del Lema 6 sin romper la inducción (§4).
- **Lema 9 (pares libres).** Los pares de $Q$ en rectas sin puntos de $T$ forman un grafo simple. Sus grados salen de los datos del Lema 7. Así la sucesión de grados es gráfica. Eso descarta $(12, 13, 10, 31, 1, 0)$, que cumple la cota (g) (§4).
- **Dos vectores realizables sin cuadrícula relajada.** Hay configuraciones con los vectores $v_A = (12, 11, 12, 24, 0, 0)$ y $v_B = (12, 11, 10, 25, 0, 1)$. Un programa las controla. z3 no halla cuadrícula relajada para ellos. Sí halla un eje partido. Su cuadrícula 2 no tiene $2w$ abajo. Así sirve para todo $Q$ (§4).
- **Tres vectores realizables con $m = 13$ (comprobado).** Los tres huecos de la base con $m = 13$ son realizables. [segmentos/realizables_m13.py](segmentos/realizables_m13.py) da una configuración con cada uno. La controla sin SAT ni z3. z3 no les halla cuadrícula relajada ni eje partido con $\sigma = 0$. Con unidades de $G_T^0$, por (R3″), sí la halla. El [lema de la cara reservada](CARA_RESERVADA.md) da esas unidades (§5).
- El Teorema 4 contiene el Teorema 8 de MEZCLA. Contiene también la parte del Teorema 7 con $Q$ pavimento. Da otra prueba del caso $m = 2$.
- **Lo que falta.** Todo $m$. La base crece con $m$, y la reducción falla en el cono $n \le 2m + 3$. Con $9 \le m \le 12$, la región tiene vectores sin cuadrícula relajada. Con $m = 11$, dos de ellos son realizables. Con $m = 13$, tres vectores realizables necesitan la clase con (R3″) entre las clases ensayadas (§5).
- **Paquete.** [paquete/PAQUETE.md](paquete/PAQUETE.md) resume el Teorema 4 para un lector humano. Trae un verificador mínimo de la base, sin z3.
- **Revisión.** [REVISION_INDUCCION.md](REVISION_INDUCCION.md). Ronda 1, con $m \le 6$: sin errores; arreglos aplicados. Ronda 2, con la base por bloques y $m \in \{7, 8\}$: sin errores; arreglos aplicados. Ronda 3, con el Lema 5 y $m = 9$: sin errores; arreglos aplicados. Ronda 4, con el Lema 6 y $m = 10$: sin errores; arreglos aplicados. Ronda 5, con el Lema 7, el eje partido y $m = 11$: sin errores; arreglos aplicados. Ronda 6, con el Lema 8 y $m = 12$: sin errores; arreglos aplicados. Ronda 8, con el Lema 9: sin errores; arreglos aplicados. Ronda 9, con las tres configuraciones de $m = 13$: las tres pasan. Las rondas no cubren la base con $m = 13$. Los intentos de la §5 con filas y facetas no tienen cómputo de la revisión.

## 1. La región

Sea $h_3^{\max}(n, m, C, V)$ el máximo de $\sum_t \lfloor (n - 2c_t - v_t)/3 \rfloor$. Corre sobre enteros $c_t, v_t \ge 0$, con $t = 1, \dots, m$, que cumplen:

$$\textstyle\sum_t c_t = 2C, \qquad \sum_t v_t = 2V, \qquad c_t + v_t \le m - 1, \qquad 2c_t + v_t \le n.$$

Si no hay tales enteros, $h_3^{\max}$ no está definido. La **carga** del vector es $3H_3 + 4C + 2H + 2V$. La **región** $R_m(n)$ reúne los vectores que cumplen:

- (a) $n \ge 4$, $H_3 \ge 1$, $C \ge 1$, $H \ge 0$ y $V \ge 0$;
- (b) $C + V \le \binom{m}{2}$;
- (c) $2C + V \le n \lfloor m/2 \rfloor$;
- (d) $3H_3 + C + H \le \binom{n}{2}$;
- (e) la carga es $\le nm$;
- (f) $h_3^{\max}(n, m, C, V)$ está definido y vale $\ge H_3$.

**Lema 1.** Sea una configuración de rango tres con $H_3 \ge 1$ y $C \ge 1$. Su vector está en $R_m(n)$.

*Prueba.*

- (a) Sea $n = 3$. Entonces $Q$ está en la recta $(3,1)$. Una recta $(2,2)$ compartiría con ella dos puntos. Así $n \ge 4$.
- (b) Una recta $(2,2)$ o $(1,2)$ contiene un solo par de $T$. Dos rectas distintas no comparten un par.
- (c) Sea $q \in Q$. Las rectas $(2,2)$ y $(1,2)$ por $q$ son disjuntas en $T$. Cada una usa dos puntos de $T$. Así pasan a lo sumo $\lfloor m/2 \rfloor$ por $q$. Una recta $(2,2)$ pasa por dos puntos de $Q$, y una $(1,2)$ por uno. Sumamos sobre $q$.
- (d) Cada par de $Q$ está en una sola recta. Una recta $(3,1)$ tiene tres pares de $Q$. Una $(2,2)$ o $(2,1)$ tiene uno.
- (e) Es la cota 1 de MEZCLA, Lema 2.
- (f) Sea $t \in T$. Sean $h_{3,t}$, $c_t$, $h_t$ y $v_t$ las rectas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$ por $t$. Son disjuntas en $Q$. Así $3h_{3,t} + 2c_t + 2h_t + v_t \le n$. Cada recta $(2,2)$ o $(1,2)$ por $t$ usa otro punto de $T$. Ese punto cambia de recta a recta. Así $c_t + v_t \le m - 1$. Vale $\sum_t c_t = 2C$ y $\sum_t v_t = 2V$. Vale $3h_{3,t} \le n - 2c_t - v_t$. Sumamos sobre $t$. $\square$

$h_3^{\max}$ no pide que los $c_t$ y $v_t$ vengan de un grafo sobre $T$. Por eso es una cota más débil, y vale.

## 2. Anteponer columnas

Usamos la clase **relajada** de MEZCLA, §6: cuadrícula única válida, con (R3′) y sin (R3″). El $2w$ va en cualquier columna de la fila de abajo.

**Bloques.** Cada columna de un bloque tiene $m$ celdas iguales.

- Una **terna** tiene tres columnas: $2w$, $w$ y $0$.
- Un **par** tiene dos columnas: $w$ y $0$.
- Una **columna nula** lleva $0$.

**Lema 2.** Sea $G$ una cuadrícula relajada para $(n, m, H_3, C, H, V)$. Pongamos un bloque a la izquierda de $G$. La cuadrícula nueva es relajada para este vector:

- con una terna, $(n + 3, m, H_3 + m, C, H, V)$;
- con un par, $(n + 2, m, H_3, C, H + m, V)$;
- con una columna nula, $(n + 1, m, H_3, C, H, V)$.

*Prueba.* Sea $k$ el ancho del bloque. La columna $j$ de $G$ pasa a la columna $j + k$.

- *Celdas viejas.* La altura de $(j, i)$ es $(n - 1 - j)w + (m - 1 - i)a - d(j, i)$. El corrimiento no cambia $n - 1 - j$. Así no cambian las alturas ni las celdas de altura cero. Los vecinos de la derecha y de abajo no cambian. Una celda pura sigue pura. Una $w$ pura por (R3′) estaba en una columna $j \le n - 3$. Ahora está en $j + k \le (n + k) - 3$. (R4) y (R5) no cambian.
- *Alturas nuevas.* El $2w$ de la terna está en la columna $0$. La cuadrícula tiene $n + 3$ columnas. Su altura es $\ge nw > 0$. Las demás celdas nuevas tienen rebaja $\le w$.
- *Monotonía.* Cada columna nueva lleva rebajas iguales: cumple (R2). Dentro del bloque, $2w - w = w$ y $w - 0 = w$: cumplen (R1). La última columna del bloque es nula: cumple (R1) con cualquier vecina.
- *Pureza.* Un $2w$ tiene una $w$ a su derecha. Una $w$ tiene un $0$ a su derecha. El bloque no usa (R3′). El $2w$ de abajo suma su columna a $S$.
- *(R4) y (R5).* La columna $n + k - 1$ es la vieja columna $n - 1$. La fila de abajo del bloque lleva $2w$, $w$ y $0$.
- *Conteo.* La terna suma $m$ celdas $2w$ y $m$ celdas $w$. Así $H_3$ sube en $m$ y $H$ no cambia. El par suma $m$ celdas $w$: $H$ sube en $m$. $\square$

## 3. Reducción

**Lema 3.** Sea $n \ge 2m + 4$ y $v = (n, m, H_3, C, H, V)$ en $R_m(n)$.

- (i) Si $H_3 \ge m + 1$, vale $(n - 3, m, H_3 - m, C, H, V) \in R_m(n - 3)$.
- (ii) Si $H_3 \le m$ y $H \ge m$, vale $(n - 2, m, H_3, C, H - m, V) \in R_m(n - 2)$.
- (iii) Si $H_3 \le m$ y $H \le m - 1$, vale $(n - 1, m, H_3, C, H, V) \in R_m(n - 1)$.

*Prueba.* Sea $v'$ el vector reducido, con $n'$ columnas. Vale $n' \ge n - 3 \ge 2m + 1$.

- (a) En (i) vale $H_3 - m \ge 1$. En (ii) vale $H - m \ge 0$.
- (b) No cambia.
- (c) Por (b), $2C + V \le 2(C + V) \le m(m - 1)$. Si $m$ es par, $m(m - 1) \le n' m/2$, pues $n' \ge 2m - 2$. Si $m$ es impar, $m(m - 1) \le n'(m - 1)/2$, pues $n' \ge 2m$.
- (e) En (i), la carga y la cota bajan $3m$. En (ii), bajan $2m$. En (iii), la carga no cambia. Vale $3H_3 + 2H \le 3m + 2(m - 1)$ y $4C + 2V \le 4(C + V) \le 2m(m - 1)$. Así la carga es $\le 2m^2 + 3m - 2$. Y la cota nueva es $m(n - 1) \ge m(2m + 3)$.
- (d) Por (e), $3H_3' + C + H'$ es $\le$ la carga de $v'$, que es $\le n'm$. Y $n'm \le \binom{n'}{2}$, pues $n' - 1 \ge 2m$.
- (f) Caso (i). Sean $c_t, v_t$ los enteros que dan $h_3^{\max}(n, m, C, V)$. Vale $2c_t + v_t \le 2(m - 1) \le n - 3$. Así sirven en $n - 3$, y cada sumando baja en uno. Luego $h_3^{\max}(n - 3, m, C, V) \ge h_3^{\max}(n, m, C, V) - m \ge H_3 - m$.
- (f) Casos (ii) y (iii). Repartimos $2C$ y $2V$ entre los $m$ puntos, con $c_t + v_t \le m - 1$. Se puede, pues $2(C + V) \le m(m - 1)$. Vale $n' - 2c_t - v_t \ge n' - 2(m - 1) \ge 3$. Así cada sumando vale al menos $1$. Luego $h_3^{\max}(n', m, C, V) \ge m \ge H_3$. $\square$

## 4. El teorema

**Teorema 4.** Sea $2 \le m \le 12$. Sea una configuración con $H_3 \ge 1$ y $C \ge 1$, como en MEZCLA, §1. Supongamos que las rectas de $Q$ tienen a lo sumo tres puntos ($Q$ pavimento). Entonces la configuración cumple Stanley para todo $w \ge a$.

*Prueba.* Sea $E$ el conjunto de los vectores que la base excluye. Hay uno con $m = 9$, dos con $m = 10$, doce con $m = 11$ y ocho con $m = 12$. Cada uno cae por el Lema 5, el 6 o el 7. Sea $P = \{v_A, v_B\}$, con $v_A = (12, 11, 12, 24, 0, 0)$ y $v_B = (12, 11, 10, 25, 0, 1)$. La base les da un eje partido. Sea $X$ el conjunto de los vectores que el Lema 6 descarta. Cada vector de $E \cup P$ cumple $n \le 2m$ o está en $X$. Primero, por inducción en $n$: todo vector de $R_m(n)$ fuera de $E \cup P \cup X$ tiene una cuadrícula relajada.

- *Base.* Sea $n \le 2m + 3$. Los cómputos de abajo dan una cuadrícula relajada a cada vector de $R_m(n) \setminus (E \cup P)$. Dan un eje partido con $\sigma = 0$ a cada vector de $P$. La programación dinámica exacta cubre $m \le 6$. La base por bloques cubre $m \le 12$.
- *Paso.* Sea $n \ge 2m + 4$ y $v$ fuera de $X$. El Lema 3 da un vector reducido $v'$ en $R_m(n - k)$, con $n - k \ge 2m + 1$. Por el Lema 8, $v'$ no está en $X$. Así no está en $E \cup P$, pues $n - k > 2m$. Por inducción, $v'$ tiene una cuadrícula relajada. El Lema 2 le antepone el bloque del caso: terna, par o columna nula. Da una cuadrícula relajada para $v$.

Ahora sea la configuración. Por el Lema 1, su vector está en $R_m(n)$. Por los Lemas 5, 6 y 7, no está en $E \cup X$. Sea primero un vector fuera de $P$. Tomemos su cuadrícula relajada. Sea $S$ el conjunto de columnas con $2w$ abajo. Sea $K$ el conjunto de columnas $j \le n - 3$ con $w$ abajo. Un $2w$ abajo en la columna $j$ tiene altura $(n - 3 - j)w$. Así $S \subseteq \{0, \dots, n - 3\}$. Los conjuntos $S$ y $K$ son disjuntos. Vale $|S| \le H_3 \le L_3$, por la cota 2 de TRES_MAS_UNO. El Lema 2 de MEZCLA da $\operatorname{rk}(Q) = 3$, y $\operatorname{rk}(T) = 3$ si $m \ge 3$. El Lema 5 de MEZCLA da $G_Q^0$. Sea $m \ge 3$. Sirve cualquier $G_T^0$ puro con la serie de $T$, como en MEZCLA, Teorema 7. Si $m = 2$, $G_T^0$ es vacío. La cuadrícula es válida. Así vale Stanley (MEZCLA, §1).

Sea ahora un vector de $P$. Tomemos su eje partido $\Gamma(m_1, m_2)$ (MEZCLA, §1). Sus datos son $n = 12$, $q_1 = 4$ y $q_2 = 3$. Cumplen $q_1 \le \lfloor n/3 \rfloor$ y $q_2 \le \lfloor n/3 \rfloor - 1$. Cumplen también $q_1 + q_2 = 7 \le H_3 \le L_3$. Son las condiciones del Lema 3 de TRES_MAS_UNO (Dos Caras). $Q$ es pavimento: el caso 1 de ese lema da $\sigma = 0$. Así $G_Q^0$ omite las unidades de (R5). El eje partido cumple las reglas estándar. No usa (R3′) ni (R3″). Así sirve cualquier $G_T^0$ puro con la serie de $T$. Es la clase eje $\sigma = 0$ de MEZCLA, §6. Así vale Stanley (MEZCLA, §1). $\square$

**Lema 5 (un vector no realizable).** El vector $v_5 = (10, 9, 7, 17, 0, 0)$ está en $R_9(10)$. Ninguna configuración lo tiene.

*Prueba.* Cumple las cotas: (b) $17 \le 36$; (c) $34 \le 40$; (d) $38 \le 45$; (e) la carga es $89 \le 90$; (f) $h_3^{\max} = 7$.

Supongamos una configuración con ese vector. Tiene 7 rectas $(3,1)$ y 17 rectas $(2,2)$. No tiene rectas $(2,1)$ ni $(1,2)$. Dos rectas comparten a lo sumo un punto. Así las rectas por un punto son disjuntas fuera de él. Sean $q \in Q$ y $t \in T$. Se **tocan** si comparten una recta $(2,2)$ o $(3,1)$. Un par de $Q$ es **libre** si no está en ninguna recta $(2,2)$ ni $(3,1)$.

*Paso 1: los puntos de $T$.* Sea $t \in T$. Sean $c_t$ y $h_{3,t}$ sus rectas $(2,2)$ y $(3,1)$. Son disjuntas en $Q$. Así $10 - 2c_t - 3h_{3,t} \ge 0$. Vale $\sum_t c_t = 34$ y $\sum_t h_{3,t} = 7$. Así esos nueve sumandos suman $90 - 68 - 21 = 1$. Ocho valen $0$ y uno vale $1$. El sumando es congruente con $1 + c_t$ módulo $3$. Vale $c_t \le 5$. Así los ocho tienen $c_t \in \{2, 5\}$. El otro tiene $c_t \in \{0, 3\}$. Sea $r$ la cantidad de puntos con $c_t = 5$. La suma da $34 = 5r + 2(8 - r) + c$, con $c \in \{0, 3\}$. Quedan dos casos:

- Caso A: seis puntos con $c_t = 5$, dos con $c_t = 2$ y uno con $c_t = 0$. Sus $h_{3,t}$ valen $0$, $2$ y $3$.
- Caso B: cinco puntos con $c_t = 5$, tres con $c_t = 2$ y uno con $c_t = 3$. Sus $h_{3,t}$ valen $0$, $2$ y $1$.

Un punto con $c_t = 5$ es **lleno**. Sus cinco rectas $(2,2)$ parten $Q$ en cinco pares. Así un punto lleno toca todo $Q$. No está en rectas $(3,1)$.

*Paso 2: los puntos de $Q$.* Sea $q \in Q$. Sean $d_q$ y $e_q$ las cantidades de rectas $(2,2)$ y $(3,1)$ por $q$. En $T$ cubren $2d_q + e_q \le 9$ puntos. En $Q$ cubren $d_q + 2e_q \le 9$ puntos además de $q$. Vale $\sum_q d_q = 34$ y $\sum_q e_q = 21$. Así los sumandos $9 - 2d_q - e_q$ suman $1$. Nueve puntos tienen $2d_q + e_q = 9$. Por la segunda cota, su par $(d_q, e_q)$ es $(3,3)$ o $(4,1)$. Esos nueve puntos tocan todo $T$. El otro punto, $q^*$, tiene $2d_q + e_q = 8$. Su par es $(4,0)$ o $(3,2)$.

Sea $\ell_q = 9 - d_q - 2e_q$. Cuenta los pares libres de $q$. Vale $0$ con $(3,3)$, $3$ con $(4,1)$, $5$ con $(4,0)$ y $2$ con $(3,2)$. Un par libre une dos puntos con $\ell > 0$.

- Sea $q^*$ de tipo $(4,0)$. Las sumas dan seis puntos $(3,3)$ y tres $(4,1)$. Así $q^*$ tiene a lo sumo tres pares libres. Absurdo.
- Así $q^*$ es de tipo $(3,2)$. Las sumas dan cinco puntos $(3,3)$ y cuatro $(4,1)$. Sean $Q_3$ y $Q_1$ esos conjuntos. El índice es su $e_q$.
- Los pares libres quedan dentro de $Q_1 \cup \{q^*\}$. Cada punto de $Q_1$ tiene ahí un solo par no libre. $q^*$ tiene ahí dos. Así dentro de $Q_1$ hay un solo par no libre.

*Paso 3: el caso A.* Sea $F$ el conjunto de los seis puntos llenos. Sean $u_1$ y $u_2$ los puntos con $c = 2$. Sea $z$ el punto con $c = 0$.

- Sea $q \in Q_3$. Cada punto lleno toca $q$ por una recta $(2,2)$. Así las tres rectas $(2,2)$ de $q$ pasan por los seis puntos de $F$. El punto $q$ toca todo $T$. Así sus tres rectas $(3,1)$ pasan por $u_1$, $u_2$ y $z$.
- Un punto de $Q_1$ tiene cuatro rectas $(2,2)$. Ninguna pasa por $z$, pues $c_z = 0$. El punto toca todo $T$. Así su recta $(3,1)$ pasa por $z$.
- Las tres rectas $(3,1)$ de $z$ cubren nueve puntos de $Q$. Son los de $Q_3$ y $Q_1$. Así $q^*$ no toca $z$.
- Las tres rectas $(2,2)$ de $q^*$ tocan $F$. Así sus dos rectas $(3,1)$ pasan por $u_1$ y $u_2$.
- Las dos rectas $(3,1)$ de $u_1$ cubren seis puntos de $Q$: los de $Q_3 \cup \{q^*\}$. Las de $u_2$ cubren los mismos seis.
- Sea $L$ una recta $(3,1)$ de $u_1$. Las dos rectas $(3,1)$ de $u_2$ cubren sus tres puntos de $Q$. Una de ellas toma dos. Esas dos rectas comparten dos puntos. Absurdo.

*Paso 4: el caso B.* Sea $F$ el conjunto de los cinco puntos llenos. Sea $x$ el punto con $c = 3$. Tiene una sola recta $(3,1)$. Los puntos $y_1, y_2, y_3$ con $c = 2$ tienen dos cada uno. Así $x$ es el único punto de $T$ con una sola recta $(3,1)$.

Un **par $(3,1)$** es un par de $Q$ dentro de una recta $(3,1)$. Cada $q$ está en $2e_q$ pares $(3,1)$. Sea $\alpha$ la cantidad dentro de $Q_3$. Sea $\beta$ la cantidad dentro de $Q_1 \cup \{q^*\}$. Sea $\gamma$ la cantidad entre los dos. Vale $2\alpha + \gamma = 5 \cdot 6 = 30$. Vale $2\beta + \gamma = 4 \cdot 2 + 4 = 12$. Así $\alpha = 9 + \beta$. Como $\alpha \le 10$, vale $\beta \le 1$. Sea $t_k$ la cantidad de rectas $(3,1)$ con $k$ puntos en $Q_3$. Los puntos de $Q_1 \cup \{q^*\}$ están en $4 + 2 = 6$ rectas $(3,1)$, contadas con repetición. Así $t_2 + 2t_1 + 3t_0 = 6$. Una recta con $k$ puntos en $Q_3$ tiene $\binom{3-k}{2}$ pares $(3,1)$ en $Q_1 \cup \{q^*\}$. Así $\beta = t_1 + 3t_0$.

- Sea $\beta = 1$. Entonces $\alpha = 10$. Vale $t_1 + 3t_0 = \beta = 1$. Así $t_1 = 1$, $t_0 = 0$, $t_2 = 4$ y $t_3 = 2$.
- Las dos rectas con $k = 3$ se cortan en $Q_3$, pues $3 + 3 > 5$. Sus puntos en $Q$ son $X = \{s_1, s_2, s_3\}$ y $Y = \{s_3, s_4, s_5\}$.
- Los diez pares de $Q_3$ son pares $(3,1)$. Los cuatro pares $s_1 s_4$, $s_1 s_5$, $s_2 s_4$ y $s_2 s_5$ quedan fuera de $X$ y de $Y$. Están en las cuatro rectas con $k = 2$.
- El punto $s_3$ está en tres rectas $(3,1)$. La tercera es la recta con $k = 1$.
- Así cada recta $(3,1)$ corta a $X$ y a $Y$. Dos rectas por un mismo punto de $T$ son disjuntas en $Q$. Así la recta de $X$ es la única recta $(3,1)$ de su punto de $T$. Lo mismo vale para $Y$. Así las dos pasan por $x$. Pero $x$ tiene una sola recta $(3,1)$. Absurdo.

- Sea $\beta = 0$. Entonces $\alpha = 9$, $t_1 = t_0 = 0$, $t_2 = 6$ y $t_3 = 1$. Sea $X = \{s_1, s_2, s_3\}$ la recta con $k = 3$, en $Q$.
- $Q_3$ no tiene pares libres. Así un solo par de $Q_3$ está en una recta $(2,2)$.
- Los puntos $s_4$ y $s_5$ están en tres rectas con $k = 2$ cada uno. Así cada uno tiene un par de $Q_3$ que no es $(3,1)$. Ese par es $s_4 s_5$.
- Las seis rectas con $k = 2$ llevan los pares $s_i s_j$, con $i \le 3 < j$. Todas cortan a $X$. Así la recta de $X$ es la única de su punto de $T$. Es la recta de $x$.
- $x$ toca nueve puntos de $Q$: tres por su recta $(3,1)$ y seis por sus rectas $(2,2)$. Los de $Q_3$ y $Q_1$ tocan todo $T$. Así $q^*$ no toca $x$.
- Las rectas $(2,2)$ de $x$ parten $\{s_4, s_5\} \cup Q_1$ en tres pares. Si $s_4 s_5$ fuera uno, $Q_1$ tendría dos pares no libres. Así la recta $L_0$ del par $s_4 s_5$ no pasa por $x$.
- Las tres rectas $(3,1)$ de $s_4$ tienen $k = 2$. No pasan por $x$ ni por puntos llenos. Así pasan por $y_1$, $y_2$ e $y_3$. Así $L_0$ no pasa por ningún $y_i$. Sus dos puntos de $T$ son llenos.
- Sea $f$ un punto lleno fuera de $L_0$. Hay tres. Sus cinco rectas $(2,2)$ parten $Q$ en cinco pares. Ninguno queda dentro de $Q_3$. Así cada par une $Q_3$ con $Q_1 \cup \{q^*\}$. En particular, $q^*$ forma par con un punto de $Q_3$.
- Las dos rectas $(3,1)$ de $q^*$ tienen cuatro puntos más de $Q$. Están en $Q_3$, pues $\beta = 0$. El quinto punto de $Q_3$ es $s^\circ$. El par $q^* s^\circ$ no es libre ni $(3,1)$. Así está en una recta $(2,2)$. Es el único par de $q^*$ con $Q_3$ en una recta $(2,2)$.
- Así la recta $(2,2)$ de $q^* s^\circ$ pasa por los tres puntos llenos fuera de $L_0$. Una recta $(2,2)$ tiene dos puntos de $T$. Absurdo. $\square$

*Observación.* El modo `z3` de [segmentos/intentos.py](segmentos/intentos.py) no halla cuadrícula relajada para $v_5$. Con unidades de $G_T^0$, por (R3″), sí la halla. La revisión confirma el Lema 5 con una búsqueda exhaustiva propia (REVISION_INDUCCION.md, §11). [segmentos/realizable_mezcla.py](segmentos/realizable_mezcla.py) busca con z3 una configuración con vector $v_5$. Corrió casi dos horas en cada caso, sin terminar. La cortamos. Estos cómputos no son parte de la prueba.

**Lema 6 (carga justa).** Sea una configuración con carga $nm$ y $V = 0$. Sea $o$ el mayor entero $\le n/3$ con la paridad de $n$. Entonces $H_3 \le mo$. Así ninguna configuración tiene el vector $(19, 10, 54, 5, 4, 0)$ ni el $(19, 10, 54, 6, 2, 0)$. Los dos están en $R_{10}(19)$.

*Prueba.* Sea $t \in T$. La prueba del Lema 1, (f), da $3h_{3,t} + 2c_t + 2h_t + v_t \le n$. Cada recta $(3,1)$ o $(2,1)$ tiene un punto de $T$. Cada $(2,2)$ o $(1,2)$ tiene dos. Así la suma sobre $t$ es la carga, $nm$. Así cada $t$ cumple la igualdad. Vale $V = 0$, así $v_t = 0$. Así $3h_{3,t} = n - 2c_t - 2h_t$ tiene la paridad de $n$. Así $h_{3,t}$ también. Con $3h_{3,t} \le n$, vale $h_{3,t} \le o$. Sumamos sobre $t$: $H_3 \le mo$.

Los dos vectores tienen $n = 19$, $m = 10$, $V = 0$ y carga $190 = nm$. Vale $o = 5$, y $H_3 = 54 > 50$. Cumplen las cotas de la región: (b) $C \le 45$; (c) $2C \le 95$; (d) $3H_3 + C + H$ vale $171$ y $170$, y $\binom{19}{2} = 171$; (e) la carga es $190 = nm$; (f) $h_3^{\max}$ vale $55$ y $54$. $\square$

*Observación.* El modo `z3` de [segmentos/intentos.py](segmentos/intentos.py) no halla cuadrícula relajada para estos dos vectores. Tampoco con unidades de $G_T^0$. La cota (f) de la región omite los $h_t$. El modo `cota_f` calcula la cota con ellos. Da $53 < 54$ con los dos vectores. Con $v_5$ da $7$: no lo excluye.

**Lema 7 (cota por punto de $Q$).** Sea una configuración. Sea $q \in Q$. Sea $d_q$ la cantidad de rectas $(2,2)$ por $q$. Sean $e_q$, $h_q$ y $v_q$ las de $(3,1)$, $(2,1)$ y $(1,2)$. Entonces:

$$2d_q + e_q + h_q + 2v_q \le m, \qquad d_q + 2e_q + h_q \le n - 1.$$

Además, $\sum_q d_q = 2C$, $\sum_q e_q = 3H_3$, $\sum_q h_q = 2H$ y $\sum_q v_q = V$. La **cota (g)** pide enteros $\ge 0$ con estas condiciones. Todo vector realizable la cumple. Es la parte de $Q$ del modelo por punto de MEZCLA, §6. Allí $d_q$ y $e_q$ se llaman $c_q$ y $h_{3,q}$.

*Prueba.* Dos rectas por $q$ no comparten otro punto. Una recta $(2,2)$ o $(1,2)$ tiene dos puntos de $T$. Una $(3,1)$ o $(2,1)$ tiene uno. Sumamos sobre las rectas por $q$: sale la primera cota. Fuera de $q$, una recta $(3,1)$ tiene dos puntos de $Q$. Una $(2,2)$ o $(2,1)$ tiene uno. Una $(1,2)$ no tiene ninguno. Sumamos: sale la segunda cota. Una recta $(3,1)$ pasa por tres puntos de $Q$. Una $(2,2)$ o $(2,1)$ pasa por dos, y una $(1,2)$ por uno. Eso da las sumas. $\square$

La suma de la primera cota sobre $q$ es la cota (e). La suma de la segunda es el doble de la cota (d). La cota (g) es más fuerte: vale por punto y pide enteros.

*Ejemplo.* Sea $(10, 11, 8, 21, 0, 0)$. Está en $R_{11}(10)$. La segunda cota suma $2C + 6H_3 = 90 = n(n - 1)$. Así cada $q$ la cumple con igualdad: $d_q + 2e_q = 9$. La primera cota da $2(9 - 2e_q) + e_q \le 11$. Así $e_q \ge 3$ para todo $q$. Luego $3H_3 = \sum_q e_q \ge 30$. Pero $3H_3 = 24$. Ninguna configuración tiene ese vector.

[segmentos/no_realizables.py](segmentos/no_realizables.py) decide la cota (g). Usa una programación dinámica sobre los puntos de $Q$. Con $m = 11$, la base excluye cinco vectores con $n = 10$ por el Lema 7. La cota (g) descarta también los dos vectores del Lema 6 con $m = 10$. No descarta $v_5$.

**Lema 8 (el Lema 6 y el paso).** El Lema 6 **descarta** los vectores con carga $nm$, $V = 0$ y $H_3 > m\,o(n)$. Aquí $o(n)$ es el $o$ del Lema 6. Sea $n \ge 2m + 4$ y $v \in R_m(n)$. Sea $v'$ el vector reducido del Lema 3. Si el Lema 6 descarta $v'$, también descarta $v$.

*Prueba.* Sea $o(k)$ el mayor entero $\le k/3$ con la paridad de $k$. Sean $n'$ y $H_3'$ los datos de $v'$.

- Caso (i). Vale $n' = n - 3$ y $H_3' = H_3 - m$. La carga y la cota $nm$ bajan $3m$. $V$ no cambia. Así $v$ tiene carga $nm$ y $V = 0$ si $v'$ los tiene.
- Sigue el caso (i). Sumar uno es una biyección entre dos conjuntos de enteros. El primero tiene los enteros $\le n'/3$ con la paridad de $n'$. El segundo tiene los enteros $\le n/3$ con la paridad de $n$. Así $o(n) = o(n') + 1$. Luego $H_3 = H_3' + m > m\,o(n') + m = m\,o(n)$.
- Casos (ii) y (iii). Vale $H_3' = H_3 \le m$ y $n' \ge 2m + 2 \ge 6$. Si $n'$ es par, vale $2 \le n'/3$. Si es impar, vale $1 \le n'/3$. Así $o(n') \ge 1$, y $H_3' \le m\,o(n')$. El Lema 6 no descarta $v'$. $\square$

Con $m = 12$, la base excluye ocho vectores con $n = 25$. Todos caen por el Lema 6. El caso (i) del paso llega a ellos desde $n = 28$. El Lema 8 muestra que no importa.

**Lema 9 (pares libres).** Sea una configuración. Sean $d_q$, $e_q$, $h_q$ y $v_q$ como en el Lema 7. Sea $u_q = n - 1 - d_q - 2e_q - h_q$. Entonces hay un grafo simple con vértices $Q$ y grados $u_q$. Así la sucesión $(u_q)$ cumple la condición de Erdős y Gallai.

*Prueba.* Sea $G$ el grafo con vértices $Q$. Sus aristas son los pares de $Q$ en una recta sin puntos de $T$. Son los **pares libres**. Con $H = 0$, es la definición del Lema 5. Allí $u_q$ es el $\ell_q$ del Lema 5. Sea $q \in Q$. Cada otro punto $q'$ de $Q$ está en una sola recta con $q$. Si esa recta tiene puntos de $T$, es mixta. Tiene dos o tres puntos de $Q$. En el marco, es $(3,1)$, $(2,2)$ o $(2,1)$. La prueba del Lema 7 cuenta esos $q'$: son $d_q + 2e_q + h_q$. Los demás $q'$ son los vecinos de $q$ en $G$. Así $q$ tiene grado $u_q$ en $G$. $\square$

La **cota (g′)** pide los enteros de la cota (g) con $(u_q)$ gráfica. Todo vector realizable la cumple. Sumamos la primera cota del Lema 7 sobre $q$. El lado izquierdo da la carga. El derecho da $nm$. Así, con carga $nm$, cada $q$ cumple la igualdad. [segmentos/pares_libres.py](segmentos/pares_libres.py) decide la cota (g′). Junta las sucesiones $(u_q)$ que permiten las cotas del Lema 7. Después aplica la condición de Erdős y Gallai.

*Ejemplo.* Sea $v = (12, 13, 10, 31, 1, 0)$. Está en $R_{13}(12)$ y cumple la cota (g). Cumple las cotas: (b) $31 \le 78$; (c) $62 \le 72$; (d) $62 \le 66$; (e) la carga es $156 = nm$; (f) $h_3^{\max} = 10$. Un testigo de (g): diez puntos con $(d_q, e_q, h_q, v_q) = (5, 3, 0, 0)$ y dos con $(6, 0, 1, 0)$. Como $V = 0$, vale $v_q = 0$. Así, con carga $nm$, cada $q$ cumple $2d_q + e_q + h_q = 13$. Luego $u_q = (9 - 3e_q - h_q)/2$. La única recta $(2,1)$ da $h_q = 1$ en dos puntos. Los otros diez tienen $h_q = 0$. Con $h_q = 0$, $d_q$ entero y $u_q \ge 0$ dan $e_q \in \{1, 3\}$. Así $u_q \in \{3, 0\}$. Con $h_q = 1$, dan $e_q \in \{0, 2\}$. Así $u_q \in \{4, 1\}$. Sea $a$ la cantidad de puntos con $h_q = 0$ y $e_q = 3$. Sea $b$ la de puntos con $h_q = 1$ y $e_q = 2$. La suma de los $e_q$ es $3H_3 = 30$. Vale $10 + 2a + 2b$. Así $a + b = 10$, con $b \le 2$. Los $u_q > 0$ son entonces $(4, 4)$, $(4, 3, 1)$ o $(3, 3, 1, 1)$. Ninguna sucesión es gráfica. En las dos primeras, el vértice de grado 4 pide cuatro vecinos. Solo hay uno o dos candidatos. En la tercera, los dos vértices de grado 3 son vecinos de los otros tres. Así los vértices de grado 1 tendrían grado 2. Ninguna configuración tiene el vector $v$.

El programa usa las cotas y las sumas del Lema 7. No usa $h_q \le H$. Así admite $h_q = 2$ en un punto. Eso agrega la sucesión $(3, 3, 2)$. Tampoco es gráfica. El programa controla también la fórmula de $u_q$. Lo hace en las configuraciones de $v_A$ y $v_B$, más abajo.

**Dos vectores realizables sin cuadrícula relajada.** Sean $v_A = (12, 11, 12, 24, 0, 0)$ y $v_B = (12, 11, 10, 25, 0, 1)$. [segmentos/realizables_m11.py](segmentos/realizables_m11.py) da una configuración con cada vector. El programa las controla sin z3. Cada par de puntos está en una sola recta. $Q$ es pavimento, y la carga es $132 = nm$. La de $v_A$ tiene doce rectas $(3,1)$ y veinticuatro $(2,2)$. La de $v_B$ tiene diez $(3,1)$, veinticinco $(2,2)$ y una $(1,2)$. z3 responde `unsat` a la búsqueda de cuadrícula relajada para los dos. Así no hay tal cuadrícula, si la codificación es correcta. La clase relajada no alcanza con $m = 11$. El eje partido con $\sigma = 0$ sí alcanza. z3 halla uno para cada vector, con $m_1 = 3$, $q_1 = 4$ y $q_2 = 3$. `controla_partido` lo controla sin z3. La cuadrícula 2 de cada uno no tiene $2w$ abajo. Así `controla_partido` lo aprueba también con $q_2 = 0$. Ese eje sirve para todo $Q$: es de la clase eje robusto (MEZCLA, §6).

**Cómputo de la base.** [segmentos/induccion.py](segmentos/induccion.py) recorre las columnas de izquierda a derecha. Es una programación dinámica exacta:

- El estado es la última columna y las cantidades de celdas $2w$, $w + a$ y $a$. Guarda el conjunto de cantidades de $w$ alcanzables.
- Una columna entra si cumple (R2), las alturas, (R4) y (R5).
- Dos columnas vecinas cumplen (R1). Al entrar una columna, la anterior debe quedar pura.
- Una $w$ de abajo en la columna $j \le n - 3$ es pura por (R3′).

Para cada vector de la región, el programa reconstruye una cuadrícula desde las capas guardadas. `mezcla.verifica_grilla` la controla sin usar la programación dinámica. Revisa (R1) a (R5), (R3′), las alturas y el conteo. Así un error de la programación dinámica no aprueba una cuadrícula falsa.

| $m$ | $n$ | vectores de $R_m(n)$ | con cuadrícula controlada |
|---|---|---|---|
| 2 | 4 a 7 | 15 | 15 |
| 3 | 4 a 9 | 476 | 476 |
| 4 | 4 a 11 | 4.984 | 4.984 |
| 5 | 4 a 13 | 31.048 | 31.048 |
| 6 | 4 a 15 | 139.225 | 139.225 |

**Base por bloques.** [segmentos/bloques.py](segmentos/bloques.py) arma la base de otro modo. Es más rápido y llega a $m = 12$.

- Un **bloque genérico** tiene ancho 1 a 4 y alto $m$. Cumple las reglas por dentro.
- Su última columna lleva solo $0$, $a$ y una $w$ abajo. Cada $a$ de esa columna está sobre un $0$.
- Así esa columna es pura sin mirar a su derecha. (R1) admite cualquier celda a la derecha de $0$, $a$ o $w$.
- Las alturas de una columna $j \le n - 3$ admiten los mismos tipos que con $n$ grande. Así un bloque genérico sirve antes de las dos últimas columnas.
- La cuadrícula es una fila de bloques genéricos y un **bloque final**. El bloque final tiene ancho 2 a 5. Usa el dominio exacto de sus columnas.
- Una mochila sobre las cantidades de $2w$, $w + a$, $a$ y $w$ elige los bloques.
- `verifica_grilla` controla cada cuadrícula, como en el cómputo exacto. La prueba usa solo ese control.
- Si un vector no se descompone, el programa busca con z3 una cuadrícula relajada. `verifica_grilla` la controla. Así la prueba no depende de z3. Con $m \le 8$ no hizo falta.
- z3 usa variables booleanas y conteos pseudobooleanos ([segmentos/cuadricula_pb.py](segmentos/cuadricula_pb.py)). Es más rápido que la codificación con enteros de mezcla.py. Con $m \le 10$, las dos hallan cuadrícula para los mismos vectores.
- Si z3 no halla cuadrícula relajada y un lema descarta el vector, queda en $E$. Con $n > 2m$, el paso lo alcanza: debe ser el Lema 6, por el Lema 8. Si ningún lema lo descarta, el vector debe cumplir $n \le 2m$. Entonces z3 busca un eje partido con $\sigma = 0$. `controla_partido` lo controla sin z3. Revisa las reglas, el conteo y las condiciones del Lema 3 de TRES_MAS_UNO.

| $m$ | $n$ | vectores de $R_m(n)$ | con cuadrícula controlada | con final de ancho $\ge 3$ | tiempo |
|---|---|---|---|---|---|
| 2 | 4 a 7 | 15 | 15 | 0 | < 1 s |
| 3 | 4 a 9 | 476 | 476 | 5 | < 1 s |
| 4 | 4 a 11 | 4.984 | 4.984 | 20 | < 1 s |
| 5 | 4 a 13 | 31.048 | 31.048 | 71 | 2 s |
| 6 | 4 a 15 | 139.225 | 139.225 | 136 | 9 s |
| 7 | 4 a 17 | 499.527 | 499.527 | 410 | 51 s |
| 8 | 4 a 19 | 1.520.886 | 1.520.886 | 893 | 5 min |
| 9 | 4 a 21 | 4.082.117 | 4.082.116 | 1.320 | 19 min |
| 10 | 4 a 23 | 9.917.592 | 9.917.590 | 2.323 | 52 min |
| 11 | 4 a 25 | 22.211.028 | 22.211.016 | 4.560 | 120 min |
| 12 | 4 a 27 | 46.513.715 | 46.513.707 | 5.086 | 347 min |
| 13 | 4 a 29 | 91.999.883 | 91.999.850 | 9.013 | 667 min |

Con $m \le 6$, las cifras coinciden con la tabla de arriba. Con $m \le 8$, ningún vector usó un final de ancho 5. Con $m = 9$, cuatro lo usaron. Con $m = 10$, doce lo usaron. Con $m = 11$, 33 lo usaron. Con $m = 12$, 38 lo usaron. Con $m = 13$, 111 lo usaron. Con $m = 11$, la cifra de cuadrículas controladas incluye los dos ejes partidos. Con $m = 13$, incluye diez ejes partidos. La fila de $m = 13$ no es parte del Teorema 4: su base no cierra (§5). Los tiempos son de una Mac con otros cómputos en paralelo. Con genéricos y finales de ancho $\le 3$, quedaban vectores sin descomponer. Eran 2 con $m = 5$, 6 con $m = 6$ y 31 con $m = 7$.

Con $m = 9$, ocho vectores no se descomponen. Seis tienen $n = 10$, uno $n = 12$ y uno $n = 13$. z3 halla la cuadrícula de siete, y `verifica_grilla` la controla. El octavo es $v_5$. Queda fuera por el Lema 5.

Con $m = 10$, 21 vectores no se descomponen. Catorce tienen $n = 10$ y siete $n = 19$. z3 halla la cuadrícula de 19, y `verifica_grilla` la controla. Los otros dos son los del Lema 6. Quedan fuera.

Con $m = 11$, 81 vectores no se descomponen. Cuarenta tienen $n = 10$, y los demás $12 \le n \le 22$. z3 halla la cuadrícula relajada de 67, y `verifica_grilla` la controla. No la halla en catorce, y responde `unsat`. Cinco tienen $n = 10$: los descarta el Lema 7. Siete tienen $n = 22$: los descarta el Lema 6. Los otros dos son $v_A$ y $v_B$, con $n = 12$. z3 les halla un eje partido. `controla_partido` lo controla.

Con $m = 12$, 59 vectores no se descomponen. Treinta tienen $n = 10$, y diecisiete $n = 25$. Los demás tienen $12 \le n \le 24$. z3 halla la cuadrícula relajada de 51, y `verifica_grilla` la controla. No la halla en ocho, y responde `unsat`. Son los $(25, 12, 88, C, 18 - 2C, 0)$, con $1 \le C \le 8$. Tienen carga $300 = nm$ y $V = 0$. Vale $o = 7$ y $H_3 = 88 > 84$: los descarta el Lema 6. El paso de $n = 28$ llega a ellos. El Lema 8 lo permite. Ningún vector de $m = 12$ pide eje partido.

Con $m = 13$, 272 vectores no se descomponen. Tienen $10 \le n \le 28$. z3 halla la cuadrícula relajada de 229, y `verifica_grilla` la controla. Halla un eje partido para diez, y `controla_partido` lo controla. El Lema 6 descarta catorce: cinco con $n = 25$ y nueve con $n = 28$. El Lema 7 descarta quince, con $n = 25$. Quedan cuatro vectores con `unsat` en las dos clases. El Lema 9 descarta $(12, 13, 10, 31, 1, 0)$. Los otros tres son realizables (§5). Este cómputo no tiene revisión.

**Controles del paso.** Tres controles más recorren el paso inductivo.

- *Reducción.* El modo `reduccion` aplica el Lema 3 a cada vector de $R_m(n)$, con $2m + 4 \le n \le n_{\max}$. Controla que el vector reducido quede en la región. Pasó en todos los casos de la tabla de abajo.
- *Inducción.* El modo `induccion` arma la cuadrícula entera: reduce hasta la base y antepone los bloques. `verifica_grilla` controla cada cuadrícula final.
- *Ideales.* El modo `ideal` arma 40 configuraciones al azar, con $m \in \{3, 4\}$ y $2m + 4 \le n \le 2m + 7$. Su $Q$ es pavimento por construcción. En los 40 casos, $T$ es uniforme, $C \le 5$ y $V \le 3$. El programa arma el ideal 3D con la cuadrícula del Teorema 4. Usa el $G_Q^0$ del Lema 5 de MEZCLA y el $G_T^0$ de D′. `controlar_ideal` de [control_tres_mas_uno.py](control_tres_mas_uno.py) lo aprobó en los 40 casos. Usó los siete pares $(w, a)$ de MEZCLA.
- *Ideales con $7 \le m \le 12$.* [ideales/IDEALES.md](ideales/IDEALES.md) arma 30 configuraciones al azar, con $6 \le n \le 33$. En 18, $T$ tiene rectas propias de 3 a 11 puntos. Las 30 pasan `controlar_ideal` con los siete pares $(w, a)$. Arriba del cono pasa también la cuadrícula inductiva. Otras 70 configuraciones pasan igual. Es un control comprobado, sin revisión independiente.

| $m$ | reducción | vectores | inducción | cuadrículas |
|---|---|---|---|---|
| 3 | $10 \le n \le 120$ | 2.453.682 | $10 \le n \le 24$ | 15.138 |
| 4 | $12 \le n \le 100$ | 8.516.508 | $12 \le n \le 26$ | 109.285 |
| 5 | $14 \le n \le 80$ | 16.824.087 | $14 \le n \le 30$ | 655.414 |
| 6 | $16 \le n \le 60$ | 20.088.510 | $16 \le n \le 20$ | 300.069 |
| 7 | $18 \le n \le 60$ | 49.904.904 | — | — |
| 8 | $20 \le n \le 60$ | 108.391.534 | — | — |
| 9 | $22 \le n \le 60$ | 212.484.634 | — | — |
| 10 | $24 \le n \le 60$ | 384.091.470 | — | — |
| 11 | $26 \le n \le 60$ | 649.995.810 | — | — |
| 12 | $28 \le n \le 60$ | 1.041.143.983 | — | — |
| 13 | $30 \le n \le 60$ | 1.591.470.459 | — | — |

Estos controles no son parte de la prueba. Prueban el código del paso.

## 5. Lo que falta

**Todo $m$.** La base pide $n \le 2m + 3$. Crece con $m$. La programación dinámica exacta no llega a $m = 7$: hay 1.281 columnas posibles, contra 545 con $m = 6$. La base por bloques llega a $m = 12$, pero es un cómputo para cada $m$. Hace falta otra idea en el cono $n \le 2m + 3$. [CONO.md](CONO.md) explora esa idea, sin teorema general. Su §3.5 muestra que la inducción en $m$ sobre la región no cierra. Su §3.6 muestra que ningún marco cubre la franja $2m + 1 \le n \le 2m + 3$. Con el Lema 8, la base puede omitir los vectores de $X$. Con $n \ge 2m + 1$, $X$ corta $R_m(n)$ solo si $n \equiv 1 \pmod 3$. Allí tiene $\lfloor (m - 1)^2/4 \rfloor$ vectores (REVISION_INDUCCION.md, §14).

- *Bloques angostos.* Con $m \le 8$, bloques de ancho $\le 4$ arman toda la base. Eso vale para los genéricos y para el final. Con $m = 9$ ya no alcanzan: quedan ocho vectores. Con genéricos de ancho 5 y finales de ancho 6 quedan cuatro. Uno es $v_5$. Con $m = 10$ quedan 21, y con $m = 11$ quedan 81. Con $m = 12$ quedan 59, según `bloques.py`. El modo `anchos` de [segmentos/intentos.py](segmentos/intentos.py) da las cifras. Con $m = 9$ mira solo $n \in \{10, 12, 13\}$. Basta: más bloques no quitan descomposiciones. Con $m = 10$ mira $4 \le n \le 23$, y con $m = 11$, $4 \le n \le 25$. Los genéricos útiles de ancho $\le 4$ crecen con $m$: 499, 782, 1.113, 1.594, 2.120, 2.867 y 3.652 con $m = 6$ a 12. Una prueba para todo $m$ tendría que describirlos.
- *Vectores no realizables.* La región es más grande que el conjunto de vectores realizables. Con $m = 2$, siete de los quince vectores de la base no lo son (REVISION_INDUCCION.md, §11). En las bases con $m \le 10$, el Lema 6 descarta 100 vectores (REVISION_INDUCCION.md, §12). Solo dos no tienen cuadrícula relajada. En las bases con $m \le 11$, la cota (g) descarta 20.977 vectores (REVISION_INDUCCION.md, §13). Solo nueve no tienen cuadrícula relajada. Hasta $m = 8$, todos los vectores de la región tienen cuadrícula relajada. Con $m = 9$, $v_5$ no tiene cuadrícula relajada. Con $m = 10$, los dos vectores del Lema 6 tampoco. La cota (f) con los $h_t$ los saca de la región. La cota (g) también. Ninguna de las dos saca a $v_5$. Con $m = 11$, catorce vectores no tienen cuadrícula relajada. Los Lemas 6 y 7 descartan doce. Los otros dos, $v_A$ y $v_B$, son realizables. Con $m = 12$, ocho vectores no tienen cuadrícula relajada. Los descarta el Lema 6. Con $m$ mayor puede haber más casos así. Una prueba para todo $m$ pide una región más justa. Las unidades de $G_T^0$ no alcanzan. Dan cuadrícula a $v_5$, pero no a los dos vectores del Lema 6. Además, el Teorema 4 no supone $T$ pavimento.
- *Una sola clase de cuadrícula no alcanza.* $v_A$ y $v_B$ son realizables, y z3 no les halla cuadrícula relajada. Una prueba para todo $m$ tendría que usar varias clases. Con $m = 11$, alcanza el eje partido. Los dos testigos no tienen $2w$ abajo en la cuadrícula 2. Así sirven para todo $Q$. Con $m = 13$, el eje partido tampoco alcanza: tres vectores realizables no lo tienen.

- *La cota (d) no baja con $n$.* Al quitar tres columnas, $\binom{n}{2}$ baja $3n - 6$. Una terna lleva solo $3m$ pares de $Q$. Con $m + 2 < n$, el vector reducido puede violar (d).
- *Sin (d), la región tiene vectores sin cuadrícula.* Por ejemplo, $(4, 5, 3, 1, 3, 0)$. El modo `sin_d` probó $4 \le n \le 7$ con $m \le 5$, y $4 \le n \le 6$ con $m = 6$ o $m = 7$. Todo vector sin cuadrícula viola (d).
- *La regla del Lema 3 falla en el cono.* El modo `cono` prueba $4 \le m \le 6$ y $7 \le n \le 2m + 3$. Muchos vectores reducidos salen de la región. Las cotas (e) y (f) también fallan en el cono. Algunos reducidos no tienen cuadrícula. Por ejemplo, $(10, 5, 6, 5, 0, 5)$ pierde una terna. Su reducido $(7, 5, 1, 5, 0, 5)$ viola (c) y no tiene cuadrícula.
- *Bloques de filas.* Una fila nula arriba conserva la validez. Una franja de $a$ sobre una fila nula también. Solo agregan $a$.
- *Bajar por filas y por columnas.* Probamos todas estas reducciones juntas: fila nula, franja, terna, par, columna nula y bloque genérico. Casi todo el cono baja a una región menor, pero no todo. Quedan 132 vectores con $m = 4$, 447 con $m = 5$, 1.348 con $m = 6$ y 3.792 con $m = 7$. Están en todo el cono. Por ejemplo, $(5, 6, 2, 1, 0, 10)$ tiene carga $nm$. Quitar una fila nula viola (e). La franja que respeta (e) viola (f). Quitar una columna nula viola (e). El modo `filas` de [segmentos/intentos.py](segmentos/intentos.py) da las cifras.

**La base con $m = 13$ (comprobado, sin revisión).** La región de la base tiene 91.999.883 vectores. Tres quedaron fuera de las dos clases iniciales.

- $(12, 13, 9, 32, 0, 0)$, con carga $155 = nm - 1$;
- $(14, 13, 10, 38, 0, 0)$, con carga $nm$;
- $(16, 13, 12, 43, 0, 0)$, con carga $nm$.

z3 responde `unsat` con la clase relajada y con el eje partido. Los tres cumplen las cotas (g) y (g′). **Los tres son realizables.** [segmentos/realizables_m13.py](segmentos/realizables_m13.py) da una configuración con cada uno. La controla sin SAT ni z3, como `realizables_m11.py`. Un revisor la controló también con un programa propio. En las tres, $T$ no tiene tres puntos alineados. Así ningún lema los descarta. **La base con $m = 13$ no cierra con las clases relajada y eje partido.** El Teorema 4 sigue con $m \le 12$. Los tres testigos con (R3″) están abajo. Los tres tienen $H = V = 0$ y $n$ par.

*La búsqueda de configuraciones.* Primero corrió [segmentos/realizable_mezcla.py](segmentos/realizable_mezcla.py). Fueron doce casos de grados, con z3 y dos horas cada uno. Ninguno terminó. [segmentos/realiza_sat.py](segmentos/realiza_sat.py) usa CaDiCaL, de python-sat. Cada columna de $T$ parte $Q$ en ternas y pares. Los tipos de $Q$ salen de los Lemas 7 y 9. Los tipos de $T$ cumplen $3e_t + 2c_t = n$, o $n - 1$ en $t^*$. Una columna llena tiene $e_t = 0$. El programa fija el emparejamiento de la primera columna llena. Ordena las demás columnas de cada clase. Halló cada configuración en menos de 30 segundos. Como control, da $v_5$ no realizable en sus diez subcasos, como el Lema 5. Da también una configuración con $v_A$. Estos cómputos no son parte de ninguna prueba.

*Unidades de $G_T^0$.* El modo `z3` de [segmentos/intentos.py](segmentos/intentos.py) admite (R3″). Así halla una cuadrícula válida para cada uno de los tres. El programa la controla. Usa unidades de $G_T^0$ en nueve, nueve y once filas. Esa clase pide que $G_T^0$ contenga esas unidades (MEZCLA, §1). El Teorema 4 no supone $T$ pavimento. La búsqueda sin (R3″) de ese modo dio `unknown` en una hora. `cuadricula_pb.relajado_q` sí da `unsat`.

**Actualización del 13 de diciembre.** El [lema de la cara reservada](CARA_RESERVADA.md) da las once unidades para todo $T$ de esos tres vectores. Su corolario da las de $Q$, incluso con rectas largas. [Revisión del argumento](REVISION_CARA_RESERVADA.md). Los tres testigos con (R3″) pasaron un [control independiente](CONTROL_CUADRICULAS_M13.md). Esto no revisa el resto de la base. Se conserva el enunciado del Teorema 4.

`bloques.py base 13` se cortó en $(12, 13, 10, 31, 1, 0)$. Su `assert` pide una cuadrícula o un lema. [segmentos/base_resto.py](segmentos/base_resto.py) sigue desde los testigos ya escritos. Hace los mismos pasos y anota los huecos sin cortar. Los testigos tienen 91.999.669 líneas, más 181 del resto. Sus huellas están en [segmentos/testigos_huellas.txt](segmentos/testigos_huellas.txt). La reducción con $30 \le n \le 60$ pasó: 1.591.470.459 vectores, todos en la región.

**Rectas largas en $Q$.** El Lema 5 de MEZCLA pide $Q$ pavimento. El [corolario sin pavimento](MEZCLA_SIN_PAVIMENTO.md) elimina esa hipótesis para el mismo rango de $m$ con la cara completa. El Teorema 4 conserva su enunciado.

**La mezcla completa.** Faltan $(3,1)$ con $(1,3)$.

**Intentos.**

- Una familia explícita para $m \ge 3$ usó ternas, pares, columnas sueltas y baldosas. Falló en muchos vectores con $n \ge 8$. Le faltaban cadenas de $w + a$ y baldosas corridas.
- La construcción del Teorema A con baldosas insertadas falló, por ejemplo, en $(8, 2, 1, 1, 4, 0)$.
- La inducción evita las familias explícitas. El cómputo exacto de la base reemplaza la búsqueda de patrones.
- Buscamos una descripción del aporte por columna de los bloques genéricos. Su cápsula convexa tiene 45 facetas con $m = 4$ y 54 con $m = 5$. Los coeficientes no siguen un patrón visible. Lo da el modo `facetas` de [segmentos/intentos.py](segmentos/intentos.py).

## 6. Reproducción

```
python3 segmentos/induccion.py base 2
python3 segmentos/induccion.py base 3
python3 segmentos/induccion.py base 4
python3 segmentos/induccion.py base 5
python3 segmentos/induccion.py base 6
python3 segmentos/induccion.py reduccion 3 120
python3 segmentos/induccion.py reduccion 4 100
python3 segmentos/induccion.py reduccion 5 80
python3 segmentos/induccion.py reduccion 6 60
python3 segmentos/induccion.py reduccion 7 60
python3 segmentos/induccion.py reduccion 8 60
python3 segmentos/induccion.py reduccion 9 60
python3 segmentos/induccion.py reduccion 10 60
python3 segmentos/induccion.py reduccion 11 60
python3 segmentos/induccion.py reduccion 12 60
python3 segmentos/induccion.py reduccion 13 60
python3 segmentos/induccion.py induccion 3 24
python3 segmentos/induccion.py induccion 4 26
python3 segmentos/induccion.py induccion 5 30
python3 segmentos/induccion.py induccion 6 20
python3 segmentos/induccion.py ideal 40
python3 segmentos/induccion.py sin_d 4,2 5,2 6,2 7,2
python3 segmentos/induccion.py sin_d 4,3 5,3 6,3 7,3 4,4 5,4 6,4 7,4 4,5 5,5 6,5 7,5 4,6 5,6 6,6 4,7 5,7 6,7
python3 segmentos/induccion.py cono 4
python3 segmentos/induccion.py cono 5
python3 segmentos/induccion.py cono 6
python3 segmentos/bloques.py base 2
python3 segmentos/bloques.py base 3
python3 segmentos/bloques.py base 4
python3 segmentos/bloques.py base 5
python3 segmentos/bloques.py base 6
python3 segmentos/bloques.py base 7
python3 segmentos/bloques.py base 8
python3 segmentos/bloques.py base 9
python3 segmentos/bloques.py base 10
python3 segmentos/bloques.py base 11
python3 segmentos/bloques.py base 12
python3 segmentos/bloques.py base 13 testigos_m13.gz
python3 segmentos/base_resto.py 13 testigos_m13.gz testigos_m13_resto.gz
python3 segmentos/intentos.py filas 3 4 5 6 7
python3 segmentos/intentos.py facetas 4 5
python3 segmentos/intentos.py anchos 9 10,12,13 4 5
python3 segmentos/intentos.py anchos 9 10,12,13 5 6
python3 segmentos/intentos.py z3 10,9,7,17,0,0
python3 segmentos/intentos.py anchos 10 4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23 4 5
python3 segmentos/intentos.py z3 19,10,54,5,4,0
python3 segmentos/intentos.py z3 19,10,54,6,2,0
python3 segmentos/intentos.py cota_f 19,10,54,5,4,0 19,10,54,6,2,0 10,9,7,17,0,0
python3 segmentos/intentos.py anchos 11 4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25 4 5
python3 segmentos/cuadricula_pb.py partido 12,11,12,24,0,0 12,11,10,25,0,1
python3 segmentos/realizables_m11.py z3
python3 segmentos/controla_z3.py
python3 segmentos/pares_libres.py
python3 segmentos/pares_libres.py 12,13,10,31,1,0 12,13,9,32,0,0 14,13,10,38,0,0 16,13,12,43,0,0
python3 segmentos/realiza_sat.py 10,9,7,17,0,0 1800
python3 segmentos/realiza_sat.py 12,11,12,24,0,0 1800
python3 segmentos/realiza_sat.py 12,13,9,32,0,0 1800
python3 segmentos/realiza_sat.py 14,13,10,38,0,0 1800
python3 segmentos/realiza_sat.py 16,13,12,43,0,0 1800 0/4
python3 segmentos/realizables_m13.py z3
python3 segmentos/intentos.py z3 12,13,9,32,0,0
python3 segmentos/intentos.py z3 14,13,10,38,0,0
python3 segmentos/intentos.py z3 16,13,12,43,0,0
```

Los registros están en `segmentos/induccion_*.log`, `segmentos/bloques_m*.log`, `segmentos/intentos_*.log`, `segmentos/cuadricula_pb_m11.log`, `segmentos/realizables_m11.log`, `segmentos/controla_z3.log`, `segmentos/base_resto_m13.log` y `segmentos/pares_libres.log`. Los de la búsqueda de configuraciones son `segmentos/realiza_sat.log`, `segmentos/realizables_m13.log`, `segmentos/realizable_mezcla_m13.log` y `segmentos/intentos_z3_m13.log`. El registro de `sin_d` con $m = 2$ es `induccion_sin_d_m2.log`. Con un tercer argumento, `bloques.py` guarda los testigos en un archivo gzip.

**Testigos y huellas.** Los testigos de `bloques.py base` con $m = 2$ a 12 pesan unos 850 MB comprimidos. No están en el repo. [segmentos/testigos_huellas.txt](segmentos/testigos_huellas.txt) da los bytes y las líneas de cada archivo. Da también el SHA-256 del contenido sin comprimir. Esa huella no depende del encabezado de gzip. Así se controla una copia regenerada con el mismo código y las mismas versiones. Con otra versión de z3, las líneas de z3 pueden cambiar. Entonces cambia la huella, y la copia puede valer igual. Los testigos de $m \le 8$ se regeneraron con el código actual. Sus registros coinciden con los del repo, salvo los tiempos.

**Cuadrículas de z3.** [segmentos/cuadriculas_z3.txt](segmentos/cuadriculas_z3.txt) guarda las 144 cuadrículas relajadas que halló z3. Son las de las bases con $m = 9$ a 12. Guarda también los dos ejes partidos de $m = 11$. [segmentos/controla_z3.py](segmentos/controla_z3.py) las controla sin llamar a z3. Necesita z3-solver instalado, porque `mezcla.py` lo importa. Usa los mismos controles que los testigos de bloques. Así esas 146 piezas de la base no dependen de la corrección de z3.

**Versiones.** Los cómputos usaron Python 3.12.7, numpy 2.4.6 y z3-solver 5.4.1.0. `realiza_sat.py` usó python-sat 1.9.dev27, con CaDiCaL 1.9.5.
