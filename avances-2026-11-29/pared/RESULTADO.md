# La pared: variante D′ relativa a un punto

Fecha: 29 de noviembre de 2026. Revisión: solo cómputo propio. Falta revisión independiente y humana.
Las rutas son relativas a la carpeta base del proyecto.
`UPP` abrevia `avances-2026-11-28/un-punto-pesado`. `UPP2` abrevia `avances-2026-11-28/un-punto-pesado-2`.
`PUD` abrevia `avances-2026-11-28/pesos-uno-y-dos`. `INF` abrevia `continuacion-2026-11-27/informe.md`.
`RAY` abrevia `avances-2026-11-29/rayos`.

## 0. Resumen

La conjetura de la pared NO quedó probada en general.
Quedó probada en clases nuevas, con hipótesis cerradas. Cada teorema da el teorema H:
$h(N(a)^*)$ es una O-sucesión pura para todo peso $a\ge1$ de $p$.

| Resultado | Estado |
|---|---|
| Lema 2.1: la pared lateral es el tablero D′ de $Q$ sin los triángulos de los rayos | probado |
| Lema 2.2: diccionario entre pilas con pared y marcas con sucesores | probado |
| Lema 2.3: toda pila con pared tiene masa final $\le\ell^*$ | probado |
| Lema 2.4: toda solución del lema P es un conjunto de marcas | probado |
| Lema S (separación) y teorema M: un grupo de rayos por un teorema previo, el resto por torres | probado |
| Teorema D (tablero interior): D′ corre dentro de $E$ con las torres reales de los rayos | probado salvo detalles: usa la forma numérica de la proposición 4 de `INF` |
| Corolario D1 (rayo dominante): $G\ge(\ell^*-1)(g'-\tfrac12)+\binom{\ell^*-1}{2}$ | probado salvo el mismo detalle |
| Corolario D2 (holgura): $W-G\ge\binom{\ell^*+1}{2}-1$ y $b_1\ge(W-G)(G-1)-\sum_{i<t}\binom{g_i}{2}+\lfloor k'/2\rfloor+\binom{\ell^*-1}{2}+1$ | probado salvo el mismo detalle |
| Lema 5.2: fusión, partición y caída de franjas | probado; 705 controles |
| Teorema C (cintas) y corolarios C1, C2: un tamaño de exterior, o dos seguidos | probado |
| Teorema HT (ranuras escalonadas) y teorema L (rayos largos) | probado |
| Teorema E3: toda exterior con a lo sumo tres puntos | probado |
| Teorema Q: exteriores de a lo sumo cuatro puntos, con capacidad | probado |
| Corolario Q4: $p$ en a lo sumo cuatro rectas | probado; un caso usa el teorema 10.1 de `PUD` |
| Teorema R (baldosas): un embaldosado de $E$ por rectángulos da una pila con pared | probado |
| Los teoremas D, M y 10.1′ cubren 15.835 de 15.836 perfiles medidos | evidencia |
| El perfil restante tiene certificado: lema S con 10.1′ en $A$ y programa entero en tres torres | evidencia (un caso) |
| Los criterios (B′) y "exterior" de `RAY` cubren ese perfil (sección 10) | evidencia |
| Lema U: obstrucción de ancho del teorema M (sección 10) | probado |
| El criterio HT depende del orden de los rayos; la evaluación por tamaño subestima el teorema M | evidencia |
| La unión con los criterios de `RAY` cubre todo par $(N,p)$ | falso: un par de 43 puntos en $\mathrm{PG}(2,8)$ queda afuera; tiene certificado propio |
| Conjetura de la pared en general | abierto |

Cuatro hallazgos cambian el mapa.

- La pared lateral es el tablero de D′ con las torres reales de los rayos (lema 2.1).
- El lema S pega soluciones: rayos cortos por D′ o por 10.1′, rayos largos por torres.
- El teorema D es la variante D′ pedida. Su terminación usa los lemas 1 a 3 de `INF`. La desigualdad (1) sale de un conteo de rectas.
- La unión con `RAY` cubre todo lo medido salvo un par de 43 puntos (sección 10). No hay prueba de cobertura.

## 1. Marco

### 1.1. Notación

$N$ es un espacio lineal simple de rango 3. $p$ es un punto. $Q=N\setminus p$ tiene $W$ puntos y rango 3.
Los rayos son las rectas por $p$. Sus tamaños sin $p$ son $g_1,\dots,g_t$, en un orden elegido.
Una exterior es una recta que evita $p$. $c_\ell$ cuenta las exteriores de $\ell$ puntos, con $\ell\ge2$.
$\ell^*$ es el mayor tamaño de exterior. Vale $\ell^*\le t$. Ponemos $m=\ell^*-1$.
$b_w=\#\{\text{exteriores con más de }w\text{ puntos}\}$ y $S_w=\sum_{w'\ge w}b_{w'}=\sum_{\text{ext}}(\ell-w)^+$.
$l_i=g_1+\cdots+g_i$, $h_j=l_{j-1}$ y $G_i=W-l_i$.
$E=E(g_1,\dots,g_t)$. La fila $y$ con $l_{i-1}\le y<l_i$ está en el bloque $i$. Su ancho es $G_i$.
La torre $j$, con $2\le j\le t$, son las columnas $[G_j,G_{j-1})$. Tiene ancho $g_j$ y altura $h_j$.
La torre $t$ queda a la izquierda. El bloque $i$ contiene las torres $i+1,\dots,t$.
Cada par de puntos de rayos distintos está en una sola exterior. Por eso
$$|E|=\sum_{i<j}g_ig_j=\sum_{\text{ext}}\binom{\ell}{2}=\sum_{w\ge1}w\,b_w=\sum_{w\ge1}S_w .\tag{1}$$

### 1.2. Criterio de filas

Partimos cada fila de $E$ en tramos consecutivos. Un extremo es la posición donde termina un tramo.
Regla de apoyo: cada extremo $e$ de la fila $y+1$ tiene el extremo $e$ o $e+1$ en la fila $y$.

**Criterio de filas** (lemas 0 y 1 de `UPP/RESULTADO.md`). Supongamos la regla de apoyo.
Supongamos exactamente $b_w$ tramos de ancho $w$, para cada $w\ge2$.
Entonces el teorema H vale para $(N,p)$ y todo $a\ge1$.
Por (1), los tramos de ancho 1 son entonces $b_1$. Llamamos certificado a tal partición.

**Lema 1.1 (extremos prohibidos).** La fila $y+1$ se apoya en la fila $y$ si y sólo si
ningún extremo de la fila $y+1$ cae en $c+1,\dots,c+w-2$, para cada tramo $[c,c+w)$ de la fila $y$.
Un tramo de ancho 1 o 2 no prohíbe nada.

*Prueba.* Sea $e$ una posición de la fila $y+1$. $e$ carece de apoyo cuando $e$ y $e+1$ no son extremos de la fila $y$. Sólo entonces.
Eso ocurre cuando $e$ y $e+1$ son interiores a un mismo tramo $[c,c+w)$: $c<e$ y $e+1<c+w$. $\square$

## 2. Las dos paredes

Hay dos formas de pegar el piso de $p$.

- Pared de abajo. Es la conjetura de la pared: una pila fina de $Q$ cuyo primer piso anida en $\pi_p$ con ventana 1.
- Pared lateral. Es el criterio de filas. La pared se pega en la cara $z=0$ de un ideal apilado en $y$.

Las dos dan el teorema H por el lema P de `UPP2/RESULTADO.md`.
Este trabajo prueba clases por la pared lateral. El teorema R usa la pared de abajo.

### 2.1. La pared lateral es un tablero D′ con torres reales

Para $l_{i-1}<s\le l_i$ ponemos $\delta(s)=l_i-s$. Es la torre real del rayo $i$: $g_i-1,\dots,1,0$.

**Lema 2.1.** Un certificado es una pila fina de $Q$ con estos datos.
Tiene $k=W-g_t$ pisos. El piso $s$ tiene masa $W-s$. Su primera parte mide $\delta(s)$; si $\delta(s)=0$ no hay tal parte.
Las demás partes son los tramos de la fila $s-1$, leídos de derecha a izquierda.
Las partes que no son torres de rayos cumplen los conteos $b_w$.
El tablero D′ de $(Q,L_0=\rho_t)$ es $E$ más un triángulo de lado $g_i-1$ por cada rayo $i<t$.
Un piso con una sola parte tiene escalera vacía. Ocurre en la última fila de un bloque cuando es un solo tramo.

*Prueba.* Sea $e$ la última columna del tramo de $(x,y)$. El lema 0 de `UPP` da la altura $W-2-y-e$ sobre esa celda.
La sección $y$ constante es la escalera de una composición de $W-1-y$. Sus cortes son $l=W-2-y-e$.
El menor es $l(y)-1-y=\delta(y+1)$, con $l(y)$ el menor corte de la pared mayor que $y$.
Un extremo $e'\in\{e,e-1\}$ de la fila $y+1$ da un corte $l'\in\{l-1,l\}$. Es la ventana 1.
La fila $s-1$ mide $W-s-\delta(s)$. El tablero D′ tiene $W-s$ celdas en el piso $s$. La diferencia es $\delta(s)$. $\square$

Lectura. La recta final es el último rayo. Las torres de los rayos son reales y van en secuencia.
Sólo las exteriores son virtuales. D′ es el caso de rayos unitarios salvo el último.

### 2.2. Pared de abajo: marcas con sucesores

Una celda de $E$ es $(x,y)$ con $0\le x<G_i$ para $y$ en el bloque $i$. Su grado es $x+y$.
Las esquinas de $E$ son las $t-1$ celdas de grado $W-2$.
Para $U\subseteq E$ ponemos $d_U(x)=\min\{|u|-|x|:u\in U,\ u\ge x\}$. La condición de conteo es
$$\#\{x\in E:d_U(x)=v\}=\sum_{\text{ext}}(\ell-1-v)^+\quad\forall v\ge0.\tag{M}$$

**Lema 2.2 (diccionario).** Son equivalentes:

1. Una pila fina de $Q$ con conteos correctos cuyo primer piso anida en $(g_1,\dots,g_t)$ con ventana 1.
2. Un conjunto $U\subseteq E$ que contiene las esquinas y cumple (M) y (S).
   (S): toda marca que no es esquina tiene una marca arriba o a la derecha.

El corte $l$ del piso $s$ es la marca $(W-s-l-1,\ l-1)$. El piso $s$ vive en la antidiagonal $x+y=W-2-s$.
La masa final es $2+\min\{|u|:u\in U\}$.

*Prueba.* (1)⇒(2). Sea $E_s$ la escalera del piso $s$, con $E_0=E$. Las ventanas dan $E_{s+1}\subseteq E_s$.
Las esquinas de $E_s$ son $(W-s-l-1,l-1)$, de grado $W-2-s$. Sea $U$ la unión de las esquinas.
Un corte $l$ del piso $s+1$ viene de un corte $l$ o $l+1$ del piso $s$. Son las celdas $u+e_1$ y $u+e_2$. Vale (S).
La altura del ideal sobre $x$ es $\max\{s:x\in E_s\}=W-2-|x|-d_U(x)$.
El paso 3 del lema 0 de `UPP` es una identidad. La serie de Hilbert es la correcta si y sólo si vale (M).
(2)⇒(1). Sea $E_s=\{x:|x|+d_U(x)\le W-2-s\}$. Por (S), sus maximales son las marcas de grado $W-2-s$.
$E_s$ es la escalera de la composición cuyos cortes son las marcas de esa antidiagonal.
(S) da las ventanas. Los grados con marcas forman un intervalo que termina en $W-2$.
El lema 0 de `UPP` da el ideal y la serie. $\square$

### 2.3. Por qué D′ sin cambios no sirve

**Lema 2.3.** Toda pila fina con pared (lema 2.2) tiene masa final $W_k\le\ell^*$.
Si todas las exteriores tienen dos puntos, entonces $U=E$ y la masa final es 2.

*Prueba.* Por (M), $d_U\le\ell^*-2$ en todo $E$. La celda $(0,0)$ tiene encima una marca $u$ de grado $\le\ell^*-2$.
Esa marca es un corte del piso $s=W-2-|u|\ge W-\ell^*$. Hay al menos $W-\ell^*$ pisos. $\square$

Consecuencia. D′ aplicado a $Q$ termina en la recta más larga de $Q$.
Supongamos que esa recta es un rayo con más de $\ell^*$ puntos. Entonces el resultado nunca anida en la pared de abajo.
En la pared lateral el problema desaparece: la recta final es un rayo y su torre es real.

### 2.4. Toda solución es un conjunto de marcas

**Lema 2.4.** Sea $\Gamma'\subset\mathbb N^3$ un ideal puro de grado $W-3$ con función de Hilbert $H_Q$. Supongamos su sección $z=0$ dentro de $E$.
Sea $h(x)$ la altura de $\Gamma'$ sobre $x\in E$. $U$ contiene las esquinas de $E$. También contiene las celdas $x$ con $h(x)\ge1$ y $|x|+h(x)=W-2$.
Entonces $h(x)=W-2-|x|-d_U(x)$ y vale (M). Recíprocamente, todo $U$ con las esquinas y (M) da tal ideal (lema 0 de `UPP`).

*Prueba.* Sea $h(x)\ge1$. La celda más alta sobre $x$ está debajo de un maximal $(u,z^*)$, de grado $W-3$, con $u\ge x$.
Como $h$ no crece, $z^*=h(x)-1=h(u)-1$. Luego $u\in U$ y $h(x)=W-2-|u|$.
Toda otra marca $u'\ge x$ que no es esquina cumple $h(x)\ge h(u')=W-2-|u'|$. Así $|u|$ es mínimo.
Si $h(x)=0$, ninguna marca que no sea esquina está sobre $x$. Las esquinas dan $d_U(x)=W-2-|x|$.
El paso 3 del lema 0 es una identidad entre la serie y el histograma de $d_U$. $\square$

Consecuencia: el teorema 10.1′ da un conjunto de marcas con (M). Los teoremas T y las pilas con pared también.
El orden de los rayos y la orientación de $E$ dependen del método. Trasponer $E$ invierte el orden.

## 3. Diseño de la variante y lema de separación

**Decisiones de diseño.**

1. Pared lateral. La recta final es el último rayo. Su torre y las de los demás rayos son reales (lema 2.1).
2. El orden de los rayos es creciente, salvo un grupo inicial $A$ tratado aparte (lema S).
3. Las exteriores se pagan de dos modos. Dentro de las torres, con franjas o ranuras (secciones 5 y 6).
   O con el Algoritmo D′ en un tablero interior de $E$ (sección 4).

**Lema S (separación).** Sea $1\le s<t$. Sean $A$ los rayos $1,\dots,s$ y $B$ los demás. Sea $N_A=p\cup\rho_1\cup\dots\cup\rho_s$.
Para cada exterior $L$ sea $\lambda_L=|L\cap N_A|$. Ponemos
$$b''_w=\#\{L:\ \max(\lambda_L,1)\le w\le|L|-1\}.$$
Supongamos:

- (a) un conjunto de marcas $U_A\subseteq E(g_1,\dots,g_s)$ con las esquinas y (M) para $(N_A,p)$;
- (b) un certificado de filas en $E(l_s,g_{s+1},\dots,g_t)$ con $b''_w$ tramos de ancho $w$, para $w\ge2$.

Entonces vale el teorema H para $(N,p)$ y todo $a$.

*Prueba.* Sea $E_R=\{(x,y)\in E:x\ge G_s\}$ y $E_L=\{x<G_s\}$.
$E_R$ es $E(g_1,\dots,g_s)$ corrida $G_s$ columnas. $E_L$ es $E(l_s,g_{s+1},\dots,g_t)$.
Ponemos $U=U_L\cup(U_A+(G_s,0))$, con $U_L$ los extremos derechos de los tramos de (b).
Las esquinas de $E$ son las de las dos partes.
Una celda de $E_R$ sólo tiene celdas de $E_R$ arriba o a la derecha. Allí $d_U=d_{U_A}$.
Sea $x\in E_L$ y $u=(x',y')\in E_R$ una marca sobre $x$. La celda $(G_s-1,y')$ es final de fila en $E_L$.
Es una marca de $U_L$, está sobre $x$ y tiene grado menor que $u$. Luego $d_U=d_{U_L}$ en $E_L$.
Por el lema 1 de `UPP`, en $E_L$ hay $\sum_{w>v}b''_w$ celdas a distancia $v$.
En $E_R$ hay $\sum_L(\lambda_L-1-v)^+$. La suma es $\sum_L(|L|-1-v)^+$. Vale (M). Aplicamos el lema 0 de `UPP`. $\square$

La demanda $b''$ es virtual. Una exterior con $\lambda_L\le1$ aporta una recta entera.
Una exterior con $\lambda_L\ge2$ aporta sólo los anchos $\lambda_L,\dots,|L|-1$.

**Teorema M (mixto).** Supongamos un corte $A\mid B$ de los rayos tal que:

- (a) $(N_A,p)$ tiene solución por cualquier método: el teorema 10.1′ de `PUD`, un teorema de este informe, o un caso trivial;
- (b) las torres de $B$ cumplen el criterio HT (sección 6) para la demanda $b''$.

Entonces vale el teorema H para $(N,p)$ y todo $a$.
Casos de (a) sin hipótesis: $A$ es un solo rayo; $Q_A$ es colineal; todos los rayos de $A$ son unitarios.
En el último caso $(N_A,p)$ sale del teorema A de `INF` (D′), por el lema 2.1.

*Prueba.* La solución de $(N_A,p)$ es un conjunto de marcas (lema 2.4). Vive en $E$ de algún orden de $A$. Usamos ese orden.
El teorema HT vale para toda demanda (sección 6). Sus filas terminan en un extremo. Aplicamos el lema S. $\square$

**Corolario M1 (cerrado).** Sea $q=m''\,|E''|/b''_1$. En el teorema M, (b) vale si todo rayo de $B$ tiene al menos $q$ puntos.
Aquí $|E''|=\sum_{j\in B}g_jh_j$. $b''_1$ cuenta las exteriores con a lo sumo un punto en $A$. $m''\le\ell^*-1$ es el mayor ancho de $b''$.
La prueba es la del teorema L (sección 6), con $b''$ en lugar de $b$.

## 4. Tablero interior: D′ dentro de $E$

Esta es la variante D′ relativa a $p$ en sentido literal.
Ordenamos los rayos en forma creciente. Sean $G=g_t$, $g'=g_{t-1}$, $k=W-G$ y $K_0=G-g'+1$.

**Lema 4.1.** Sea $1\le c\le K_0$. El tablero D′ de $c$ filas completas y $k$ niveles cabe en $E$. Queda pegado a la izquierda.
En columnas: la fila $y$ de $E$ contiene las celdas $x<c+k-1-y$.

*Prueba.* La fila $y$ del bloque $i\le t-1$ mide $G_i=W-g_i-l_{i-1}$, con $l_{i-1}\le y$ y $g_i\le g'$. Luego $G_i+y\ge W-g'=k+K_0-1$. $\square$

**Teorema D (tablero interior).** Usamos una de dos variantes.

- Variante 1 (recta final virtual). Pide $K_0\ge\ell^*$. Datos de D′: $K=K_0$, $k$ niveles, y como secundarias todas las exteriores de tres o más puntos.
- Variante 2 (triángulo). Datos de D′: $K=\ell^*$, $k'=k-\ell^*+1\ge1$ niveles, y como secundarias las demás exteriores de tres o más puntos.
  La exterior más larga es la recta final. Sus tramos $\ell^*-1,\dots,1$ ocupan las últimas $\ell^*-1$ filas.

Supongamos que los datos cumplen las cuatro propiedades del lema 1 de `INF`:
$J\le\min(K-2,k_D-1)$, la identidad de áreas con $b$ definido por ella, (1) y (2).
Entonces D′ termina. Sus pisos, leídos de derecha a izquierda, llenan el tablero. Las celdas de $E$ fuera del tablero son unidades.
Resulta un certificado de filas. Vale el teorema H para $(N,p)$ y todo $a$.

*Prueba.* Las pruebas de `INF` sólo usan las cuatro propiedades del lema 1. Son los lemas 2 y 3 y la proposición 4. D′ termina y da las cadenas.
La sección 4 de `INF` da los pisos $s=1,\dots,k_D$, con masa $K+k_D-s$ y ventana 1.
La fila $y=s-1$ del tablero mide $K+k_D-1-y$. La leemos de derecha a izquierda: un corte $l$ del piso da el extremo $e=K+k_D-s-l$.
Un corte $l'\in\{l,l-1\}$ del piso $s+1$ da el extremo $e'\in\{e-1,e\}$. El final de cada fila se apoya en el final de la fila anterior.
En la variante 2, la fila $k'+j$ es un solo tramo de ancho $\ell^*-1-j$. Su extremo se apoya en el final de la fila anterior.
Fuera del tablero todo son unidades. El final del tablero baja una columna por fila. Se apoya en el final anterior.
El final de fila de $E$ cae en las unidades o en el final del tablero. Vale la regla de apoyo.
Conteo. Los pisos de D′ tienen $\#\{L\ne L_0:|L|>c\}$ partes de tamaño $c\ge2$ (sección 4 de `INF`).
En la variante 2 se suma un tramo de cada ancho $1,\dots,\ell^*-1$. El total es $b_c$. Aplicamos el criterio de filas. $\square$

Detalle pendiente de revisión: la proposición 4 de `INF` está escrita para un espacio lineal.
Aquí se usa para datos numéricos. La sección 6.7 de `INF` ya la usa así, con pesos.
`virtual_dprima.py chico 110` controla la forma numérica: 140.483 datos de área hasta 110.
En los 40.145 con (1) y (2), D′ termina. Registro: `registros/dprima_numerico_110.log`.

**Lema 4.2 (la desigualdad (1) sale de un conteo de rectas).** En la variante 1 vale (1): para $1\le i\le J$ y $B=\beta_i$,
$$R_i-k\le\binom B2-iB .$$

*Prueba.* Sean $\mathcal B$ las exteriores de al menos $i+2$ puntos. Son $B$. Sea $R=\rho_t$.
Cada exterior tiene a lo sumo un punto en $R$. Luego $\sum_{L\in\mathcal B}(|L|-1)\le\sum_{L\in\mathcal B}|L\setminus R|$.
Un punto fuera de $R$ con multiplicidad $v\ge1$ aporta $v-1\le\binom v2$ repeticiones. Dos rectas comparten a lo sumo un punto.
Hay $k$ puntos fuera de $R$. Entonces $\sum_{L\in\mathcal B}(|L|-1)\le k+\binom B2$. Restar $iB$ da (1). $\square$

**Corolario D1 (rayo dominante).** Sean $G$ el rayo mayor y $g'$ el segundo. Supongamos
$$G\ \ge\ (\ell^*-1)\Big(g'-\frac12\Big)+\binom{\ell^*-1}{2}\qquad\text{y}\qquad G\ge g'+\ell^*-1 .$$
Entonces vale el teorema H para todo $a$ (con el detalle pendiente del teorema D).

*Prueba.* Usamos la variante 1. $K_0\ge\ell^*$ da $J=\ell^*-2\le K_0-2$. Además $J\le k-1$, porque $k\ge t-1\ge\ell^*-1$.
(1) es el lema 4.2. Falta (2): $b\ge\lfloor k/2\rfloor+\binom J2+J=\lfloor k/2\rfloor+\binom{\ell^*-1}{2}$.
Aquí $b=b_1-X$, con $X=|E|-K_0k-\binom k2=(g'-1)k-\sum_{i<t}\binom{g_i}{2}$ las celdas de $E$ fuera del tablero.
Por el lema 6.1, $b_1\ge kG/(\ell^*-1)\ge k(g'-\tfrac12)+k\binom{\ell^*-1}{2}/(\ell^*-1)\ge(g'-1)k+\tfrac k2+\binom{\ell^*-1}{2}$. $\square$

**Lema 4.3 ((1) es gratis en tableros grandes).** Sean $K$ y $k_D$. Supongamos rectas secundarias de a lo sumo $K$ puntos.
Si $k_D\ge\binom K2$, vale (1) para todo $i$.

*Prueba.* Sean $B=\beta_i$ rectas con al menos $i+2$ puntos. Entonces $R_i+iB=\sum(|L|-1)\le B(K-1)$.
Además $B(K-1)-\binom B2=B(2K-1-B)/2\le\binom K2\le k_D$. Luego $R_i-k_D\le\binom B2-iB$. $\square$

**Corolario D2 (holgura de exteriores).** Sean $G$ el rayo mayor, $k=W-G$ y $k'=k-\ell^*+1$. Supongamos
$$k'\ge\binom{\ell^*}{2}\qquad\text{y}\qquad b_1\ \ge\ k(G-1)-\sum_{i<t}\binom{g_i}{2}+\Big\lfloor\frac{k'}{2}\Big\rfloor+\binom{\ell^*-1}{2}+1 .$$
Entonces vale el teorema H para todo $a$ (con el detalle pendiente del teorema D).

*Prueba.* Usamos la variante 2. Las secundarias tienen a lo sumo $\ell^*=K$ puntos. El lema 4.3 da (1).
$J\le\ell^*-2=K-2$ y $J\le k'-1$. El área del tablero es $A=\binom{k+1}{2}-\binom{\ell^*}{2}$.
Las celdas de $E$ fuera del triángulo son $|E|-\binom{k+1}{2}=k(G-1)-\sum_{i<t}\binom{g_i}{2}$.
La identidad de áreas da $b=b_1-1-k(G-1)+\sum_{i<t}\binom{g_i}{2}$.
La hipótesis da $b\ge\lfloor k'/2\rfloor+\binom{\ell^*-1}{2}\ge\lfloor k'/2\rfloor+\binom J2+J$. Es (2). $\square$

Lectura. El corolario D2 pide muchas exteriores: casi todas las rectas por los puntos del rayo mayor deben tener dos puntos.
Vale cuando los rayos son cortos frente al tamaño de $Q$. Cubre exteriores más largas que todos los rayos.
Cubre las tres clases de grillas que piden puentes en `UPP2`. Cubre todas las grillas medidas (sección 8).

## 5. Franjas y cintas dentro de las torres

### 5.1. Franjas con corte deslizante

Una franja de ancho $a\ge2$ ocupa $a$ columnas seguidas de una torre $j$. Ocupa toda su altura $h_j$.
Sus filas son composiciones de $a$ de estos tipos:

- $U=(a)$: un solo tramo.
- $S_i=(i,a-i)$, con $1\le i\le a-1$: corte en la posición $i$.
- $F=(a/2,1,\dots,1)$, sólo para $a$ par.
- $1^a$: unidades.

**Lema 5.1 (transiciones).** Dentro de una franja, estas subidas de una fila cumplen la regla de apoyo:
$S_i\to S_i$; $S_i\to S_{i-1}$; cualquier fila $\to U$; cualquier fila $\to S_{a-1}$; $1^a\to$ cualquier fila; $F\to U$; $F\to S_{a-1}$.

*Prueba.* Los bordes de la franja son extremos en todas las filas. Subir a $U$ sólo borra extremos.
El extremo $a-1$ se apoya en el borde $a$. El extremo $i-1$ se apoya en el extremo $i$.
Sobre $1^a$ todo extremo tiene apoyo. $F$ tiene los extremos $a/2,\dots,a$. $\square$

**Lema 5.2 (fusión, partición y caída).** Sea $I=[c,c+a)$ un intervalo de columnas. Supongamos que $c$ y $c+a$ son extremos en las filas $y$ e $y+1$.
En cada caso la fila $y+1$ se apoya en la fila $y$ dentro de $I$.

- Fusión. La fila $y+1$ es $U$ o $S_{a-1}$ en $I$. La fila $y$ es cualquiera.
- Partición. La fila $y$ es $S_i$ en $I$. La fila $y+1$ parte $I$ en dos franjas, de anchos $a_1$ y $a-a_1$, con $a_1\in\{i-1,i\}$.
  La franja izquierda empieza con $U$. Si $a_1=i$ también puede empezar con $S_{a_1-1}$.
  La franja derecha empieza con $U$ o con el corte en su penúltima posición.
- Caída. La fila $y$ es la última de una torre cuyo borde izquierdo es $c+a_1$, con $0<a_1<a$. La fila $y$ es $S_i$ en $I$, con $i\in\{a_1,a_1+1\}$.
  La fila $y+1$ termina en $c+a_1$. En $[c,c+a_1)$ es $U$. Si $i=a_1$ también puede ser $S_{a_1-1}$.

*Prueba.* Usamos el lema 1.1. Fusión: el único extremo interior posible es $c+a-1$, y se apoya en $c+a$.
Partición: los tramos de abajo prohíben $c+1,\dots,c+i-2$ y $c+i+1,\dots,c+a-2$.
El corte nuevo $c+a_1$ vale $c+i$ o $c+i-1$. No está prohibido. El extremo $c+a-1$ tampoco.
El extremo $c+a_1-1$ está permitido sólo si $a_1=i$.
Caída: el final $c+a_1$ se apoya en el extremo $c+i$. Lo demás es como en la partición. $\square$

El lema 5.2 permite franjas que cruzan el borde de dos torres. Es el mecanismo de los puentes del teorema TP de `UPP2`.
El teorema C no lo usa. La sección 9 muestra un caso que lo necesita.

**Contenido.** Un medio ciclo es $S_{a-1},S_{a-2},\dots,S_{(a+1)/2}$, para $a$ impar.
Sus tramos tienen los anchos $1,\dots,a-1$, una vez cada uno.
Un ciclo es $S_{a-1},\dots,S_1$. Sus tramos tienen los anchos $1,\dots,a-1$, dos veces cada uno.
Llamamos contenido a un juego de anchos $1,\dots,a-1$. Una recta de $a$ puntos es un contenido.
Una recta de $a+1$ puntos es un contenido más una fila $U$.

**Cinta.** La cinta $a$ es la lista de todas las franjas de ancho $a$, torre por torre.
Su largo es $L_a=\sum_jh_j\,n_{a,j}$, con $n_{a,j}$ franjas de ancho $a$ en la torre $j$.
La cinta lleva $x_a$ rectas de $a$ puntos e $y_a$ rectas de $a+1$ puntos. Sea $n=x_a+y_a$.
Sus filas, de abajo hacia arriba, son:
unidades de relleno; $F$ si $a$ es par y $n$ impar; $y_a$ filas $U$;
si $a$ es par y $n$ impar, el tramo $S_{a-1},\dots,S_{a/2+1}$; después $n$ medios ciclos ($a$ impar) o $\lfloor n/2\rfloor$ ciclos ($a$ par).
La lista se corta en trozos de largo $h_j$. Cada trozo llena una franja, de abajo hacia arriba.
Las filas de contenido son
$$\rho_a=\Big\lceil\frac{x_a(a-1)+y_a(a+1)}{2}\Big\rceil\quad(a\ge3),\qquad\rho_2=y_2 .$$
Para $a=2$ la cinta sólo lleva los dominós $U=(2)$ de las rectas de tres puntos.

### 5.2. Teorema de las cintas

**Teorema C.** Sea $g_1,\dots,g_t$ un orden de los rayos. Supongamos enteros $n_{a,j}\ge0$, para $a\ge2$ y $2\le j\le t$,
y enteros $0\le x_\ell\le c_\ell$, para $\ell\ge3$. Pongamos $y_a=c_{a+1}-x_{a+1}$ y $x_2=0$. Supongamos
$$\sum_aa\,n_{a,j}\le g_j\quad\forall j,\qquad\sum_jh_j\,n_{a,j}\ \ge\ \rho_a\quad\forall a\ge2 .$$
Entonces el teorema H vale para $(N,p)$ y todo $a\ge1$.

*Prueba.* Ponemos las franjas en cada torre, desde su borde izquierdo. Las columnas sobrantes son unidades.
Llenamos las franjas con las cintas. La segunda desigualdad da lugar para el contenido.
Apoyo. Los bordes de franjas y torres son extremos en todas sus filas. Dentro de una franja valen las transiciones del lema 5.1.
El relleno queda abajo. $F$ queda sobre una fila de unidades o en la fila 0.
Un trozo puede empezar en cualquier fila de la lista. En efecto, empieza en la fila 0 de $E$.
Al terminar un bloque, el nuevo final de fila es el borde izquierdo de una torre. Ya era extremo.
Conteo. Sea $w\ge2$. La cinta $a$ aporta $n$ tramos de ancho $w$ si $w\le a-1$, e $y_a$ tramos si $w=a$.
Con $a$ par y $n$ impar, el contenido suelto usa $S_{a-1},\dots,S_{a/2+1}$ y $F$: anchos $2,\dots,a-1$ una vez.
Una recta de $\ell$ puntos está en la cinta $\ell$ o en la cinta $\ell-1$. En ambas aporta los anchos $2,\dots,\ell-1$.
El total de tramos de ancho $w$ es $\sum_{\ell>w}c_\ell=b_w$. Aplicamos el criterio de filas. $\square$

### 5.3. Corolarios cerrados

**Corolario C1 (un solo tamaño).** Supongamos que toda exterior tiene exactamente $\ell\ge3$ puntos.
Supongamos que todos los rayos salvo uno tienen tamaño de la forma $\alpha(\ell-1)+\beta\ell$, con $\alpha,\beta\ge0$.
Entonces vale el teorema H para todo $a$.

*Prueba.* El rayo libre va primero. La torre $j$ recibe $\alpha_j$ franjas de ancho $\ell-1$ y $\beta_j$ de ancho $\ell$.
Sean $L'=\sum h_j\alpha_j$ y $L=\sum h_j\beta_j$. Por (1), $(\ell-1)L'+\ell L=c\,\ell(\ell-1)/2$, con $c=c_\ell$.
Entonces $\ell-1$ divide a $2L$. Ponemos $x_\ell=2L/(\ell-1)$. Resulta $L'=(c-x_\ell)\ell/2$ y $0\le x_\ell\le c$.
Ambos números de filas son enteros. Así $\rho_\ell=L$ y $\rho_{\ell-1}=L'$. Vale el teorema C con igualdad. $\square$

Ejemplos: planos proyectivos y afines de cualquier orden, sistemas de Steiner $S(2,\ell,v)$,
y diseños divisibles por grupos con bloques de $\ell$ puntos y grupos en $\langle\ell-1,\ell\rangle$.
Los grupos son los rayos. Pueden ser desiguales. Este último caso es nuevo.

**Corolario C2 (dos tamaños seguidos).** Supongamos que toda exterior tiene $\ell$ o $\ell+1$ puntos, con $\ell\ge3$.
Sea $g_j=\alpha_j(\ell-1)+\beta_j\ell+\gamma_j(\ell+1)$ para $j\ge2$. Sean $L'=\sum h_j\alpha_j$ y $L''=\sum h_j\gamma_j$.
Supongamos que $\ell$ divide a $2L'$ y a $2L''$, con $2L'/\ell\le c_\ell$ y $2L''/\ell\le c_{\ell+1}$.
Entonces vale el teorema H para todo $a$. En particular vale si $\ell$ divide a todos los $g_j$ con $j\ge2$.

*Prueba.* Ponemos $y_{\ell-1}=2L'/\ell$ y $x_{\ell+1}=2L''/\ell$. Las cintas $\ell-1$ y $\ell+1$ quedan exactas.
La cinta $\ell$ lleva el resto: $x_\ell=c_\ell-y_{\ell-1}$ e $y_\ell=c_{\ell+1}-x_{\ell+1}$.
Por (1) su largo es $(x_\ell(\ell-1)+y_\ell(\ell+1))/2$. Es entero, y el redondeo no hace falta. $\square$

Ejemplos. Plano proyectivo de orden $q$ menos un punto: rayos $q,\dots,q,q-1$ y exteriores de $q$ y $q+1$ puntos.
El rayo de $q-1$ va primero. Todas las torres miden $q$. Es el corolario T3 de `UPP2`, para todo $q$.
Plano afín de orden $q$ más un punto del infinito, con $p$ afín: rayos $(q-1)^q$ y uno de $q$.
Un rayo de $q-1$ va primero y el de $q$ al final. Resulta $2L'/\ell=(q-1)^2\le c_q=q(q-1)$.
Con $q=4$ es el ejemplo donde falla el teorema T de `UPP2` (rayos $(4,3,3,3,3)$).

## 6. Ranuras escalonadas, rayos largos y exteriores cortas

### 6.1. Teoremas HT y L

Una ranura escalonada de base $a\ge2$ ocupa $a$ columnas seguidas de una torre $j$.
Tiene etiquetas $h_j\ge u_2\ge u_3\ge\cdots\ge u_a\ge0$.
En las $u_w$ filas de arriba su tramo principal mide al menos $w$. Las demás celdas son unidades.
Al subir, el tramo principal sólo crece. Sólo se borran extremos.

**Teorema HT.** Sea $b''_w\ge0$ una demanda cualquiera en un tablero $E(g_1,\dots,g_t)$, con $\sum_ww\,b''_w=|E|$. Sea $S''_w=\sum_{w'\ge w}b''_{w'}$.
Supongamos ranuras escalonadas con bases $a_c$ en torres $j_c$, con $\sum_{j_c=j}a_c\le g_j$ y, para todo $w\ge2$,
$$\sum_{c\,:\,a_c\ge w}h_{j_c}\ \ge\ S''_w .$$
Entonces hay un certificado de filas con $b''_w$ tramos de ancho $w$. Toda fila termina en un extremo.
Con $b''=b$ vale el teorema H. El teorema T de `UPP2` es un caso particular.

*Prueba.* Elegimos las etiquetas del nivel más alto al nivel 2.
En el nivel $w$ cada ranura con $a_c\ge w$ recibe $u_{c,w}\in[u_{c,w+1},h_{j_c}]$, con suma $S''_w$.
Es posible porque $\sum_cu_{c,w+1}=S''_{w+1}\le S''_w\le\sum_{a_c\ge w}h_{j_c}$.
Hay $S''_w$ tramos de ancho al menos $w$. Luego hay $b''_w$ tramos de ancho $w$.
La regla de apoyo vale porque sólo se borran extremos. $\square$

**Teorema L (rayos largos).** Supongamos que todos los rayos salvo uno tienen al menos
$$(\ell^*-1)\,\frac{|E|}{b_1}$$
puntos. Aquí $b_1$ cuenta todas las exteriores. Entonces vale el teorema H para todo $a$.
Como $|E|/b_1\le\binom{\ell^*}{2}$ y $\ell^*\le t$, alcanza con $\ell^*(\ell^*-1)^2/2$ puntos, o con $t(t-1)^2/2$.

*Prueba.* El rayo libre va primero. En la torre $j$ ponemos $\lambda_w=\lceil g_jS_w/|E|\rceil$, para $2\le w\le m$.
$\lambda_w$ no crece con $w$. Tomamos $\lambda_2$ ranuras; la número $i$ tiene base $1+\#\{w:\lambda_w\ge i\}\ge2$.
Así hay exactamente $\lambda_w$ ranuras de base al menos $w$.
La suma de bases es $2\lambda_2+\lambda_3+\cdots+\lambda_m\le g_j(2S_2+S_3+\cdots+S_m)/|E|+m$.
Por (1), $2S_2+S_3+\cdots+S_m=|E|-b_1$. La suma de bases es a lo sumo $g_j-g_jb_1/|E|+m\le g_j$.
La capacidad del nivel $w$ es $\sum_jh_j\lambda_w\ge S_w\sum_jh_jg_j/|E|=S_w$. Aplicamos HT. $\square$

El teorema L no pide nada a las exteriores. Cubre el régimen donde falla (★) del teorema 10.1′.

### 6.2. Exteriores de a lo sumo tres y cuatro puntos

**Teorema E3.** Supongamos que toda exterior tiene a lo sumo tres puntos. Entonces vale el teorema H para todo $a$.

*Prueba.* Ordenamos los rayos en forma creciente. $G(y)$ es el ancho de la fila $y$.
Ponemos $c_3$ dominós en las filas, desde la izquierda. El resto son unidades.
Por el lema 1.1 no hay extremos prohibidos. Falta ver que los dominós caben. Por (1), $3c_3\le|E|$.
Si $g_t\ge2$, toda fila mide al menos 2 y $\lfloor G/2\rfloor\ge G/3$. Entonces $\sum_y\lfloor G(y)/2\rfloor\ge|E|/3\ge c_3$.
Si $g_t=1$, los anchos son $W-1,\dots,1$. Entonces $\sum_y\lfloor G(y)/2\rfloor=\lfloor(W-1)^2/4\rfloor\ge W(W-1)/6=|E|/3$, para $W\ge3$. $\square$

**Corolario E3.1.** Supongamos $p$ en a lo sumo tres rectas. Entonces vale el teorema H para todo $a$.
En efecto, una exterior corta cada rayo a lo sumo una vez. Esto incluye tres rectas largas por $p$.

**Lema 6.1.** Sea $G$ el tamaño de un rayo $R$ y $k=W-G$. Entonces $b_1\ge kG/(\ell^*-1)$.

*Prueba.* Hay $kG$ pares $(x,v)$ con $x\notin R$ y $v\in R$. Cada par está en una exterior.
Una exterior tiene a lo sumo un punto en $R$ y a lo sumo $\ell^*-1$ fuera. $\square$

**Teorema Q.** Supongamos que toda exterior tiene a lo sumo cuatro puntos.
Ordenamos los rayos en forma creciente. Supongamos $g_t\ge3$ y
$$c_4\ \le\ \sum_{j=2}^t\lfloor g_j/3\rfloor\,h_j .$$
Entonces vale el teorema H para todo $a$.

*Prueba.* Una casilla son tres columnas seguidas de una torre. La torre $j$ tiene $\lfloor g_j/3\rfloor$ casillas, desde su borde izquierdo.
Ponemos los $c_4$ triples en casillas. En cada casilla los triples ocupan las filas de arriba.
Llenamos primero la casilla de las columnas 0, 1, 2, de arriba hacia abajo. Después las otras.
Las celdas sin triple son libres. En cada fila forman tramos libres maximales.
Un tramo libre de largo $r$ aloja hasta $\lfloor r/2\rfloor$ dominós. Sea $o$ la cantidad de tramos libres impares.
Los dominós caben si $(|E|-3c_4-o)/2\ge c_3+c_4$. Por (1) eso es $o\le b_1$.
Si $c_4\ge k$, toda fila empieza con un triple. Cada tramo libre sigue a un triple distinto. Así $o\le c_4\le b_1$.
Si $c_4<k$, todos los triples están en la primera casilla. Cada fila tiene un solo tramo libre. Así $o\le k\le b_1$, por el lema 6.1.
Apoyo. Sólo los triples prohíben extremos (lema 1.1). Sobre un triple hay otro triple o termina su torre.
Un dominó puede cruzar el borde de una torre. Entonces el final de la fila de arriba se apoya en su extremo. $\square$

**Corolario Q4.** Supongamos $p$ en a lo sumo cuatro rectas. Entonces vale el teorema H para todo $a$.

*Prueba.* Con $t\le3$ es el corolario E3.1. Sea $t=4$ y $g_1\le g_2\le g_3\le g_4$.
Si $g_4\le2$, todos los rayos miden a lo sumo 2. Es el teorema 10.1 de `PUD/RESULTADO.md`.
Además $N$ tiene a lo sumo 9 puntos. El catálogo completo tiene certificado de filas (sección 8).
Sea $g_4\ge3$. Una exterior de cuatro puntos corta los cuatro rayos. Luego $c_4\le g_1g_2$.
La capacidad es $C=\lfloor g_2/3\rfloor g_1+\lfloor g_3/3\rfloor(g_1+g_2)+\lfloor g_4/3\rfloor(g_1+g_2+g_3)$.
Si $g_2\ge4$: $C\ge\frac{g_2-2}{3}\,(3g_1+3g_2)=(g_2-2)(g_1+g_2)\ge g_1g_2$.
Si $g_2=3$: $C\ge3g_1+9\ge g_1g_2$. Si $g_2\le2$: $C\ge g_1+2g_2\ge g_1g_2$.
Vale la hipótesis del teorema Q. $\square$

## 7. Baldosas: un teorema para la pared de abajo

Una baldosa es un rectángulo de celdas de $E$, con $\alpha$ columnas y $\beta$ filas.
Marcamos su fila de arriba y su columna derecha. Sea $b=\min(\alpha,\beta)$ y $d=|\alpha-\beta|$.
El contenido de la baldosa es $(1-d)[b]+(d+1)[b+1]$. Aquí $[\ell]$ es una recta de $\ell$ puntos y $[1]=0$.
Un cuadrado $b\times b$ vale $[b]+[b+1]$. Un rectángulo $(b+1)\times b$ vale $2[b+1]$.

**Teorema R (baldosas).** Supongamos $E(g_1,\dots,g_t)$ partido en baldosas.
Supongamos que la suma de contenidos es $\sum_\ell c_\ell[\ell]$.
Entonces las marcas cumplen (S) y (M). Por el lema 2.2 hay una pila fina de $Q$ con pared.
Vale la conjetura de la pared para $(N,p)$, en la forma de pisos.

*Prueba.* Distancias. Sea $x$ una celda de una baldosa. Todo camino hacia arriba o a la derecha sale por una celda marcada de su baldosa.
Luego $d_U(x)$ es la menor de dos distancias: a la fila de arriba y a la columna derecha.
En la baldosa hay $\alpha+\beta-1-2v$ celdas a distancia $v$, para $v<b$.
Una recta de $\ell$ puntos pide $\ell-1-v$ celdas a distancia $v$.
La identidad $(1-d)(b-1-v)^++(d+1)(b-v)^+=(\alpha+\beta-1-2v)^+_{v<b}$ da (M).
Sucesores. Sea una marca de la fila de arriba o de la columna derecha, distinta del vértice. Su sucesor está en la misma baldosa.
Sea $u$ la celda de arriba a la derecha de una baldosa, y $P$ su vértice exterior.
Supongamos que $u$ no es esquina de $E$. Por $P$ sigue un lado: el vertical hacia arriba o el horizontal hacia la derecha.
Si no, tres celdas alrededor de $P$ estarían en una baldosa que no es un rectángulo.
En el primer caso, la celda sobre $u$ está en la columna derecha de su baldosa.
En el segundo, la celda de la derecha está en la fila de arriba de la suya.
En el borde de $E$ vale lo mismo. La celda vecina está en la última columna o en la última fila de su bloque. Vale (S). $\square$

Ejemplo. Plano de Fano: rayos $(2,2,2)$ y cuatro exteriores de tres puntos.
Los dos bloques son baldosas: $4\times2$ vale $3[3]-[2]$ y $2\times2$ vale $[2]+[3]$. La suma es $4[3]$.
La pila es $(1,1,1,1,1),(2,2),(2,1)$, con masa final 3.
Límite. Las baldosas no cubren $\mathrm{PG}(2,3)$. Ver `INTENTOS.md`.

## 8. Cómputo

Todos los programas están en `avances-2026-11-29/pared/`. Cada certificado se controla dos veces.
Primero: regla de apoyo y conteos (`base.filas_ok`). Segundo: ideal del lema 0 contra $h$, con cierre, pureza y función de Hilbert.
Las pilas del teorema R se controlan con ventanas y con el ideal de la pila.
No hubo ninguna verificación mala.

| Prueba | Casos | Resultado | Registro |
|---|---:|---|---|
| Criterio de filas por programa entero, catálogo de 4 a 10 puntos, perfiles con exterior $\ge4$ | 575 | 575 con orden creciente y 575 con decreciente | `registros/rp_chico_10.log` |
| Teorema E3, catálogo hasta 10 puntos | 445 | 445 ideales correctos | `registros/tres_m10.log` |
| Teorema Q, catálogo hasta 10 puntos, mayor exterior 4 | 386 | 197 con hipótesis, 197 ideales correctos | `registros/cuatro_m10.log` |
| Teorema Q, perfiles numéricos de cuatro rayos | 4.000 | 4.000 certificados (control de filas) | `registros/cuatro_grandes.log` |
| Teorema Q, espacios grandes con mayor exterior 4 | 180 | 152 con hipótesis, 152 ideales correctos | `registros/cuatro_grandes.log` |
| Cintas, familias con nombre hasta 32 puntos | 992 | 666 con cintas, 666 ideales correctos | `registros/cintas_familias_32.log` |
| Cintas, catálogo hasta 10 puntos, perfiles duros | 575 | 183 con cintas, 183 ideales correctos | `registros/cintas_cat_m10.log` |
| Teorema L: TD(4,19) y TD(4,23) con ideal; TD(5,41) y 300 perfiles numéricos con filas | 304 | todo correcto | `registros/colgantes.log` |
| Teorema M con $A$ = rayos unitarios por D′, catálogo | 795 | 498 certificados, 498 ideales correctos | `registros/mixto_unitarios.log` |
| Teorema M con $A$ = rayos unitarios por D′, espacios grandes hasta 40 puntos | 1.426 | 1.030 certificados, 1.030 ideales correctos | `registros/mixto_unitarios.log` |
| Teorema D, catálogo hasta 10 puntos, perfiles con exterior $\ge3$ | 933 | 639 con hipótesis; 151 más donde D′ termina sin ellas | `registros/tablero_cat10.log` |
| Teorema D, espacios grandes hasta 45 puntos | 2.684 | 1.107 con hipótesis; 81 más sin ellas | `registros/tablero_grandes_45.log` |
| Teorema D, grillas reales $m\times n$ con $p$ el punto del infinito de las rectas de $m$ puntos, $3\le m\le8$, $m\le n\le16$ | 69 | 69 con hipótesis y filas correctas; (★) falla en 24 y el teorema M en 16 de esas | `registros/grillas_8_16.log` |
| Igual, $3\le m\le10$, $20\le n\le26$ | 56 | 56 con hipótesis y filas correctas; (★) y el teorema M fallan en 9 ($9\times20$, $9\times21$, $10\times20$ a $10\times26$) | `registros/grillas_hueco.log` |
| Teorema D, ideal contra $h$ en las grillas $9\times20$ (181 puntos, $a=1$) y $6\times10$ ($a=2$) | 2 | correctos | `registros/verif_grilla_9_20.log`, `registros/verif_grilla_6_10.log` |
| Teorema D, perfiles numéricos al azar | 3.000 | 1.079 con hipótesis en la variante 1 y 1.214 en la 2; todas las filas correctas | `registros/tablero_numerico.log` |
| Lema S con parte $A$ por baldosas y parte $B$ por ranuras, catálogo hasta 10 puntos | 171 | 171 ideales correctos | `registros/separacion_m10.log` |
| Diseños transversales truncados, $q\in\{5,7\}$: cobertura por teoremas | 78 | 78 cubiertos (75 por el teorema M) | `registros/truncados_5_7.log` |
| Baldosas (grilla por bloque), catálogo hasta 9 puntos | 412 | 225 pilas con pared verificadas | `registros/baldosas_m9.log` |
| Lema 5.2, enumeración de dos filas, franjas de ancho 2 a 8 | 705 | 705 correctos | `registros/lema52.log` |

**Cobertura por teoremas** (`cobertura_total.py`, `exp_mixto_general.py`). No arma ideales. Cuenta qué teorema aplica.

| Conjunto | Perfiles | 10.1′ | Teoremas de este informe | Fuera de 10.1′ | Sin ningún teorema |
|---|---:|---:|---:|---:|---:|
| Catálogo, 5 a 10 puntos | 1.017 | 1.009 | 889 | 8 | 0 |
| Espacios grandes de `UPP2/grandes.py` | 4.139 | 4.064 | 2.145 | 75 | 0 |
| Subconjuntos al azar de planos, semilla 2 | 2.783 | 2.782 | 707 | 1 | 0 |
| Subconjuntos al azar de planos, semilla 3 | 2.725 | 2.724 | 681 | 1 | 1 |
| Subconjuntos al azar de planos, semilla 4 | 2.704 | 2.703 | 663 | 1 | 0 |
| Subconjuntos al azar de planos, semilla 5 | 2.468 | 2.468 | 626 | 0 | 0 |

En los espacios grandes, 72 de los 75 perfiles fuera de 10.1′ caen en el teorema M.
Los otros 3 son grillas con un punto del infinito. Allí una exterior supera a todo rayo en dos puntos.
Los tres caen en el teorema D, variante 2, con las hipótesis (1) y (2) ciertas. Sus ideales verifican contra $h$.
Registros: `registros/mixto_general_grandes.log`, `registros/cobertura_total_cat10.log`, `registros/cobertura_total_grandes.log`,
`registros/cobertura_total_azar_2.log` a `registros/cobertura_total_azar_5.log`.
Suman 15.836 perfiles. La sección 9 describe el único sin teorema cerrado de este informe.
Esta tabla usa la evaluación corta del teorema M. La sección 10 muestra que subestima.

## 9. Qué queda abierto

La conjetura de la pared sigue abierta. El mapa queda así.

1. **Vale (★).** Sirve el teorema 10.1′ (primer ladrillo de D′). Régimen de rayos cortos frente a las exteriores.
2. **Un corte $A\mid B$ sirve.** Teorema M: $A$ por 10.1′ o D′, $B$ por torres. Régimen de rayos largos.
3. **Hay holgura de rectas de dos puntos.** Teorema D: D′ en el tablero interior. Cubre exteriores más largas que los rayos.
4. **Diseños exactos.** Corolarios C1 y C2, y los teoremas T de `UPP2`.

**Caso que queda.** Un par $(N,p)$ donde fallan a la vez estas tres cosas:

- (★) para $(N,p)$;
- para todo corte $A\mid B$: (★) de $(N_A,p)$ o el criterio HT de $B$;
- las hipótesis (1) y (2) del teorema D en sus dos variantes.

**Primer perfil medido en ese caso.** Un subconjunto de 41 puntos de $\mathrm{PG}(2,9)$ (`grandes.py`, semilla 3, `PG(2,9)[41]`, $p=32$).
Rayos $(2,2,2,2,3,3,5,7,7,7)$. Exteriores: una de 9 puntos, una de 8, dos de 7, nueve de 6, 30 de 5, 19 de 4, 12 de 3 y 6 de 2.
Es casi exacto: sólo 6 rectas de dos puntos entre 80 exteriores.
(★) falla por una unidad: $R_5=7<8$. La exterior de 9 puntos corta los tres rayos de 7.
Sus tramos de ancho 8 no caben en ninguna torre. En el tablero interior la demanda no cabe.
El criterio de filas sí vale: el programa entero da un certificado en 45 s, verificado contra $h$.
El lema S lo reduce a tres torres. Con $A=(2,2,2,2,3,3,5)$ vale (★) para $(N_A,p)$.
El tablero $E(19,7,7,7)$ de $B$ tiene certificado por programa entero (26 s). Ahí un tramo de ancho 8 cruza dos torres.
También lo cubren los puentes TP y TL de `UPP2`. El criterio TX′ no.
Registros: `registros/caso_abierto_milp.log`, `registros/caso_abierto_separacion.log`, `registros/caso_abierto_otros.log`.
Los criterios (B′) y "exterior" de `RAY` sí cubren este perfil (sección 10.3).

Conclusión del ejemplo: el caso que queda es exacto y tiene exteriores más largas que todos los rayos más uno.
Allí hacen falta franjas que crucen torres, con conteos exactos.

**Segundo par.** Seis rectas en $\mathrm{PG}(2,8)$, con 43 puntos (sección 10.6).
Allí ninguna exterior supera a los rayos mayores en dos puntos. Fallan igual (★), D y el teorema M con todo corte y orden.
También fallan los criterios de `RAY`. El lema S lo reduce al tablero $E(18,8,8,8)$, con certificado entero.

Otro límite, numérico: rayos $(5,5,5,5,5)$ con 22 exteriores de 5 puntos y 5 de 4.
Allí HT falla por una suma de alturas. Las franjas con corte deslizante lo resuelven. No sé si ese perfil es geométrico.

**Problema preciso.** Probar una de estas dos afirmaciones.

- (P1) Supongamos que falla (★) para $(N,p)$. Entonces existe un corte $A\mid B$ con (★) para $(N_A,p)$ y franjas válidas en $B$.
- (P2) El análogo del lema 2 de `INF` para el tablero $E$: el desperdicio de una variante de D′ con torres es a lo sumo $b_1$.

La sección 10.7 agrega (P3): el criterio de filas para tres torres iguales.
Para (P2) hay dos desigualdades geométricas probadas: el lema 6.1, $b_1\ge k\,g_t/(\ell^*-1)$, y el lema 4.2.
También hay una lectura útil de (★), en la notación del lema 10.5 de `UPP2`. Si falla en el rayo $\gamma_j$, entonces
$$\sum_{\text{ext}\ne L_0,\ \ell\ge\gamma_j}(\ell-\gamma_j+1)\ \le\ (j-1)(\gamma_j-1)-1 .$$
En efecto, los rayos $\gamma_1,\dots,\gamma_j$ aportan $\sum_{i\le j}(\gamma_i-\gamma_j+1)$ a $R_{\gamma_j-2}\le\gamma_1+\cdots+\gamma_{j-1}$.
Hay pocas exteriores largas y $j+1$ rayos de al menos $\gamma_j$ puntos.
Falta la cota del desperdicio en un régimen: dos o más rayos largos comparables y casi ninguna recta de dos puntos.
En ese régimen las cintas no desperdician nada, pero piden que los anchos encajen.

**Mejor idea siguiente.** Unir el teorema D con las torres: D′ en el triángulo interior y franjas en los techos de las torres.
Las celdas de $E$ fuera del triángulo forman un trapecio en el techo de cada torre. Hoy son unidades.
Con franjas colgadas allí, la hipótesis (2) pediría sólo las unidades que D′ necesita dentro del triángulo.
El lema 6.1 da esas unidades cuando $g_t\ge\ell^*-1$. Quedaría el caso exacto de los techos.

## 10. Unión con el tablero de rayos

`RAY` abrevia `avances-2026-11-29/rayos`. Allí $p$ está en la recta final. `RAY` prueba cinco criterios.
(B) es su teorema 10. (B′) es su teorema 26. "Pegado" es su teorema 17 con una recta máxima de $Q$.
"Exterior" es su corolario 22. "Forzada" es su teorema 24 con su corolario 27.
La función `criterios` de `RAY/hueco_td.py` los evalúa sobre el perfil. Aquí se usa sin cambios.

Pregunta: ¿la unión de esos criterios y los de este informe cubre todo par $(N,p)$?

**Respuesta: no.** Hay un par explícito de 43 puntos fuera de la unión. Es el único hallado.
En ese par vale el teorema H, por certificado. No es un contraejemplo de la conjetura.

### 10.1. Cómo se evalúa cada lado

Los criterios de este informe se evalúan en dos pasos.

- Evaluación corta (`cobertura_total.py`): E3, Q, L, D en dos variantes, 10.1′ y C. Suma el teorema M con cortes por tamaño.
  En ese paso $A$ son los $s$ rayos menores y $B$ va en orden creciente.
- Evaluación completa del teorema M. `union_m_completo.py` recorre todos los cortes $A\mid B$, con $B$ en los dos órdenes monótonos.
  `union_m_ordenes.py` y `union_m_azar.py` usan $A$ de hasta dos rayos y $B$ en órdenes al azar.
  `union_ht_ordenes.py` recorre todos los órdenes distintos, sin corte.
  `union_m_exhaustivo.py` recorre todos los cortes con todos los órdenes distintos de $B$.

La parte $A$ se acepta en cuatro casos: un solo rayo, rayos unitarios (D′), haz, o (★) de 10.1′.
La parte $B$ se decide con el programa entero del criterio HT.
Cada corte válido arma las filas de $B$. El programa controla apoyo y conteos.
Límites: el teorema R sólo se probó en el par de 43 puntos. No se armó el ideal completo de los cortes nuevos.

**Lema U (obstrucción de ancho).** Sea $A\mid B$ un corte que cumple el teorema M con el criterio HT.
Entonces toda exterior $L\not\subseteq N_A$ cumple $|L|-1\le\max_{j\in B}g_j$.

*Prueba.* Si $L\not\subseteq N_A$, entonces $\lambda_L\le|L|-1$. La demanda $b''$ pide un tramo de ancho $|L|-1$.
En el criterio HT cada tramo de ancho al menos 2 vive en una base. La base está dentro de una torre de $B$.
La torre del rayo $j$ mide $g_j$ de ancho. $\square$

El lema U no depende del orden de los rayos. Es la única obstrucción sin orden que conozco.

### 10.2. Estado de cada enunciado

| Enunciado | Estado |
|---|---|
| U1. El perfil de 41 puntos de la sección 9 cumple (B′) y el corolario 22 de `RAY` | evidencia (cómputo sobre el perfil) |
| U2. Ese perfil no cumple el teorema M con ningún corte | evidencia: lema U y 1.023 cortes |
| U3. El espacio de 758 puntos de `RAY` no cumple E3, Q, L, D ni 10.1′ | evidencia (cómputo) |
| U4. El teorema M en ese espacio | abierto: el programa entero de HT no decide en 420 s |
| U5. Ese espacio cumple el corolario 27 de `RAY` | evidencia (programa actual de `RAY`) |
| U6. El teorema M cubre los 34 perfiles que las cazas de `RAY` dejan fuera de `RAY` | evidencia (registros de `RAY`) |
| U7. La evaluación corta subestima el teorema M: el criterio HT depende del orden de los rayos | evidencia: 283 de 284 pares recuperados |
| U8. La unión cubre los 15.836 perfiles de la sección 8 | evidencia |
| U9. La unión cubre todo par $(N,p)$ | **falso** para los criterios evaluados: par de 43 puntos |
| U10. Fallar los criterios de este informe implica un criterio de `RAY`, o al revés | **falso**, por el mismo par |
| U11. El teorema H vale en el par de 43 puntos | probado con cómputo: certificado de filas (lema 1 de `UPP`); ideal contra $h$ con $a=1,2$ |
| U12. Lema U | probado |
| U13. El teorema H para toda geometría | abierto |

### 10.3. Los criterios de `RAY` en el perfil abierto de este informe

Perfil de 41 puntos de la sección 9: rayos $(2,2,2,2,3,3,5,7,7,7)$ y una exterior de 9 puntos.
`RAY` da dos criterios: (B′) y "exterior". El algoritmo T de `RAY` termina.
El pegado con la recta máxima de $Q$ falla. Coincide con la falla de (★).
El pegado con otra exterior como recta final sí vale (corolario 22). Ese criterio no existe en este informe.
Del lado de este informe la falla es firme. La exterior de 9 puntos corta nueve rayos y los tres rayos de 7.
Por el lema U, $A$ debe contener esos nueve rayos. El programa recorrió los 1.023 cortes. Ninguno sirve.
Registros: `registros/union_abierto.log`, `registros/union_41_m.log`.

**Grillas.** Nueve grillas tienen aquí un solo teorema: el D, variante 2 (sección 8).
Son $9\times20$, $9\times21$ y $10\times20$ a $10\times26$. Todas cumplen (B) y (B′) de `RAY`.
Registro: `registros/union_grillas.log`.

### 10.4. Los criterios de este informe en la familia sin cubrir de `RAY`

Espacio de `RAY`, sección 12: $g=37$, $s=20$, $c_1=14$, $c_2=3$. Tiene 758 puntos.
Rayos: 20 de 37 puntos y 17 de un punto. Exteriores: una de 34, una de 23, 42 de 22, 528 de 21 y 797 de 20.
No hay exteriores de dos puntos. El perfil es exacto.

- E3 y Q: no. Las exteriores son largas.
- L: no. La cota es 6.576 y todos los rayos quedan debajo.
- D: no. Los dos rayos mayores son iguales y el tablero interior tiene una sola fila larga.
- 10.1′: (★) falla.
- M: quedó sin decidir. Corte natural: $A$ = los 17 rayos unitarios, por D′. $B$ = los 20 rayos de 37 puntos.
  El tablero $E(17,37^{20})$ tiene área 272.690. La demanda suma lo mismo.
  El criterio HT relajado es factible. El programa entero no halló solución en 420 s. Con $A$ vacío pasa igual en 100 s.

El programa actual de `RAY` sí cubre ese espacio: "forzada con primera ronda", con $q$ de 2 a 19 (su corolario 27).
Su barrido de 217 espacios con $g\le37$ ya no deja ninguno afuera (`RAY/registros/hueco_td_grande.log`).
Esa familia ya no es un hueco de `RAY`. Tampoco de la unión.
Registros: `registros/union_familia_758.log`, `registros/union_758_m.log`.

### 10.5. Cazas

Cada caza toma subconjuntos de $\mathrm{PG}(2,q)$ con $p$ fijo (`caza_union.py`).
Modo "ext": una a tres rectas enteras que evitan $p$, más puntos al azar.
Modo "mix": además, una a tres rectas enteras por $p$.
Modo "tres": tres o cuatro rectas enteras por $p$ y dos o tres que evitan $p$. Suma hasta $2q$ puntos más.
"M corto" cuenta los pares fuera de `RAY` que cubre la evaluación corta. "M completo" cuenta los de la completa.

| Caza | Perfiles | Fuera de `RAY` | M corto | M completo | Fuera de la unión |
|---|---:|---:|---:|---:|---:|
| Cazas de `RAY` en planos con rayos enteros (`RAY/registros/union_pared_21.log` a `24`) | 843 | 34 | 34 | – | 0 |
| ext, $q\in\{5,7,8,9\}$, semilla 41 | 366 | 0 | – | – | 0 |
| mix, $q\in\{5,7,8,9\}$, semillas 42 a 44 | 1.058 | 15 | 0 | 15 | 0 |
| mix, $q\le7$, semillas 45 y 46 | 708 | 0 | – | – | 0 |
| tres, $q=5$, semilla 53 | 49 | 0 | – | – | 0 |
| tres, $q=7$, semilla 51 | 1.254 | 48 | 48 | – | 0 |
| tres, $q=8$, semilla 52 | 1.180 | 381 | 213 | 380 | 1 |
| tres, $q=9$, semilla 54 | 436 | 202 | 101 | 202 | 0 |
| Seis rectas (10.6), $q\in\{4,5,7,8,9,11,13,16\}$, dos configuraciones | 16 | 1 | 0 | 0 | 1 |

Detalle del teorema M completo. En las semillas 42 a 44: 12 pares por cortes y 3 por orden al azar.
En la semilla 52: 166 pares por orden al azar y 1 por recorrido de todos los órdenes.
Ese par tiene 48 puntos y cuatro rayos enteros. HT vale en 2 de sus 126 órdenes.
En la semilla 54: 99 pares por orden al azar en 10 s y 2 con 100 s.
En todos los pares fuera de `RAY` el algoritmo T de `RAY` termina.
Registros: `registros/caza_union_41.log` a `registros/caza_union_54.log`, `registros/union_m_completo_42_44.log`,
`registros/union_m_ordenes_42_44.log`, `registros/union_m_azar_52_0.log` a `_2.log`, `registros/union_ht_ordenes.log`,
`registros/union_m_azar_54_0.log` a `_2.log`, `registros/union_m_azar_54_resisten_0.log` y `_1.log`.

### 10.6. El par fuera de la unión: seis rectas en el plano de orden 8

**Construcción.** Plano $\mathrm{PG}(2,8)$ y un punto $p$. Tres rectas $r_1,r_2,r_3$ por $p$.
Un punto $a_i\ne p$ en cada $r_i$, con $a_1,a_2,a_3$ no alineados. Las tres rectas $a_ia_j$.
$N$ es la unión de las seis rectas. Tiene $6q-5=43$ puntos. El programa es `familia_triangulo.py`.

**Perfil.** Rayos: tres de 8 puntos y seis de 3 puntos. $W=42$ y $|E|=759$.
Exteriores: tres de 9 puntos, 24 de 6, 18 de 5, 18 de 4 y una de 3. Son 64.
No hay exteriores de dos puntos. El perfil es exacto.

**Qué falla.**

- `RAY`: fallan (B), (B′), el pegado y "exterior". "Forzada" pide que el rayo mayor sea recta máxima de $Q$.
- 10.1′: (★) falla. Quedan dos exteriores de 9 puntos como secundarias, contra tres rayos de 8.
- D: los dos rayos mayores son iguales. La variante 2 tiene datos $(K,k)=(9,26)$ y sus hipótesis fallan.
- HT sin corte: los 84 órdenes distintos fallan. 54 en enteros y 30 ya relajados.
- M: fallan los 511 cortes con los dos órdenes monótonos.
  Fallan también todos los cortes con todos los órdenes distintos de $B$: 4.265 pares de corte y orden.
  En 57 cortes $A$ no tiene teorema. Allí el criterio HT de $B$ falla ya relajado.
- C: el programa de cintas no tiene solución.
- R: la búsqueda de grillas por bloque no halla embaldosado. Con orden decreciente quedó sin decidir en 60 s.

**Qué vale.**

- El algoritmo T de `RAY` termina. Por su lema 4 y su teorema 1 eso da el teorema H.
- El criterio de filas vale. El programa entero da un certificado en 36 s.
  Las filas pasan el control. El ideal del lema 0 coincide con $h$ para $a=1$ y $a=2$.
- El lema S lo reduce a tres torres. $A$ = los seis rayos de 3 puntos, con (★) para $(N_A,p)$.
  El tablero $E(18,8,8,8)$ de $B$ tiene certificado por programa entero (41 s).

**Tamaño.** No conozco pares fuera de la unión con menos de 43 puntos.
Hasta 10 puntos no hay ninguno: `RAY` cubre todo el catálogo (su sección 12).
Las cazas con $q\le7$ tampoco dan ninguno.

**No es una familia.** La misma construcción con $q\in\{4,5,7,9,11,13,16\}$ cae en `RAY`.
Vale el pegado si $q\le5$ y vale (B′) si $q\ge7$, salvo $q=8$.
Con las tres exteriores por un mismo punto de $r_1$ vale (B′) también en $q=8$.
No sé por qué falla sólo $q=8$. Con $q$ par hay una exterior de 3 puntos. No basta: $q=4$ y $q=16$ caen en `RAY`.
Registros: `registros/familia_triangulo.log`, `registros/familia_triangulo_11_16.log`, `registros/caso_union_43.log`,
`registros/caso_union_43_s.log`, `registros/union_m_completo_52_resisten.log`, `registros/union_m_exhaustivo_43.log`,
`registros/union_m_exhaustivo_43_sinA.log`, `registros/union_baldosas_43.log`.

### 10.7. Lectura

- Los dos lados se complementan. `RAY` cubre perfiles ralos y exteriores aisladas. El teorema M cubre rayos enteros.
- El orden de los rayos importa. Con tres rayos enteros en un plano, HT vale en pocos órdenes.
  En las cazas sirvió un orden al azar de cada 10 a 25.
- No hay implicación entre criterios. El par de 43 puntos refuta las dos direcciones.
- Dos pares resisten a este informe. El lema S reduce los dos a tres torres iguales.
  Son $E(19,7,7,7)$ para 41 puntos y $E(18,8,8,8)$ para 43 puntos. Los dos tienen certificado entero.

**Problema preciso (P3).** Sea $B$ = tres rayos de $g$ puntos y $A$ el resto. Supongamos (★) para $(N_A,p)$.
Probar el criterio de filas en $E(|N_A|,g,g,g)$ con la demanda $b''$ del lema S.
Eso cerraría los dos pares. Pide franjas que crucen torres (lema 5.2), con conteos exactos.
Camino alternativo: probar que el algoritmo T de `RAY` termina siempre. Terminó en todos los pares medidos.

## 11. Archivos

- `base.py`: núcleo común, control de filas y verificación del ideal.
- `tres.py`: teorema E3. `cuatro.py`, `prueba_cuatro.py`: teorema Q.
- `cintas.py`, `prueba_cintas.py`, `exp_cintas_cat.py`: teorema C.
- `colgantes.py`, `prueba_colgantes.py`: teoremas HT y L.
- `mixto.py`, `prueba_mixto.py`, `exp_mixto_general.py`: lema S y teorema M.
- `triangulo.py`, `prueba_tablero_numerico.py`, `exp_grillas.py`, `verif_grilla.py`: teorema D (tablero interior).
- `prueba_separacion.py`: lema S con marcas que no vienen de filas.
- `exp_truncados.py`: diseños transversales truncados.
- `caso_abierto.py` a `caso_abierto5.py`: estudio del perfil sin teorema cerrado.
- `baldosas.py`, `exp_baldosas.py`: teorema R.
- `cobertura_total.py`: cobertura por teoremas.
- `prueba_lema52.py`: control del lema 5.2.
- `union_rayos.py`, `union_758.py`, `union_41.py`: criterios de las dos carpetas en los casos abiertos de cada una.
- `caza_union.py`, `familia_triangulo.py`: cazas de pares fuera de la unión y construcción de seis rectas.
- `union_grillas.py`, `union_baldosas_43.py`: criterios de `RAY` en las grillas y teorema R en el par de 43 puntos.
- `union_m_completo.py`, `union_m_ordenes.py`, `union_m_azar.py`, `union_ht_ordenes.py`, `union_m_exhaustivo.py`: teorema M con todos los cortes y órdenes.
- `caso_union.py`, `caso_union_s.py`, `caso_union_cortes.py`: estudio de los pares que la evaluación corta deja afuera.
- `exp_rp_chico.py`, `leer_forma.py`: criterio de filas por programa entero y lectura de certificados.
- `registros/`: salidas de las corridas.
- `INTENTOS.md`: caminos que no sirvieron.
