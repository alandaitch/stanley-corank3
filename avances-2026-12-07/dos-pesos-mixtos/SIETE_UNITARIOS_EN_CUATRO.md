# Siete unitarios en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ el número de unitarios, $n$ el peso
total, $\rho=n-3$ y $\mathbf h$ el vector del complejo de
independencia de $N^*$. Supongamos
$$
           \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
           \mathbf h_{\rho-3}.
$$

**Teorema SIETU1, candidato asistido por cómputo.**
Si $u\ge7$, entonces $\mathbf h$ es una O-sucesión pura.

Por [Nueve unitarios](NUEVE_UNITARIOS_EN_CUATRO.md), NOVU1,
y [Prefijos impares](PREFIJOS_IMPARES.md), PIMC1, falta $u=7$.
Tomamos las reducciones y la notación de NOVU, §1.
Se puede suponer que los cortes positivos son al menos dos
y sus rectas no tienen un punto común. Cada corte $c_F$
es el exceso positivo de la masa de la recta por encima de
seis o cero. Hay $k$ cortes impares, $W=n-6$ y
$W-\sum c_F=2\lambda+\Delta$, con $\Delta=0,1$.
El exterior de cada recta tiene masa al menos ocho.
Recordemos las relaciones de NOVU para el tablero de área $A$,
con desnivel total $h$ y $N_o$ columnas en parejas de altura
común impar. Ponemos $w=N_o+1$, $j=J-h$. Así
$$
 \begin{gathered}
 A=12\alpha+8\beta+4\gamma+J,\qquad
 J=S+2M,\quad B=J+2\beta,\quad \beta=N_5+\Delta,\\
 D=w-1-j-2\beta\equiv2\beta\bmod4,\qquad
 \gamma\ge\lambda .
 \end{gathered}                                                     \tag{1}
$$
Aquí $M,N_5$ cuentan las rectas de masa tres y cinco.

## 2. Incidencias

Sea $i_F$ el número de unitarios en $F$,
$t=\max i_F$, $\Lambda=\sum\lfloor i_F/2\rfloor$,
$U=\Lambda-3$ y $m=M+N_5$.
Se cumple $S-h=U-2{\bf1}_{k=0}$ como en NOVU.
Por (1) el entero $U$ es par. Está acotado por 18 al contar
los 21 pares de unitarios.

* Si $t=2,3$ y hay $r$ rectas con tres unitarios, se tiene
  $U=18-2r$ y $r\le7$. Se cumple $m+k\ge r$ por masa impar.
  Cuando $U=4$ no hay rectas con dos unitarios.
* Si $t=4,5$ se tiene $U\ge8$ por
  [Sufijos impares](SUFIJOS_IMPARES.md), SFIM, (2).
* Si $t=6$ se tiene $U=6$. Si $t=7$ se cumple $U=0$ y $k>0$.

Así $S\ge h$. Cuando $D\le0$ se aplica literalmente el §1
de NOVU, incluido su barrido para $W\le24$ con $J_*=h$.
Desde aquí $D>0$. Sea $Y=\max(0,D-2\beta)$, múltiplo de cuatro.

### Dos concentraciones de unitarios

Usamos [Parejas impares](PAREJAS_IMPARES.md), PIQ, (1), (3)
y (4), con $K=k$ y estos nueve numeradores por fila.

| $t$ | denominador | numeradores | cota inferior de $E$ |
|---|---|---|---|
| 6 | 5 | 5, 2, 0, −2, 0, 10, 0, 0, 6 | $6-6k/5$ |
| 7 | 2 | 0, 2, 0, 0, 5, 0, 0, 0, 1 | $-(k-1)/2$ |
| 7 | 1 | 0, 1, 0, 0, 0, 0, 0, 0, 3 | $20-3(k-1)$ |

En la primera fila la suma de cortes impares fuera de la recta
se cuenta por su número $k$, también si fuera cero.
Se verifica PIQ, (3), hasta ocho dobles exteriores y la pendiente
por el paso de siete a ocho. Si $t=6$ resulta
$$
                  k\ge7,\qquad 5D\le6k-30-20\Delta .              \tag{2}
$$
En efecto $k=0$ da $D=-E<0$ y en otro caso
$D=-E-4\Delta$. Si $t=7$ se obtiene $k\ge9$ y $2D\le k-1$.

Para $t=7$ tomemos $y$ dobles exteriores a la recta de los
unitarios y $L$ la suma de $c_F-1$ sobre los demás cortes
impares. Cada uno de esos cortes tiene un unitario y
$(c_F+5)/2$ dobles. La suma de sus cortes es a lo sumo $2y$.
Cada corte cuenta a lo sumo $3c_F$ dobles. De las $7y$
incidencias, quedan al menos $y$ para las rectas de masa
tres y cinco. Así $M+2N_5\ge y$. Por PIQ, §2,
$$
 \begin{aligned}
 w&=1+2y-L-2\Delta,\\
 j+4\beta&=14y-L-6(k-1)+4\Delta
         \ge7(w-1)-6(k-1)+18\Delta .
 \end{aligned}                                                     \tag{3}
$$
En particular $Y=0$ porque $j+4\beta\ge2y$.
Si $k=0$, cada doble ve un número impar de unitarios en
alguna de sus rectas. Esa recta tiene masa tres o cinco.
Así $M+2N_5\ge(W-1)/2$, luego también $Y=0$.

### El mayor corte par

Sea $c$ el mayor corte positivo par o cero si no lo hay.
Cuando $c>0$ tomemos una recta de ese corte, con $a$ unitarios
y $d=(c+6-a)/2$ dobles. Escribamos
$$
 z=7-a,\qquad
 C=a/2+\max(a\lceil z/2\rceil,az-\tbinom z2)-3 .
$$
Como en SFIM, §2, se tiene
$$
      d\le k+m,\qquad
      zd\le k+m+\min\{z(z-1),2(U-C)\}.                            \tag{4}
$$
En la primera, cada doble de la recta necesita otra recta de
masa impar y los $d$ dobles usan rectas distintas. La segunda
se obtiene sumando las incidencias con unitarios exteriores
en esas rectas y las otras por dichos dobles, contando como
en SFIM las contribuciones a $\Lambda$.

Si $t\ne6$, se cumple $B-h\ge B_0$, donde $B_0$ es el máximo
de cero y los términos aplicables.

| Condición | Término |
|---|---|
| $c>0$, $k\le8$ | $c+6$ |
| $c\ge10$ | $3c+2-2k$ |

En efecto $a=0,2,4$ en este caso. Para la segunda cota
se usa $B-h\ge zc+C+z(6-a)-2k-3\binom z2$ como en SFIM.
Basta sustituir $c=10$ y usar $z\ge3$. Para la primera, la
segunda basta desde diez. Hasta ocho tenemos $U\ge4$ por
$k\le8$. Se sustituye en (4) para $a=0,2,4$, $c=2,4,6,8$,
$0\le k\le8$, $U$ par de cuatro a 18 y $0\le m\le7$.
La segunda desigualdad de (4) ya implica
$B-h=U+2m+2\Delta{\bf1}_{k>0}\ge c+6$.
Desde ocho en $m$ esto es inmediato.

## 3. Colocación

Usamos el sufijo de NOVU, §3, con $v=k-\Delta$ si $k>0$,
$v=1$ si $k=0$. El prefijo ocupa parejas de altura común par.
El sufijo tiene $w=v+2\lambda+\sum_{c_F>0\text{ par}}c_F$
columnas y lo forman, en ese orden, los caminos de cortes
pares en orden decreciente, los paquetes $0,-1$ y $v$ unos.
Para $k=0$ se cambia el último uno por cero. Si faltan los
caminos pares y $\Delta=0$, se adelantan dos unos a los
paquetes. Si $k<2$ hay algún camino par puesto que hay al
menos dos cortes positivos. Se tiene $w\ge7$ por (1).
En efecto $j\ge2$ salvo si $t=7$, cuando $v\ge9$.
Si $D=2$ se tiene $\beta\ge1$ y si $D\ge4$ basta $j\ge2$.

### Piezas de pie variable

Cuando $Y>0$ ponemos $g=\lceil Y/8\rceil$.
Usamos $g-1$ piezas consecutivas de ancho ocho y altura nueve
de NOVU, §3. A continuación usamos una de estas dos piezas,
según $Y$ módulo ocho. Indicamos las alturas por parejas.

| Resto | alturas | copias de $\alpha$ |
|---|---|---|
| 4 | 7, 5, 1 | de cero a dos |
| 0 | 9, 9, 7, 5, 1 | de cero a cinco |

Cada pieza de la tabla consume dos unidades de $S$.
Como en NOVU, cada copia de $\alpha$ corresponde a
$[2][4]+[2]^2$, cada una de $\gamma$ a $[2]^2$.
Completamos con $\gamma$ el resto del área.
El [certificado](marcas_siete_unitarios_en_cuatro.txt)
da las marcas en el formato de NOVU, §3, con ambas piezas en
ese orden y las opciones por cantidad creciente de $\alpha$.
Las tres filas finales se usarán en el §4.
Se verifican la primera columna sin marcas, los bordes
superior y derecho expuestos con edad a lo sumo uno y la
condición de la regla 3 de NOVU, §4, cuando se usa la opción
máxima. Así quedan protegidas a su izquierda las piezas de
altura nueve, que admiten cero, tres o seis copias de $\alpha$.

En total se ocupan $q=Y/2+1$ parejas desde la primera,
se gastan $F=2q-Y=2$ unidades de $S$ y se admiten todas las
cantidades de $\alpha$ de cero a $C_p/12$, con $C_p=9Y-12$.
El área usada es $C_p+F$. Si $Y=0$ ponemos $q=F=C_p=0$.
Para $Y>0$ tenemos $k>0$, $S-h=U\ge4$.
Los §§5–6 probarán $12\alpha+4\gamma\ge C_p$.
Usamos en las piezas $\min(\alpha,C_p/12)$ copias de $\alpha$.

En el sufijo las alturas comunes $b_i$ son impares salvo
la última cero. Para $Y>0$ quedan después de las piezas
$$
               w-1-2q=j+4\beta-2\ge2+4\beta
$$
columnas de altura común impar. Esto basta para la cabida de
las piezas. En los unos finales, si desde una pareja quedan
$l'$ columnas de altura común impar se tiene $b_i=l'-1$.
Esto da de derecha a izquierda al menos $3,5,7,9,11,\ldots$
bajo las piezas. Antes de los unos finales se tiene altura
al menos nueve si $k\ge9$. Para $k\le8$ la altura en los
paquetes es al menos $l'+1$, y en los caminos pares es al
menos $l'+1-c$. En este último caso (2) impide $t=6$ pues
$Y>0$. Por $B-h\ge c+6$ quedan al menos $c+4+2\beta$
columnas de altura común impar después de las piezas.

### Alturas tres y cuatro

Ponemos las $\beta$ copias de altura tres como en NOVU, §4.
Con $k\ge3$ hay a lo sumo una pareja de altura común uno y
alcanza sin repetir por $w-1-2q\ge2+2\beta$.
Para $k\le2$ hay un camino par y a lo sumo $c$ columnas en
parejas de altura común uno. Con $Y>0$ vuelve a alcanzar.

Para $k\le2$ y $Y=0$ usamos la cuenta de NOVU.
Si faltan $\eta>0$ parejas para altura tres, hay un último
camino par de longitud $r>w-1-2\beta=j+D\ge4$, sin paquetes.
Hay otro anterior pues $c\le B-h-6\le w-9$.
Por el orden, $2r\le w-1$. Las $(w-1-r)/2$ parejas disponibles
tienen altura común al menos $r+1\ge7$. Repetimos en las
primeras $\eta=\beta-(w-1-r)/2$ de ellas. Así
$\eta\le(w-1-r)/2$ y $4\eta\le2\beta-D$ por $2\beta+D\le w-1$.

Se aplican las cuatro reglas de NOVU, §4, para altura cuatro,
con los pies $e_i$ dados ahora por las alturas en cada pareja
y sin requisito al salir de las piezas, pues el borde derecho
final tiene edades a lo sumo uno. Si $r_i$ es la cantidad de
rectángulos de altura tres en la pareja, ponemos $d_i=b_i-3r_i$.
Las bases candidatas en el sufijo son $y=e_i+4u$ con $u\ge0$
entero y $y+4\le d_i$. Cuando se usa la regla 4 se elige antes
la posición que la justifica a la derecha. Se usa el orden
de derecha a izquierda. La cuenta de cuadrados de NOVU vale
con estos $q,F$ por $2q-F=Y$ y también vale el cierre con
dominós y sueltas porque $S-h-F$ es par no negativo.

## 4. Capacidad

Sean $A_s,T,L$ el área del sufijo, su número de posiciones
admitidas de altura cuatro y la pérdida de prefijo de NOVU, §5.
Para calcular $L$ usamos la pareja de prueba de altura
$b_*=w-1+2\Delta$ si $k>0$, cero en otro caso.
Las bases del prefijo tienen residuo $(e_0+1)\bmod4$ con
piezas, cero sin piezas. Se aplican las mismas reglas de
NOVU, con la regla 3 en el paso a la primera pieza cuando ésta
usa su opción máxima. Así $L=\max(0,2b_*-12T_*)$ para $T_*$
posiciones admitidas en la pareja de prueba. Las anteriores
en el prefijo admiten todas sus bases. El cálculo es válido
también en estos anchos porque $12\lfloor(b-f)/4\rfloor\ge2b$
para una altura par $b\ge6$ y residuo $f=0$, y para $b\ge10$
si $f=2$. Este último residuo solo puede ocurrir si $Y\ge8$,
lo que implica $w\ge13$.

Basta comprobar
$$
               12T+C_p+11\ge A_s+L-h-j-8\beta-4\lambda .          \tag{5}
$$
En efecto si se usan todas las copias posibles de $\alpha$
en las piezas, la misma cuenta de NOVU, (5), da la capacidad.
En otro caso no se piden posiciones de altura cuatro afuera
de las piezas.

Si (5) falla, todavía alcanza para $\alpha\le C_p/12+T$.
En los casos restantes usamos las tres opciones finales del
certificado, sustituyendo todas las piezas por una sola.

| $Y$ | alturas | $F$ | copias de $\alpha$ |
|---|---|---|---|
| 4 | 7, 7, 3, 3 | 4 | 3 |
| 8 | 13, 11, 9, 7, 3 | 2 | 7 |
| 12 | 13, 13, 13, 11, 5, 3, 3 | 2 | 10 |

Estas piezas usan cero copias de $\gamma$ y cumplen los mismos
requisitos de bordes, incluida la regla 3. Conservan $2q-F=Y$
y $F\le U$. Con el nuevo valor de $q$ se recolocan las
copias de altura tres y se recalculan $T,L$ y (5) tomando
$C_p$ como doce veces la última columna. Todo esto se usa
solo en el barrido del §6.

## 5. Sufijos grandes

Sea $l=w-c$ y $L_0=\min(2(w+1),\max(0,3l-w+24))$.
Por NOVU, §6, se tiene $L\le L_0$.
Para la primera elección de piezas basta
$$
         A_s\ge G+C_p+2\beta,\quad
         G=h+15w-6c+2L_0+306 .                                     \tag{6}
$$
Esto da $12\alpha+4\gamma\ge C_p$ por (1), $j\le w$,
$8\beta\le4w$. Para (5) probaremos
$$
           8T\ge A_s-C_p-F-h-6\beta-P,\qquad P=3w+2l+96 .
$$
Entonces alcanza $A_s\ge h+3P+C_p+3F+2\beta+2L-2j$,
que se sigue de (6).

### Pérdida de posiciones

Ponemos $n_i=d_i-e_i$ y $t_i$ igual al número de bases
admitidas en la pareja $i$ del sufijo. Para parejas consecutivas
con igual residuo de $e_i$ módulo cuatro, la regla 2 da
$$
 4t_i\ge n_{i+1}-(e_i-e_{i+1})-3(r_i-r_{i+1})_+-3.                \tag{7}
$$
En efecto se pueden tomar todas las candidatas hasta
$y+2\le d_{i+1}$ y $b_i\ge b_{i+1}$. La pérdida de
redondeo es a lo sumo tres. En los otros pasos bastará usar
(7) restando además cuatro veces la cantidad de candidatas
no admitidas de la pareja $i$. Esto vale porque
$n_i\ge n_{i+1}-(e_i-e_{i+1})-3(r_i-r_{i+1})_+$.

Las únicas transiciones de distinto residuo son $9\to7$,
$7\to5$ y $1\to0$. En ellas se pierden respectivamente a
lo sumo tres, dos y cuatro candidatas. Para verlo escribamos
$a'$ para la primera altura de la pareja siguiente, $d'$ para
su tope $d_{i+1}$. En igual residuo solo se puede perder una
candidata si $d'-1\le y<a'$. En las transiciones, de diferencia
$s=1,2$, se usa la base $y-s$ de la pareja siguiente si está
admitida. Se pierden a lo sumo tantas como allí más las del
intervalo $d'+s-3\le y<a'$, con separación cuatro.
Para $5\to1$ se pierde a lo sumo una por $a'-d'\le1$.
Esto da las cotas para $7\to5$ y $9\to7$ retrocediendo,
con una posible pérdida adicional por paso. Para $1\to0$
tenemos $a'-d'\le4$, y la pareja siguiente pierde a lo sumo
dos candidatas por la regla de igual residuo o no tiene
candidatas. Así se pierden a lo sumo cuatro.

Se suma (7) con las correcciones. Falta la primera altura
$n_0\le l$. El doble de la pérdida por redondeos es a lo
sumo $3w$. Con piezas, los descensos de los pies suman a
lo sumo nueve, los de $r_i$ a lo sumo uno y las candidatas
perdidas en las transiciones a lo sumo nueve.
El doble del costo adicional es a lo sumo $2(9+3+36)=96$.
Sin piezas solo hay que cubrir dos descensos de $r_i$, que
también caben. Como $2\sum n_i=A_s-C_p-F-h-6\beta$,
queda probado el enunciado sobre $8T$.

### Anchos

Ponemos $V=w-v$. Por NOVU, §6,
$$
      A_s\ge \max\{(w^2-cV-v)/2,\ cl+\tbinom v2\}.                 \tag{8}
$$
Para $t\ne6$ tenemos
$C_p+2\beta\le\max(w,9(w+3-B_0))$ y $B_0\le w-3$.
Si $w\ge121$, la cuenta de NOVU con $3c+2-2k\le w-3$
cuando $c\ge10$ da $cV\le3w^2/8$.
Así $A_s\ge5w^2/16-w/2\ge29w+338$, suficiente para (6).

Si $t=6$, por (2) tenemos $C_p+2\beta\le\max(w,11k)$,
$l\ge v\ge7$. Supongamos $w\ge701$.
Para $l\ge w/4$ basta $A_s\ge w(l-1)/2\ge w(w-4)/8$,
pues el lado derecho de (6) no supera $31w+321$.
Para $11\le l<w/4$ se tiene $L_0=0$, $k\le l+1$, y basta
$$
                   (w-l)l\ge10w+35l/2+318 .
$$
Vale en $l=11$ y la diferencia crece hasta $w/4$.

Si $l=7,9$ tenemos $L_0=0$, $D\le6$, $Y\le4$ y
$q\le3$, con $k\le10$. La primera meseta de $c$ columnas de
altura $l$ ya da $12\alpha+4\gamma\ge C_p$ por (1).
Para (5), por $j=w-1-2\beta-D$, basta
$$
       \sum_{i=0}^{(w-3)/2}(12t_i-2b_i+2+6r_i)\ge D .
$$
Cuando $l=9$, salvo las primeras $q$ parejas, la última de la
meseta y las cuatro que siguen con $b_i>0$, cada sumando es
al menos dos. En efecto se admiten todas las bases por la
regla 2 y $r_i$ vale cero o uno. Las ocho excepciones a lo
sumo cuestan a lo sumo 16 cada una y sobra desde 701.
Cuando $l=7$ queda $k=7$ por (2), $D=2$, $\beta\ge1$ y
no hay piezas. Tras la meseta quedan las alturas comunes
$5,3,1,0$. Cada pareja de la meseta admite la base cero,
también la última pues a su derecha queda altura al menos dos
después de colocar los rectángulos de altura tres.
Así aporta seis con $r_i=1$ y cero en otro caso.
Las tres siguientes aportan en total al menos $-6$.
Si $\beta=1$ aportan $4-4+0=0$. Esto alcanza en ambos casos.

El control verifica (6) con (8) para $73\le w\le119$ si
$t\ne6$ y $73\le w\le699$ con $l>33$ si $t=6$.
Se recorren los anchos impares, $0\le k\le w+1$,
$0\le c\le V$ par, exigiendo respectivamente $B_0\le w-3$
y $k\ge7$, con las cotas anteriores de $C_p+2\beta$.

## 6. Sufijos restantes

Recorremos los anchos impares de siete a 71 con
$0\le k\le w+1$, y de 73 a 699 con $7\le k\le34$ y $l\le33$.
Esto cubre el resto por $k\le l+1$. Tomamos $\Delta$ opuesto
en paridad a $k$, $h=\lfloor k/2\rfloor-\Delta$ salvo $h=1$
para $k=0$. Recorremos $0\le2\lambda\le V$ y las particiones
en pares positivos de $V-2\lambda$, no vacías si $k<2$.
Se reconstruye el sufijo y se calculan $A_s,B_0,G$.
Si (6) vale usando la cota
$\max(w,9(w+3-B_0))$ para $C_p+2\beta$ e incluyendo también
$11k$ en el máximo si $k\ge7$, se omite el perfil.

Recorremos $Y$ múltiplo de cuatro entre cero y $w-1$, solo
cero para $k=0$. Tomamos $\max(\Delta,{\bf1}_{Y=0})\le\beta$
con $2\beta\le w-3$. Para $Y>0$ ponemos
$D_-=D_+=Y+2\beta$, para $Y=0$ ponemos $D_-=2,D_+=2\beta$.
Si $5D_-\le6k-30-20\Delta$ ponemos $B_1=0$ por la posibilidad
de $t=6$. En otro caso ponemos $B_1=B_0$.
Exigimos $D_-\le w-1-\max(B_1,2\beta)$. Por (1) se requiere
$$
   \max(0,w-1-D_+-2\beta,B_1-2\beta)\le j\le w-1-D_--2\beta .
$$
Si (6) no alcanza, tomamos el mínimo $j_0$ par en este
intervalo que satisface los filtros siguientes, descartando
el ensayo si no hay tal valor. Usamos $D=w-1-j-2\beta$.

* Para algún $U$ par entre cero y 18 distinto de dos,
  $M=(j-U)/2+{\bf1}_{k=0}\ge0$, $m=M+\beta-\Delta$,
  debe cumplirse alguna de las cuatro opciones del §2 para
  $t$ en $\{2,3\}$, $\{4,5\}$, $\{6\}$ o $\{7\}$.
  En la primera se usa $U\ge4$, $2(m+k)\ge18-U$.
  En la segunda $U\ge8$. En la tercera $U=6$ y
  $5D\le6k-30$, y en la última $U=0$, $k\ge9$,
  $2D\le k-1$, $D\le2\beta$ y la cota (3) de $j+4\beta$.
* Si $c>0$ exigimos (4) para algún $a$ par entre cero y el
  máximo de la opción, hasta seis. Exigimos $a=0$ para la
  última opción y para la primera con $U=4$.
  Para $t=6$ excluimos $a=4$ pues una recta distinta de la
  de seis contiene a lo sumo dos unitarios.

Para $Y>0$ se verifica $12\alpha+4\gamma\ge C_p$ por (1)
sustituyendo $j$ por el extremo superior del intervalo y $A$
por $A_s+2\Delta b_*$, ya que para $\Delta=1$ hay prefijo
no vacío en este caso. Se verifica la cabida de las piezas y
los rectángulos, se calculan $T,L$ y se comprueba (5) usando
$j_0$ por $j$. Si falla, hay una segunda opción del §4 con
a lo sumo $C_p/12+T+1$ copias de $\alpha$. Se comprueba su
cabida y la de los rectángulos, se recalculan posiciones y
se verifica (5) con esa elección. En todos los casos alcanza,
lo que demuestra SIETU1. $\square$

## 7. Reproducción

El [programa](control_siete_unitarios_en_cuatro.cpp) vuelve a
comprobar los 103 369 valores de $\alpha$ de NOVU, §1.
Revisa 95 comparaciones de PIQ, (3), 3 152 incidencias de
corte par pequeño tras el filtro y 698 celdas de las piezas.
Las comprobaciones de área del §5 dan 43 164 y 13 968 918
casos. El §6 recorre 6 995 025 sufijos, 113 468 509 ensayos y
18 773 777 controles de posiciones, con 10, 7 y 11 usos de
las segundas opciones. El [registro](siete_unitarios_en_cuatro.log)
se reproduce con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_siete_unitarios_en_cuatro.cpp -o control_siete_unitarios_en_cuatro
./control_siete_unitarios_en_cuatro | diff - siete_unitarios_en_cuatro.log
~~~
