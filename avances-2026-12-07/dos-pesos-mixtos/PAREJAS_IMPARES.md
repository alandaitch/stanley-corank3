# Parejas de altura impar en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ la cantidad de puntos de peso uno,
$n$ el peso total, $\rho=n-3$ y $\mathbf h$ el vector del
complejo de independencia de $N^*$. Suponemos
$$
      \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
      \mathbf h_{\rho-3}.
$$

**Teorema PIQ1, candidato asistido por cómputo.**
Si $u\ge15$, entonces $\mathbf h$ es una O-sucesión pura.

Por [Coeficientes](COEFICIENTES_DE_CORTES.md), CFCT1,
faltan $u=15,17$. Usamos la notación de CFCT y
[Cortes](CORTES_DE_MASA_SEIS.md), CMSX. Como en CFCT podemos
suponer que hay al menos dos rectas de masa mayor que seis
y que no hay un punto común a todas ellas.
Así $s\ge8$ por CFCT, §1.

Sea $W=n-6$ impar. Las rectas de masa $w_F$ tienen cortes
$c_F=(w_F-6)_+$, de máximo $r=W-s$. Sean $p,k$ las cantidades
de cortes positivos e impares respectivamente. Se tiene
$\delta=W-\sum c_F=2\lambda+\Delta\ge0$, con $\Delta=0,1$.
Usamos el tablero y el orden de CMSX, §§2–3. Queda un tablero
de área $A$, altura $s$, con $W$ columnas emparejadas de
izquierda a derecha, completando con una columna vacía.
Las alturas de las parejas son $a_i\ge b_i$ con desniveles
$\delta_i=a_i-b_i\in\{0,1\}$.
Ponemos
$$
 h=\sum\delta_i,\qquad
 N_o=2\#\{i:b_i\ \text{impar}\},\qquad L=h+N_o .
$$

Usamos las cantidades de CMSX, (3) y (4). Recordemos
$$
 J=S+2M,\quad B=J+2\beta,\quad
 A=J+12\alpha+8\beta+4\gamma,\quad D=L-B .
$$
Para $D\le0$ basta el argumento de CFCT, §§4–5, con las
mismas cotas de holgura de esa nota. En efecto, para los
unitarios no colineales da $S\ge h+u-5$. Cuando son
colineales, los dobles exteriores $Y$ de ese argumento
cumplen $Y\le(W+6-u)/2\le u$ si $W\le24$.
Así $S\ge h$, con $J\ge h+8$ para $W\le24$.
El control del §7 agrega $W=9,11$ al barrido de CFCT.
En adelante consideramos $D>0$.

## 2. Cotas de incidencia

En cada recta $F$ escribamos $i_F,j_F$ para los números de
unitarios y dobles. Definamos
$$
 g_F=\lfloor i_F/2\rfloor+2{\bf1}_{w_F\in\{3,5\}}
                +{\bf1}_{c_F\text{ impar}}(c_F-1),\qquad
 E=\sum_F g_F-\lfloor u/2\rfloor-W+1.
$$
Por CMSX, (3), (7) y el orden de los caminos se tiene
$$
 D=\begin{cases}
      -E-4\Delta & k>0,\\
      -E & k=0 .
    \end{cases}                                                     \tag{1}
$$
En efecto para $k>0$ las parejas de altura común par usan
las $c_F-1$ entradas iniciales de cada corte impar y además
el par $1,0$ si $\Delta=1$, aparte de la última columna
que queda sola con altura común cero. Esto da
$N_o=W-1-\sum_{c_F\text{ impar}}(c_F-1)-2\Delta$.
Al calcular $B-h$ aparece otra vez $2\Delta$ con signo
favorable. Para $k=0$, $N_o=W-1$, $h=\Delta=1$.
En todos los casos el área da $L\equiv J\bmod4$.
Por tanto $D$ es par y $D\equiv2\beta\bmod4$.

Sea $t=\max i_F$. Para $t\le7$ usamos, con $i=i_F,j=j_F$,
$$
 \begin{array}{ll}
 9g_F\ge\binom i2+2ij-6c_F & (u=15),\\
 29g_F\ge5\binom i2+6ij-22c_F & (u=17).
 \end{array}                                                       \tag{2}
$$
Se comprueban para $0\le i\le7$, $0\le j\le8$, $i+j\ge2$.
Desde $j=7$ el margen es afín con pendiente no negativa.
Sumar usando las parejas de unitarios y las mixtas y
$\sum c_F=W-\delta$ da $9E\ge-84+6\delta$ para $u=15$
y $29E\ge-84+22\delta$ para $u=17$.

En el segundo caso, $D>0$ exige $D=2$.
Se tiene $E\le-2$, y por tanto la suma de márgenes en (2)
no supera 26. Toda recta de masa tres o cinco da más de 26.
Así $\beta=N_5+\Delta=\Delta$, y $D\equiv2\beta\bmod4$
impone $\Delta=1$. Por (1) se necesita $k=0$.
No queda ninguna recta de masa impar. No puede haber
un doble, porque las cantidades de unitarios en sus rectas
suman 17. Sin dobles tampoco puede haber cortes positivos,
por $t\le7$ y $k=0$. Esto es imposible.

### Certificados racionales

Las demás cotas de $E$ usan una variante de CFCT, §3.
Elegimos $A_1$ con $t$ unitarios y $d$ dobles,
quedando $z=u-t$ unitarios e $y$ dobles exteriores.
Tenemos $y\ge y_0=\max(0,\lceil(8-z)/2\rceil)$.
En $F\ne A_1$, sea $a$ el peso de su intersección con
$A_1$, o cero para intersección vacía. Sean $i,j$ los
números de unitarios y dobles **exteriores** en $F$.
Escribamos
$$
 \eta=i_F\bmod2,\quad i_F=i+{\bf1}_{a=1},\quad
 \epsilon=z\bmod2,\quad \sigma={\bf1}_{t\text{ impar},\,t\ge7}.
$$
La [tabla](racionales_parejas_impares.txt) da filas
$u,t,K$ seguidas de un denominador común positivo y
los nueve numeradores de $a_1,\dots,a_9$.
En las filas con $K>0$ suponemos $k\le K$, y en las
de $K=0$ no se impone restricción y vale $a_9=0$.
Se comprueba $a_5,a_7,a_8,a_9\ge0$ y
$$
 \begin{aligned}
 g_F\ge&\ {\bf1}_{a=1}(a_1i+a_2j)
      +a_3\binom i2+a_4ij-a_5c_F\\
      &+{\bf1}_{a=2}(a_6i+a_7\eta)+a_8j\eta-a_9(c_F\bmod2).
 \end{aligned}                                                     \tag{3}
$$

Para sumar usamos que cada doble exterior ve los $u$
unitarios en sus rectas, luego en alguna de ellas $\eta=1$.
Los dobles de $A_1$ ven $z$ unitarios al omitir $A_1$,
así que si $\epsilon=1$ también requieren una recta de
esa clase cada uno. El corte de $A_1$ es impar al menos
cuando $\sigma=1$. Los demás términos se suman por parejas
como en CFCT. Se obtiene
$$
 \begin{aligned}
 \sum_{F\ne A_1}g_F&\ge (a_6z+a_7\epsilon)d+U+Vy,\\
 U&=a_1tz+a_3\binom z2-a_5z-a_9(K-\sigma),\\
 V&=a_2t+a_4z-2a_5+a_8.
 \end{aligned}
$$
Las filas dan $a_6z+a_7\epsilon\ge2\epsilon$ y $V\ge2$.
Al contar $A_1$ como en CFCT, §3, resulta
$$
 E\ge U+(V-2)y_0-
 \begin{cases}
 u-7+\lfloor z/2\rfloor & z\text{ impar},\\
 z+z/2 & z\text{ par}.
 \end{cases}                                                      \tag{4}
$$
El control de (3) recorre $0\le a\le2$, $0\le i\le z$,
$0\le j\le8$ con $i_F\le t$ y $i+j+{\bf1}_{a>0}\ge2$.
Verifica además que el margen, afín desde $j=7$, no baje
al pasar de siete a ocho.

Estas son las cotas estrictas sobre $E$ verificadas por (4).

| $u$ | $K$ | $t$ | cota |
|---|---|---|---|
| 17 | 0 | 8 a 17 | $E>-2$ |
| 15 | 0 | 8 | $E>-16$ |
| 15 | 0 | 9 | $E>-6$ |
| 15 | 0 | 10 | $E>-12$ |
| 15 | 0 | 11 a 15 | $E>0$ |
| 15 | 22 | 8 a 10 | $E>-4$ |
| 15 | 10 | 2 a 10, salvo 5 y 6 | $E>0$ |
| 15 | 10 | 5 | $E>-4$ |
| 15 | 10 | 6 | $E>-6$ |
| 15 | 7 | 2 a 10, salvo 6 | $E>-2$ |
| 15 | 7 | 6 | $E>-4$ |
| 15 | 5 | 6 | $E>0$ |

## 3. La cantidad de piezas

Por (1), (2), (4) y la paridad de $D$, solo quedan
$$
                u=15,\qquad 2\le t\le10,\qquad 2\le D\le14.
$$
Se cumple $k\ge7$. En efecto, con $k\le7$ solo queda
$t=6,D=2$, con $k>5$ y $\Delta=0$.
Sea $g$ el menor entero no negativo con $D-8g\le2\beta$.
Tenemos $g\le2$, y $D-2\beta$ es múltiplo de cuatro.

Si $g\ge1$ entonces $D\ge4$ y $k\ge9$. Con $k\le10$
las cotas solo permiten $k=9$, $t=6$, $D=4$,
$\beta=0$. Si $g=2$, $D\ge12$ exige $t=8$ y $k\ge23$.

Para $k>0$ se tiene $S-h=\Lambda-7$ por CMSX, (3) y (7).
Usamos las dos cotas
$$
 \Lambda\ge\binom{15}2/t,\qquad
 \Lambda\ge\lfloor t/2\rfloor+t\lceil(15-t)/2\rceil .
$$
La primera cuenta pares de unitarios y la segunda viene
de CMSX, §4. En $2\le t\le10$ resulta $S-h\ge20$.
Para $t=6,8$ resulta respectivamente $S-h\ge26,29$.
Usemos $j_0=28$ si $g=2$ y $j_0=20$ en otro caso.
Así $N_o=J-h+2\beta+D\ge j_0+2\beta+D$.
En particular $W\ge25$, y $W\ge41$ si $g=2$.

## 4. Piezas de ocho columnas

La tabla da dos marcaciones rectangulares de ancho ocho y alto
nueve. En cada fila indicamos las abscisas de las marcas desde
cero, con las filas de abajo arriba. Una raya denota fila vacía.

| Fila | Pieza I | Pieza II |
|---|---|---|
| 0 | — | — |
| 1 | 7 | 147 |
| 2 | 5 | 25 |
| 3 | 136 | 36 |
| 4 | 47 | 147 |
| 5 | — | — |
| 6 | 7 | 1357 |
| 7 | — | — |
| 8 | 1357 | 1357 |

Con $[m]=1+\dots+z^{m-1}$ los histogramas de edades son
$6([2][4]+[2]^2)$ y $18[2]^2$, respectivamente.
Se verifica por la regla de sucesoras. La fila superior tiene
edades a lo sumo uno y la columna derecha también, salvo
en la fila dos, donde tiene edad dos. Así se conservan
las edades si la celda inmediatamente a la derecha de esta
última queda sin marca. La primera columna no tiene marcas.

Usamos $g$ copias de la pieza I si $\alpha\ge6g$.
Si no alcanza, por $\alpha\ge\lambda+1$ y
$\alpha\ge k-1-\lambda-\Delta$ se tiene $2\alpha\ge k-\Delta$.
Luego solo cabe $g=1,k=9$ o 10, y por el §3 es el caso
$k=9,t=6,D=4,\beta=0$. Se cumple $N_o\ge30$, $W\ge31$,
$\Delta=0$, $\lambda\le4$ y $p\le10$.
La fórmula de $N_o$ da
$$
            N_o=\sum_{c_F\text{ par}} c_F+2\lambda+8.
$$
Así hay un único corte positivo par, de al menos 14.
Esto requiere $\lambda=4$, pues $p=10$, $\alpha\le5$.
Si $r$ es par, fuera de él hay nueve impares más las
ocho entradas de $\delta$. Si $r$ es impar, fuera de él
queda además del corte par la contribución de otros ocho
impares. En ambos casos $s\ge17$. Por CMSX, §5,
$A\ge Ws/2$. Como $J=h+N_o-4\le W$ y $\alpha\le5$,
resulta $4\gamma=A-12\alpha-J\ge17W/2-60-W\ge72$.
Usamos una pieza II.

### Ubicación

Si $g>0$ ocupamos las nueve filas inferiores de $4g$
parejas consecutivas con $b_i\ge9$ impar. Existe tal grupo.
En efecto, las parejas con $b_i$ impar se reparten en a lo
sumo dos intervalos. Vienen de los caminos pares, los
paquetes $0,-1$ y la terminación de unos en CMSX, §3.
En la variante solo con cortes impares y $\Delta=0$, si
hay paquetes, el par de unos anterior a ellos se suma al mismo
intervalo. Si no los hay, contamos ese par en la terminación.
Antes de la terminación todos esos $b_i$ son al menos nueve.
Para $\Delta=0$ sigue de los $k\ge9$ unos finales, o de
$k-2$ si solo había impares. En este último caso, si hay
paquetes, el último tiene altura $k$ y el primer par de
unos altura al menos $k$.
Para $\Delta=1$ se tiene $k\ge12$ por el §3.
Por tanto se pierden a lo sumo cuatro parejas por $b_i<9$,
las de alturas $7,5,3,1$ de la terminación.

Quedan al menos $N_o/2-4$ parejas, al menos ocho si
$g=1$ y dieciséis si $g=2$. Uno de los dos intervalos
alcanza. Además exigimos que las dos parejas siguientes al
grupo tengan alturas comunes al menos siete y cinco,
respectivamente. En efecto los caminos impares hasta dos y
el par $1,0$, cuando existe, se completan antes de la
terminación y sus alturas no bajan de nueve. Los unos
finales dan entre otras las alturas siete y cinco, excepto
si $k=9$ con solo cortes impares y paquetes, donde dan
$5,3,1,0$. En esa excepción omitimos también la última
pareja de altura nueve al buscar el grupo. Hay $N_o\ge30$
y $g=1$, por lo que sigue alcanzando. Así la ubicación
más a la izquierda cumple ambas exigencias y para cualquier
otra se controlan explícitamente.

## 5. Completar las parejas

Sea $e_i=9$ en las parejas ocupadas por las piezas y cero
en las demás. Denotemos por $\alpha',\gamma'$ las cantidades
de $\alpha,\gamma$ que faltan tras descontarlas.

Los desniveles reciben sueltas marcadas.
Ponemos los $\beta$ rectángulos de altura tres y ancho dos
en las primeras $\beta$ parejas disponibles, una vez cada una,
arriba del todo en la altura común. Son disponibles las de
$e_i=0$ y $b_i\ge3$ impar. Hay suficientes porque
$$
          N_o-8g=J-h+2\beta+D-8g\ge20+2\beta-6.
$$
Solo una pareja tiene $b_i=1$, incluso si $g=0$ porque
$k\ge7$. Las bases elegidas, $b_i-3$, son pares y los
desniveles siempre están en $b_i$ impar. Así en la primera
columna de la pareja siguiente no habrá marca en la fila
de la base salvo si se parte un dominó, lo que se evitará.

Pongamos $n_i=b_i-e_i-3r_i$, con $r_i=1$ en las parejas
elegidas para los rectángulos de altura tres, cero en las
demás. Usamos la capacidad
$$
 T=\sum_{i:\ e_i=e_{i+1}}
           \left\lfloor\frac{\min(n_i,n_{i+1}+2)}4\right\rfloor,      \tag{5}
$$
omitiendo el último índice. El §6 prueba $T\ge\alpha'$.
Colocamos $\alpha'$ rectángulos de ancho dos y altura cuatro
en esas posiciones, con bases $e_i,e_i+4,\dots$ desde abajo.
Para cada uno, si no hay otro en la misma base a su derecha,
ponemos allí un cuadrado de lado dos. Cabe por (5) y no se
usan más de $\alpha'$ cuadrados.

Cuando hay piezas de ocho columnas, sea $q$ la primera
pareja después de ellas. Si $\alpha'>0$, usamos primero la
base cero en $q$, disponible pues $n_q\ge4,n_{q+1}\ge2$.
Si $\alpha'=0$, ponemos dos cuadrados en las cuatro filas
inferiores de $q$. En este caso $\gamma'\ge2$.
En efecto
$$
 4\gamma'=A-72g-J-8\beta,\qquad
 J+8\beta=h+N_o-D+6\beta\le 5W/2-28
$$
porque $h\le W/2$, $D\ge2\beta+4$ y $4\beta\le W-24$.
Si $g=2$, $s\ge22$ y $A\ge11W$. Si $g=1$ entonces
$A\ge8(W-8)$, usando $A\ge s(W-s)$ para $s\le W/2$ y
$A\ge Ws/2$ en el resto. Esto basta por las cotas de $W$
del §3. Con esas prescripciones la fila dos a la derecha
de cada pieza queda sin marca en la primera columna vecina.

Terminamos como en [Permutar](PERMUTAR_DIAGONALES.md),
PDIA, §4. La capacidad de cuadrados en las alturas comunes,
contando ya los puestos, es
$$
          \frac{A-72g-h-N_o+8g}4-2\alpha'-\beta .
$$
En efecto los rectángulos de altura tres consumen una sola
plaza cada uno por estar en altura impar. La capacidad es
al menos $\gamma'+\alpha'$ porque $D-8g\le2\beta$.
Colocamos los cuadrados restantes y llenamos el resto con
dominós horizontales. Se marcan las esquinas superiores derechas.
De los $M+\beta+(S-h)/2$ dominós dejamos enteros $M+\beta$,
incluidos los que deban proteger las bases de los $\beta$
rectángulos de altura tres. Los demás se parten en sueltas
marcadas. Como en PDIA, las dos primeras filas de cada
rectángulo de altura cuatro están protegidas por el de al lado
o por un cuadrado, y cada rectángulo de altura tres tiene
protección en su base. Las piezas del §4 conservan sus edades.
Se ha obtenido el histograma (4) de CMSX.

## 6. Capacidad

Consideremos los intervalos de $e_i$ constante, a lo sumo
$m=1$ si $g=0$ y $m=3$ si $g>0$.
Aplicamos la [corrección de la estimación](ERRATA_DE_PAREJAS_IMPARES.md).
En cada intervalo de $e_i$ constante y para $i$ anterior
a su final, se tiene
$$
           \min(n_i,n_{i+1}+2)\ge n_{i+1}-3{\bf1}_{r_i>r_{i+1}}
$$
por $b_i\ge b_{i+1}$. Hay a lo sumo dos descensos de $r$
entre esos pares de índices. En efecto, las parejas de
altura común impar forman a lo sumo dos intervalos.
Se eligen en orden las primeras disponibles de altura
al menos tres. Una interrupción por las piezas no cuenta
como descenso al cambiar $e$. Cuando la altura baja de
tres ya no quedan parejas elegibles.

La última pareja tiene $n=0$ porque se completa con una
columna vacía. Por eso, al sumar en (5), el término que
la usa como pareja siguiente, si figura, no requiere ninguna
pérdida para acotar por abajo el cuádruple del sumando por
esa altura cero. Quedan a lo sumo $(W-3)/2$ términos, pues
hay $(W+1)/2$ parejas. Cada redondeo a múltiplo de cuatro
cuesta a lo sumo tres. Se omite al inicio de cada intervalo
una altura a lo sumo $s$, y hay a lo sumo $m$ intervalos.
Usando $2\sum n_i=A-72g-h-6\beta$ se obtiene
$$
 \begin{aligned}
 8T
 &\ge A-72g-h-6\beta-2ms-2\left(6+3\frac{W-3}2\right)\\
 &=A-72g-h-6\beta-2ms-3W-3 .
 \end{aligned}
$$
Por tanto
$$
             8T\ge A-72g-h-6\beta-3W-2ms-4.                        \tag{6}
$$
Como $12\alpha'\le A-72g-h-8\beta-j_0$, basta
$$
             A-72g-h\ge 10W+6ms+12-2j_0                            \tag{7}
$$
usando $2\beta\le W$.
Para $s\ge62$ esto se sigue de $A\ge Ws/2$,
$h\le(s+1)/2$ y $W\ge s+1$.
Si $W\ge100$, la misma cuenta sirve desde $s=37$.
Para $8\le s\le36$ y $W\ge100$ usamos en cambio
$8\alpha'\le s(s-1)-4\beta$ de CMSX, (6).
Por (6) basta
$$
     s(W-s)\ge s(s-1)+4W+6s+(s+1)/2+148 .
$$
Vale por concavidad en $s$ y comprobación en los extremos.

### Barrido finito

Para $8\le s\le61$, $W\le99$ impar, $W>s$,
se recorren las particiones de CMSX, §6. Fijamos $r=W-s$.
Los otros cortes positivos forman una partición de una
cantidad entre uno y $s$ en partes de tamaño a lo sumo
$\min(r,s-4)$. Para $g=0,1,2$ exigimos respectivamente
$k\ge7,9,23$. Pedimos $W\ge25$ para $g=0,1$ y $W\ge41$
para $g=2$. Omitimos los casos cubiertos por (7).

Si $g=0$ pedimos $N_o\ge j_0+4$ y recorremos
$1\le\beta\le(N_o-j_0-2)/2$. En efecto $0<D\le2\beta$.
Si $g>0$ pedimos $N_o\ge j_0+8g-4$ y recorremos
$$
     0\le\beta\le\min\{(18-8g)/2,(N_o-j_0-8g+4)/4\}
$$
por $2\beta+8g-4\le D\le14$.
Se comprueba en (5) la cota
$$
 T\ge\min\left\{
 \left\lfloor\frac{A-72g-h-j_0-8\beta}{12}\right\rfloor,
 \left\lfloor\frac{\binom s2-2\beta}4\right\rfloor-
            12{\bf1}_{g=2}\right\}.
$$
El mínimo acota por arriba a $\alpha'$. Se prueba primero
la ubicación admisible más a la izquierda del §4 y, si no
alcanza, se prueban las demás hasta que una alcance.
Así se obtiene $T\ge\alpha'$ en todos los casos.
El §5 y el criterio de CMSX, §2, concluyen PIQ1. $\square$

## 7. Reproducción

El [programa](control_parejas_impares.cpp) comprueba
(2), los 40 [certificados](racionales_parejas_impares.txt)
de programación lineal y las dos piezas. Para los certificados
se usa aritmética entera, incluidas 5 778 comparaciones de
(3). El [registro](parejas_impares.log) agrega el control
de CFCT con $W=9,11$ en 87 listas y 373 valores de
$\alpha$. Las cuentas acumuladas del §6 son las siguientes.

| $g$ | listas antes de la restricción de $N_o$ | valores de $\beta$ |
|---:|---:|---:|
| 0 | 27 862 | 30 827 |
| 1 | 3 916 054 | 11 282 912 |
| 2 | 316 027 | 294 515 |

En cinco pruebas se usó una ubicación posterior a la primera.
Se reproduce con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_parejas_impares.cpp -o control_parejas_impares
./control_parejas_impares | diff - parejas_impares.log
~~~
