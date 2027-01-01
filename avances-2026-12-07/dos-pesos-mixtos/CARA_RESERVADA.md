# Una cara reservada y las unidades de la mezcla

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Sea $P$ un espacio lineal simple de rango tres con $v$ puntos y $L$ rectas.
Contamos también las rectas de dos puntos.
Sea $h$ el vector del dual. Ponemos $d=v-3$.
Una unidad es $(j,d-j,0)$ con $0\le j\le d$.
Juntas generan la cara $F=\{(x,y,0):x+y\le d\}$.

**Lema de la cara reservada.** Si hay a lo sumo una recta de tamaño $\ge3$, hay un ideal puro de serie $h$ que contiene $F$.
Si hay al menos dos, escribimos $K$ y $J+2$ para los dos mayores tamaños, contando empates.
Ponemos $k=v-1-K$. Basta
$$
 L-v\ \ge\ \lfloor k/2\rfloor+\binom{J+1}{2}. \tag{C}
$$
En particular, para todo $v$ basta $L\ge3v-8$.

Esto prueba una parte de la Conjetura F′ de [BANDAS, §3](BANDAS.md).
La [revisión de BANDAS, §3.3](REVISION_BANDAS.md) ya había comprobado los perfiles hasta 17 puntos.
La prueba que sigue es a mano. Tiene [revisión independiente por IA](REVISION_CARA_RESERVADA.md). No usa esa comprobación.

## 2. Prueba

Si hay a lo sumo una recta de tamaño $\ge3$, hay un punto fuera de todas ellas.
Vale el Lema F de BANDAS, incluso en el casi lápiz.
Supongamos que hay dos o más.
Fijemos una recta mayor $L_0$ y llamemos secundarias a todas las demás.
Tenemos $1\le J\le K-2$.
Las dos mayores se cortan en a lo sumo un punto.
Así $K+J+1\le v$ y $J\le k$.

**Objetivo.** Reservamos $F$.
Para el resto usamos $N=v-1$ y buscamos un ideal puro $G'$ de grado $N-3$ con serie
$$
 h'_i=h_{i+1}-(i+2)=\binom{i+2}{2}-
 \sum_{|A|\ge3}\binom{i+|A|-N+2}{2},\qquad 0\le i\le N-3.
$$
Aquí $A$ recorre las rectas de $P$. El binomio vale cero con argumento superior menor que dos.
Por BANDAS, §3, $F\cup(G'+e_z)$ sirve.
El descenso desde $z=1$ cae en $F$.
Los maximales de ambas piezas tienen grado $d$.

**Datos para D′.** Usamos el [informe de D′](../../continuacion-2026-11-27/informe.md), §§1 a 4.
No suponemos que exista un espacio de $N$ puntos con las mismas rectas largas.
El tablero tiene $K$ filas de largo $k=N-K$ y una de cada largo entre $1$ y $k-1$.
Para $i\ge1$ conservamos los datos del espacio original
$$
 R_i=\sum_{A\ne L_0} (|A|-1-i)^+,\qquad
 \beta_i=\#\{A\ne L_0: |A|-1\ge i+1\}.
$$
El área del tablero baja en $v-1$ respecto del original.
La demanda ponderada $2R_1+R_2+\cdots+R_J$ no cambia.
Por el Lema 1 del informe, el área menos la demanda pasa de $L-1$ a $L-v$.
Así (C) da exactamente la cota (2) del informe con el margen nuevo.
Además, para $1\le i\le J$ y $B=\beta_i\ge1$, la cota (1) original da
$$
 R_i-k\le 1+\binom B2-iB\le\binom B2. \tag{1}
$$

**Filas disponibles.** Aplicamos D′ con estos datos.
En el Lema 2 del informe hay que revisar el uso de $J\le k-1$, pues acá puede darse $J=k$.
En el primer fallo hipotético quedan $r\le p$ filas libres con $p$ niveles activos.
Hay $z\le J-p$ reservas previas.
Si sobrevive una fila de largo $k$, cada largo menor está libre o reservado.
Un retiro regular habría retirado antes todas las filas mayores.
Así hay por lo menos $k-z\ge p$ filas libres.
Si sobrevivieran dos de largo $k$, habría al menos $k-z+1>p$.
Por tanto los largos libres son distintos también en el caso de igualdad.
Al ordenarlos de menor a mayor, cada largo es su posición más la cantidad de reservas menores.
Sigue valiendo (4) del informe. El área libre es $\binom{r+1}{2}+X$, donde $X$ cuenta los pares de una reserva y una fila libre más larga.

El reparto de desperdicio $W$ del mismo lema solo usa las ofertas y el orden de los retiros.
Vale $W+X\le\lfloor k/2\rfloor+\binom J2-\binom p2$.
Por la identidad (3) del informe, la demanda restante es el área libre más $W$ menos $L-v$.
Por (C) es a lo sumo $p-J\le0$, absurdo.

**Cadenas.** La primera ronda ofrece $k$ en todos los niveles porque $K\ge J+2$.
El Lema 3 del informe solo necesita la última desigualdad de (1).
En efecto, si el nivel $i\ge2$ sigue activo con demanda positiva después de una ronda o más,
el número $c$ de sus pagos anteriores menores que $k$ cumple
$$
 c+(i+1)\binom c2\le R_i-k\le\binom{\beta_i}{2}.
$$
Luego $c<\beta_i\le\beta_{i-1}$.
La diferencia de los restos de los niveles $i-1$ e $i$ es $\beta_{i-1}-c>0$.
Inicialmente es $\beta_{i-1}>0$.
La Proposición 4 del informe da las cadenas.
Sus etiquetas decrecen estrictamente salvo empates en $k$.
Cada una ocupa una fila suficiente, dos para el primer nivel.

**Serie.** La §4 del informe arma los pisos de suma $N-s$ con $1\le s\le k$.
Un solo ladrillo mide a lo sumo $J+1<K\le N-s$.
Así cada piso tiene al menos dos partes.
Las escaleras anidadas dan un ideal puro $G'$ de grado $N-3$.
Para cada $c\ge2$ la cantidad total de partes de tamaño $c$ es
$t_c=R_{c-1}-R_c=\#\{A\ne L_0:|A|\ge c+1\}$.
Hasta grado $N-3$ la fórmula de las escaleras da
$$
 (1-y)^3 P_{G'}(y)\equiv
 1+\sum_{a=3}^{N-1}\big(t_a-t_{a-1}-[a=K]\big)y^{N-a}
 =1-\sum_{|A|\ge3} y^{N-|A|}
 \pmod {y^{N-2}}.
$$
No hace falta interpretar $t_1$ como cantidad de rectas.
Dividir por $(1-y)^3$ da exactamente $h'$ en todos los grados requeridos.

**Cota simple.** Los pares entre las dos mayores, fuera de su intersección, determinan rectas distintas de ambas y distintas entre sí.
Así $L\ge2+(K-1)(J+1)\ge2+(J+1)^2$.
Sumamos a $L\ge3v-8$. Resulta
$$
 2(L-v)\ge v-5+J^2+2J\ge v-3+J^2\ge k+J(J+1),
$$
pues $J\ge1$ y $k\le v-J-3$.
Esto implica (C). $\square$

## 3. Omitir unidades en $Q$

**Corolario del patrón.** Sean $S\subseteq\{0,\ldots,d\}$ sin índices consecutivos y $s=|S|$.
Supongamos que $P$ tiene al menos $s$ rectas de tamaño exactamente tres.
Reemplacemos $s$ de ellas por sus tres pares cada una.
Si el espacio resultante admite la cara entera, $P$ admite exactamente las unidades de fuera de $S$.
En particular basta $L+2s\ge3v-8$.

*Prueba.* Cada par sigue en una sola recta y el rango sigue siendo tres.
El número de rectas sube en $2s$.
Por la fórmula de [BANDAS, §1](BANDAS.md), la serie solo aumenta en grado $d$, en $s$.
Del ideal que contiene $F$ quitamos las unidades de $S$.
Son maximales. Solo un punto de grado $d-1$ en $F$ podría perder todos sus sucesores.
Sus dos sucesores en $F$ tienen índices consecutivos. Conserva al menos uno. $\square$

En una cuadrícula única de [MEZCLA, §1](MEZCLA.md), tomemos las columnas con $2w$ abajo.
Forman un conjunto $S$ sin índices consecutivos.
En efecto, si $j<n-3$ la altura es positiva y (R3) exige $w$ a la derecha.
La columna $n-3$ es la última posible para $2w$.
Además $s\le H_3$ y las $H_3$ rectas de tipo $(3,1)$ dan ternas distintas en $Q$.
Si el espacio modificado admite la cara entera, el corolario permite (R5) y todas las unidades de (R3′) a la vez.
En particular sirve si $H_3+C+H+2s\ge3n-8$.
Las rectas contadas por $H_3+C+H$ dan rectas distintas en $Q$.

## 4. Los tres vectores con $m=13$

**Probado.** En toda realización de cualquiera de los tres vectores de [INDUCCION, §5](INDUCCION.md), $T$ admite la cara entera.
Por el Lema 2 de MEZCLA, ambas restricciones tienen rango tres.
Las $C$ rectas de tipo $(2,2)$ dan $C$ rectas distintas de dos puntos en $T$.
Por tanto $L_T\ge C\ge32>3\cdot13-8=31$.
Al permutar las coordenadas obtenemos todas las unidades $(0,10-i,i)$ para $0\le i\le10$.
Para $Q$ también alcanza el conteo de rectas.

| $(n,m,H_3,C,H,V)$ | $H_3+C$ | $3n-8$ | $S$ en el testigo | filas que piden (R3″) |
|---|---:|---:|---|---|
| $(12,13,9,32,0,0)$ | 41 | 28 | 4 | 0 y 3 a 10 |
| $(14,13,10,38,0,0)$ | 48 | 34 | 3, 5 | 0 a 5 y 8 a 10 |
| $(16,13,12,43,0,0)$ | 55 | 40 | 2, 4, 8, 10 | 0 a 10 |

**Comprobado.** Las dos últimas columnas se leen de los [tres testigos](segmentos/intentos_z3_m13.log).
En los tres alcanza el corolario del patrón. Así las unidades requeridas existen incluso con rectas largas en $Q$ y en $T$.
El pegado usa directamente MEZCLA, §1. Su Corolario 3 pide además una conversión, innecesaria para testigos ya construidos.

**Intento con UNIDADES.** Para $u=11$ el [Teorema de las unidades](UNIDADES.md) pide $\sum_t\lambda_2(t)\ge143$.
Cada par de $T$ dentro de una recta de tamaño $\ge3$ resta dos al máximo de 156.
Bastan siete de esos pares para que el criterio deje de aplicar.
El [control independiente](CONTROL_CUADRICULAS_M13.md) exhibe realizaciones de los tres vectores con sumas 130, 138 y 138.
También verifica las tres tablas como formas en los pesos y arma 30 ideales de ejemplo.

**Límites.** El Teorema 4 queda con $m\le12$. Esta nota no revisa el resto de la base de $m=13$.
Tampoco da la Conjetura F′ en general. En un plano proyectivo $L=v$ y (C) falla.
