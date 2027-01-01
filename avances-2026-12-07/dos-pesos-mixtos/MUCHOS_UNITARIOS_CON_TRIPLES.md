# Tres caídas con muchos unitarios respecto de los triples

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y cantidades

**Teorema candidato.** Sea $N$ de rango tres sin lazos. Los pesos de sus
puntos son las multiplicidades de las clases paralelas. Suponga que hay
$u$ puntos de peso uno, $b$ de peso dos, $t\ge1$ de peso tres y ninguno
de otro peso. Sean $r=u+2b+3t-3$ y $h$ el vector del complejo de
independencia de $N^*$. Si
$$
       h_{r-3}\ge h_{r-4},\qquad u\ge6\,000\,000(t+1),
$$
entonces $h$ es una O-sucesión pura. No hay restricción en $b$ ni
condición de colinealidad.

Se usan resultados anteriores asistidos por cómputo para
[dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md) y para
[cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Por tanto en el resto suponemos $h_{r-3}>h_{r-2}$ y seis o más puntos
fuera de cada recta. La deducción siguiente en ese caso es a mano.
El umbral es suficiente, sin pretensión de ser óptimo. La prueba cubre
también estas dos regiones con las mismas hipótesis sobre las caídas.

- $K\ge1000(t+1)$ y $u\ge10000(t+1)$.
- $u\ge5000(K+t)+K$.

El parámetro $K$ se define a continuación. Si $K<1000(t+1)$, el umbral
del teorema implica la segunda condición.

Usamos [Diferencias](DIFERENCIAS.md), §2, y el tablero de
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
abreviado TC. En cada recta $L$ escriba $w_L$ para su masa, $h_L$ para
su número de triples y $c_L=(w_L-5)_+$. Se cuentan las rectas de dos
puntos. Sean $m_j$ y $m_{\ge j}$ los números de rectas de masa $j$ y
al menos $j$, respectivamente. Para $j=1,3$ sea $F_j$ la suma de las
cantidades de rectas por punto menos uno sobre los puntos de peso $j$.
Ponemos $F=F_1$ y
$$
 \begin{gathered}
 W=u+2b+3t-5,\quad B=\max c_L,\qquad K=W-B,\qquad D=W+K,\\
 \delta=W-\sum c_L=h_{r-3}-h_{r-4}\ge0,\qquad
 H=h_{r-3}=\binom{W+1}2-\sum_L\binom{c_L+1}2,\\
 k=H-h_{r-2}>0,\qquad C=h_{r-2}-h_{r-1},\qquad J=h_{r-1}-h_r,\qquad T=h_r .
 \end{gathered}
$$
En particular $K\ge6$. Las fórmulas de diferencias y del numerador
hasta grado $r+2$ dan
$$
 \begin{gathered}
 k=m_{\ge5}-1-\delta,\qquad C=2k+m_4+\delta,\qquad
 M=J-2C+k=m_3-F_3,\\
 F=2T-J,\qquad 2H=8C+3M+F-k,\qquad
 a=C-2k,\qquad \eta=J-C .
 \end{gathered}                                                     \tag{1}
$$
Aquí $M$ puede ser negativo. Si $S=T-C-M$ entonces $2S=F-M-k$.
El parámetro $\eta$ admite una expresión útil, como en
[Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md) para la diferencia
de los dos últimos descensos. Ponga
$$
 \tau=1-t+\sum_L(h_L-1)_+,\qquad
 R=\#\{L:h_L=0,\ w_L\ge3\}.
$$
Entonces
$$
         \eta=R-\tau,\qquad 0\le\tau\le K,\qquad
         C=\sum_L(w_L-3)_+-(W+2).                               \tag{2}
$$
En efecto $F_3=\#\{L:h_L>0\}+\tau-1$ y
$J-C=m_{\ge3}-1-F_3$. Las rectas que unen triples conectan todos esos
puntos, dando $\sum(h_L-1)_+\ge t-1$. Cada $h_L\ge2$ paga al menos
$h_L-1$ en cortes y, al excluir un corte máximo, aún hay que restar
$t-1$ en la definición de $\tau$. La última igualdad sale de (1).

### El tablero y las edades

Se quitan del triángulo entero $x,y\ge0,\ x+y<W$ los subtriángulos
$x\ge d,\ y\ge W-d-c_L$ sobre intervalos disjuntos $[d,d+c_L)$,
dejando un máximo a la derecha. El tablero $E$ tiene $H$ celdas, ancho
a lo sumo $K$ y altura a lo sumo $W$. Contiene el triángulo $x+y<K$ y
el rectángulo $x<K,\ y<B$. Por convexidad o usando $c_L\le B$ se tiene
$$
                          H\ge WK/2 .
$$
Las edades se cuentan en pasos arriba o a la derecha hasta una marca.
Como en TC, §2, basta conseguir las frecuencias $(T,J,C,k)$ para
edades $0,1,2,3$. En efecto las diferencias hasta $r-3$ no tienen
correcciones por puntos y vienen dadas por el tablero. A cada marca
$(x,y)$ se asigna el maximal de exponentes $(x,y,r-x-y)$.
Las tres primeras sombras recuperan el tablero y el cierre inferior
da las frecuencias anteriores. En cada pieza se usan también los símbolos
$T,J,C,k,M,F,a,\eta,S$ calculados a partir del histograma de esa pieza.
Son aditivos al conservarse las edades.

Usaremos piezas protegidas en el sentido de TC. Las edades se realizan
con sus marcas y en los bordes superior y derecho son a lo sumo uno.
Por la regla local de tomar uno más el mínimo de las edades de las
sucesoras al no estar marcada, no cambian al poner marcas externas.
Si un borde coincide con el del tablero, en esa dirección no se necesita
protección.

**Completar por colores.** Suponga resueltos $C,k$ y queden $N_0$
celdas con $J'\ge0$ unos por realizar. Escriba $F'=2N_0-3J'$.
Sea $D'$ una cota de la cantidad de sucesoras ausentes, contando para
cada celda restante las dos direcciones que no conduzcan a otra restante.
Si $F'\ge D'-2$, basta la regla de colores de TC, §2. En efecto, tomando
las marcas de un color $x+2y$ módulo tres y luego las celdas no cubiertas
en un paso, el total de marcas en los tres ensayos no pasa de $N_0+D'$.
Se elige el menor y se añaden marcas hasta tener $N_0-J'$. En particular
se puede usar $D'=D$ si las piezas ya puestas ocupan un ideal de orden.
En general sirve $D'=D+2A_0$ si se ocuparon $A_0$ celdas.

## 2. Cotas de incidencia y dos piezas

Para los unitarios se tiene
$$
 \begin{aligned}
  &M\le F+1,\qquad -M\le t(W+3),\qquad k-F\le K+1-M,\\
  &4F\ge uW-\sum_L i_L c_L ,
 \end{aligned}                                                       \tag{3}
$$
siendo $i_L$ la cantidad de unitarios en la recta.
En efecto toda recta de masa tres contiene un unitario, y
$\sum(i_L-1)_+\ge u-1$ por conexión. Cada triple ve a lo sumo $W+4$
puntos restantes. Para la tercera cota, los $u+t$ puntos impares también
dan $\sum(i_L+h_L-1)_+\ge u+t-1$. En cada recta
$$
 i_L+h_L-[w_L=3]-[w_L\ge5]\ge (i_L+h_L-1)_+
$$
salvo en las rectas sin impares de masa al menos seis. Cada una pierde
uno y usa un corte positivo. Hay a lo sumo $K+1$ de ellas. Al sumar y
usar $k=m_{\ge5}-1-\delta$ se obtiene (3). Para la última desigualdad,
cada unitario ve masa $W+4$ sobre las rectas incidentes, a lo sumo
$4+c_L$ en cada una.

**Muchos triples de rango tres.** Sea $m$ la mayor cantidad de triples
en una recta y $e=t-m$. Si $t\ge2$, para una recta con $m$ triples
defina $v_L=w_L-3h_L$ en todas las rectas. El presupuesto de cortes
implica
$$
      \sum_{h_L\ge2} v_L\le u+2b+(3-m)e .
$$
En efecto se descuentan $3m-5$ por la recta elegida y al menos $me$
por las restantes que unen un triple de ella a un exterior. Una de
estas con $h_L$ triples sirve a $h_L-1$ parejas, a lo sumo $3h_L-5$.
Al contar incidencias con cada triple,
$$
 \sum_{h_L\ge1} v_L
 \ge t(u+2b)-(m-1)\sum_{h_L\ge2}v_L .
$$
Como la suma de los excesos de las rectas con triples en la última
fórmula de (2) es $\sum_{h_L\ge1}v_L+3(t-1+\tau)$, resulta
$$
 C\ge e\big(u+2b+(m-1)(m-3)\big)+3\tau,\qquad
 \tau\le e(t-1).                                                  \tag{4}
$$
Para la segunda basta separar la recta elegida. Los términos de las
demás se cobran a parejas con al menos un triple exterior, en cantidad
$me+\binom e2$, y se descuenta $e$. Si todos los triples están en esa
recta, sea $w$ la masa de los demás puntos fuera de ella. Entonces
$\sum_{h_L\ge1}v_L=u+2b+(t-1)w$, dando $C\ge(t-1)w\ge K$.
Aquí $w\ge K$ porque esa recta tiene masa al menos seis.
Si $t=1$ se tiene $\tau=0$, y $C>0$ implica $R\ge1$ por (2),
ya que las rectas por el triple aportan exactamente $W+2$.

### Dos piezas con $C>J$

De [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), §3, usamos
la pieza protegida de diez por diez con $k=0,C=24,J=23$.
La siguiente pieza protegida de doce por doce tiene
$$
                    k=26,\quad C=49,\quad J=46,\quad F=0 .
$$
Así da $a=-3$ y $\eta=-3$. Las filas de edades se leen de arriba
abajo y de izquierda a derecha. Se marcan los ceros.

~~~text
101010101010
212121212121
323232323210
103210210321
212101321210
323212210321
321023321210
102121032321
213232110210
322103221321
210212102210
321323213321
~~~

Se comprueba mirando las sucesoras de cada entrada positiva.
La tabla se obtuvo recorriendo columnas de edades desde la derecha,
exigiendo sombras de un paso de las marcas disjuntas y completas.
Eso explica que $F=0$.

## 3. Si $K\ge1000(t+1)$ y $F\ge D$

Suponemos $u\ge10000(t+1)$ y ponemos $Y=(t+1)W$. Así $H\ge500Y$
y $D\le Y$. Sea $q$ el número de cuadrados de dos por dos completos
de la cuadrícula alineada con el origen. Como en TC, §2,
$$
 L=H-4q\le D,\qquad 8(C-q)=2L+k-F-3M .
$$
Tomamos
$$
 p=\max\{\lceil k/12\rceil,\ \lceil(C-q)/3\rceil,\
       \lceil(k-F+D-2)/9\rceil,\ \lceil -M/5\rceil\}.
$$
Por (3) los tres últimos términos no superan $Y/3+1$.
En efecto $-M\le 1{,}01Y$ y $k-F\le K+1-M$.
Se dispone de al menos $p$ cuadrados alineados de ocho por ocho.
Como en TC, §4, avanzando siete en ambas direcciones se pierden
a lo sumo $7D$ celdas. Basta $H-7D\ge64p$, que para el primer término
se sigue de $15k\le2H-3M\le2H+4Y$.

Si $C\ge19p$ se usan $p$ de esos cuadrados formando un ideal con
las piezas de TC, (7). Sus contribuciones cumplen
$$
     C_0=19p,\qquad M_0\le-5p\le M,\qquad
     F_0=\max(k\bmod3,k-9p)\le F-D+2 .
$$
Se completa el ideal con $C-19p$ cuadrados ordinarios, cada uno con
una marca arriba a la derecha. Esto es posible porque $C-3p\le q$.
Quedan $M-M_0\ge0$ edades uno y se termina por colores.

### Si $C<19p$

Ahora $C\le7Y$. En efecto, cuando el máximo viene de $\lceil k/12\rceil$
se tiene $2k\le C<19(k+11)/12$ y $k\le41$. Por (1) y (3),
$$
 F\ge H/2-2C-1\ge D+24C .
$$
Tenemos además $\tau\le C/1000$ por (4) y $C\ge2k$.
Si $C<100$ solo puede haber un triple, y en ese caso $R\ge1$.

Use el rectángulo de ancho $w=\lfloor K/2\rfloor$ y alto
$\lfloor W/3\rfloor$ desde el origen. Cabe porque
$\max(B,K/2)\ge W/3$. Si $C\ge100$, ponga
$$
                s=\tau+\lceil C/(w-2)\rceil .
$$
Se tiene $24s+52\lceil s/3\rceil\le42s+35\le C$, pues $w\ge1000$.
Si $a\ge24s$, use $s$ piezas de diez por diez. En otro caso
$k\ge26\lceil s/3\rceil$ porque $C=a+2k$, y use $\lceil s/3\rceil$
piezas de doce por doce. En ambas alternativas se han consumido al
menos $s$ unidades de $C-J$ y quedan $k_1,a_1\ge0$ por realizar.
Para $C<100$ omita las piezas y ponga $k_1=k,a_1=a$.

Apile ahora franjas de tres filas con $k_1$ barras de dos por tres y
$a_1$ de uno por tres en total. Cada barra lleva solo la marca superior
derecha. Una de dos da $(k,C,J)=(1,2,2)$ y una de uno da $(0,1,1)$.
Póngalas de izquierda a derecha hasta ancho a lo sumo $w-1$, pasando
a la siguiente franja cuando la próxima barra no quepa. Al final de
cada franja se añade una columna de edades $0,0,1$ de arriba abajo.
Esa columna protege la barra precedente pues la celda inferior no
está marcada. Dentro de la franja todas las celdas inferiores de las
barras tienen la misma protección a su derecha. Las franjas completas
y la última, incluida su columna adicional, son piezas protegidas.

Se usan a lo sumo $\lceil C/(w-2)\rceil$ franjas, pues cada una
salvo la última empleó al menos $w-2$ columnas en barras. Quedan
resueltos $C,k$. La suma de los valores de $\eta$ usados no supera
$-\tau\le\eta$ si $C\ge100$, y si $C<100$ se usó una unidad a lo
sumo, permitida por $R\ge1$ y $\tau=0$. Por tanto quedan edades uno
en cantidad no negativa.

Las piezas grandes caben por filas debajo de las franjas. Hay a lo
sumo $C/24$ piezas, por lo menos $\lfloor w/12\rfloor\ge w/24$
plazas por fila y cada fila usa a lo sumo doce unidades de altura.
Contando también las franjas la altura no pasa de
$18C/w+15\le W/3$ por $w\ge0{,}49K$.
El área ocupada $A_0$ no supera $6C$, como se ve en cada pieza y
en cada franja con su columna final. Su contribución a $F$ no supera
$2A_0$. Así $F\ge D+24C$ deja al menos $D+2A_0$ para completar por
colores. Queda probado este caso.

## 4. Si $K\ge1000(t+1)$ y $F<D$

Seguimos con $u\ge10000(t+1)$. Tome una recta $A$ con la máxima
cantidad $i$ de unitarios. Sean $l,m$ sus dobles y triples, y
$v,z,e$ los unitarios, dobles y triples exteriores. Sea
$K_A=v+2z+3e$. Por (3) se tiene $4F\ge(u-i)W$, así que $v\le7$.
La recta tiene corte positivo y $K_A\ge K$. Además
$$
                  F\ge (i-1)K_A/4+v(i+l+m-1).                      \tag{5}
$$
En efecto para cada unitario de $A$ las demás rectas incidentes
reparten la masa exterior en grupos de masa a lo sumo cuatro más su
corte. Esos cortes no se repiten y suman a lo sumo $K_A$. Cada
unitario exterior ve a los $i+l+m$ puntos de $A$ en rectas distintas.

Si $v\ge2$, el lado derecho de (5) menos $W+K_A$ es
$$
     (i-9)K_A/4+(v-1)i+(v-2)l+(v-3)m-v+5\ge0 ,
$$
imposible. Luego $v\le1$, pudiendo estar todos los unitarios en $A$.
De (5) y $F<D\le W+K_A$ resulta
$$
           2l>(i-9)K_A/4-i-3m+5,\qquad l\ge iK_A/10 .
$$
Usamos $i\ge10000(t+1)-7$ y $K_A\ge2000$.
Cada otra recta tiene masa a lo sumo $K_A+3$, de modo que
$K_A=K$, $B=i+2l+3m-5$ y $W+3\le3l$.
Se tiene $z=(K-v-3e)/2\ge0{,}49K$.

### El borde si $K$ es impar

En el rectángulo de ancho $K$ y alto $B$ ponga $q_0=l-2K>0$.
En cada punto exterior, entre sus rectas a los puntos de $A$, a
lo sumo $K-1$ contienen otro exterior. Por tanto $a=m_4+\delta$
alcanza $z(l-K)$ por las parejas ordinarias de dobles de ambos lados.
Si $e\ge1$, también $k\ge q_0$ por las parejas ordinarias de un
triple exterior con los dobles de $A$, pues $\delta\le K$.

- Para $K$ par no se reserva nada.
- Si $K$ es impar y $v=1$, tomamos en la última columna desde abajo
  $q_0$ dominós verticales con marca arriba. Se aporta $M=F=q_0$.
- Si $K$ es impar y $v=0$, se tiene $e\ge1$. En las últimas tres
  columnas apile desde abajo $q_0$ rectángulos de tres por dos con
  marca superior derecha. Añada inmediatamente encima una fila
  $1,0,0$ de izquierda a derecha. La celda superior izquierda de
  cada rectángulo tiene edad dos y su sucesora superior queda sin
  marca. Las demás edades se preservan por la regla local. La
  contribución total es
  $k_0=q_0,\ C_0=2q_0,\ J_0=2q_0+1,\ M_0=1-q_0,\ F_0=3$.

Use primas para las cantidades que faltan. En las primeras $K-\rho$
columnas, donde $\rho=0,1,3$ respectivamente, tome los $q$ cuadrados
completos de dos por dos alineados con el origen. Quedan fuera
$L'=H'-4q$ celdas. Se tiene
$$
             L'\le 3i+9t+17K,\qquad F'\ge 2L'+10 .                 \tag{6}
$$
En efecto, en esas primeras columnas se pierden a lo sumo $W-B=K$
celdas por las diferencias de alturas en parejas y a lo sumo otras
$K$ por la paridad de las alturas comunes, dos por pareja. Las últimas $\rho$ pierden a lo sumo
$3(W-2q_0)\le3i+9t+15K$. La segunda desigualdad vale con esta cota
por (5), ya que al descontar el borde queda al menos $(i-1)K/4-3$.

### Las piezas restantes

Sea $Y=(t+1)l+K^2$. Usaremos
$$
 \begin{gathered}
 Y\le lK/500,\qquad 0\le k'\le2Y,\qquad C'\ge lK/3,\qquad
 M'\ge-3Y,\qquad M'-F'\le2l .
 \end{gathered}                                                     \tag{7}
$$
La primera es consecuencia de $l\ge iK/10$ y la cota de $K$.
Para $k$ toda recta de masa al menos cinco distinta de $A$ usa una
pareja exterior o junta un punto de $A$ y un exterior, al menos uno de
ellos triple. Así $k\le\binom K2+le+mK$. Para $C'$ basta
$C'\ge z(l-K)-2l$. Las de $M'$ se siguen de (3) y de las contribuciones
del borde.

Ponga $p=Y$ piezas de ocho por ocho de TC, (7), con $k'$ treses.
Su $F_0$ es a lo sumo dos y su $M_0$ está entre $-8p$ y $-5p$.
Sean $F'',M'',C'',S''$ los saldos y $q''=q-16p$. Resulta
$$
    M''\ge0,\quad F''\ge 2L'+8,\qquad
    2S''=F''-M'',\qquad 8(q''-C'')=F''+3M''-2L' .
$$
Usaremos además
$$
                  j=\left\lceil(M''-F''+2L')_+/8\right\rceil
$$
piezas de ocho por catorce de TC, §6. Cada una aporta
$C=25,M=8,S=-4,F=k=0$ y ocupa 28 cuadrados. Se tiene
$8j\le M''$ y $3j\le q''-C''$. Para $j=0$ son inmediatas y
para $j>0$ se usa $8j\le M''-F''+2L'+7$ con $F''\ge2L'+8$.

Por (6), (7) y $L'\le l$ tenemos $j\le2p$.
Se pueden reservar $p+j$ emplazamientos alineados de ocho por
catorce en el rectángulo de ancho $K-\rho$ y alto $B$, pues
$$
  \left\lfloor\frac{K-\rho}8\right\rfloor
  \left\lfloor\frac B{14}\right\rfloor
               \ge (K-10)(2l-18)/112\ge lK/70\ge3p .
$$
Cada pieza menor se usa en una esquina de su emplazamiento y los
cuadrados no empleados quedan disponibles. Se consume a lo sumo
$19p+25j\le69Y\le C'$. Faltan por tanto
$0\le C''-25j\le q''-28j$ cuadrados ordinarios. Quedan
$M''-8j\ge0$ dominós y $S''+4j\ge L'$ sueltas por realizar.
Marcamos las $L'$ celdas exteriores a los cuadrados y desarmamos
los cuadrados sobrantes en dominós, partiéndolos en sueltas según
haga falta. El área da exactamente la paridad y cantidad requeridas.
Esto finaliza el caso $F<D$.

## 5. Si $u\ge5000(K+t)+K$

Ponga $G=K+t$ y cambie de recta. Ahora escoja para $A$ una de masa
máxima. Se tiene $B>0$ y usamos las letras $i,l,m,v,z,e$ del §4 para
esta nueva recta. Así
$$
 B=i+2l+3m-5,\qquad K=v+2z+3e,\qquad i\ge5000G .
$$
Escriba $d=v+z+e\ge6$.

### Franjas asociadas a los dobles

Sea $q_0=(l-2K)_+$. En la base del rectángulo de ancho $K$ y alto
$B$ colocamos $q_0$ franjas de dos filas. En cada una usamos en el
mismo orden $e$ rectángulos de ancho tres, $z$ de ancho dos y $v$
de ancho uno, marcando su esquina superior derecha. Los histogramas
$(T,J,C,k)$ respectivos son
$$
                (1,2,2,1),\qquad(1,2,1,0),\qquad(1,1,0,0).
$$
Añadimos una fila de marcas salvo en la primera columna de cada
grupo de ancho tres, que tiene edad uno. Se añade incluso para
$q_0=0$. En los rectángulos de ancho tres la esquina superior
izquierda, de edad dos, tiene encima una celda sin marcar en la
siguiente franja o en la fila añadida. Los demás bordes superiores o
derechos de los rectángulos tienen edad a lo sumo uno. Se conservan
pues todas las edades.

Quedan el rectángulo de altura $B'=B-2q_0-1\ge i-6$ y las celdas
por encima del rectángulo original. Las cantidades pendientes son
$$
 \begin{gathered}
 k_1=k-q_0e,\qquad a_1=a-q_0z,\qquad C_1=2k_1+a_1,\\
 \eta_1=\eta-q_0(v+z)-e .
 \end{gathered}
$$
Se cumplen
$$
 \begin{aligned}
 &0\le k_1\le3KG,\qquad e(i-K)\le a_1\le ie+3KG,\\
 &C_1\le ie+9KG,\qquad -K-e\le\eta_1\le iz+4KG .
 \end{aligned}                                                       \tag{8}
$$
Si $e=0$ vale además $\eta_1\ge0$.

En efecto, cada exterior al unirse a los puntos de $A$ ve a lo sumo
$d-1$ parejas no ordinarias, porque cada una usa otro exterior
distinto. En la fórmula de $k$ la recta $A$ cancela el término $-1$.
Si $q_0e>0$, cada triple exterior da al menos $l-K$ rectas ordinarias
de masa cinco con los dobles de $A$ y $\delta\le K$. Se obtiene
$k\ge q_0e$. Las rectas ordinarias de triples exteriores con unitarios
de $A$ y las de dobles exteriores con dobles de $A$ aportan a $a$
al menos $e(i-K)+q_0z$. Para $R$ cada unitario o doble exterior aporta
al menos $q_0$ rectas ordinarias con dobles de $A$. Usamos (2) y
$\tau=0$ cuando $e=0$.

Para las cotas superiores, a lo sumo $\binom d2$ rectas tienen dos o
más exteriores. Sumando todas las posibles parejas ordinarias con un
punto de $A$ obtenemos
$$
 k\le le+mK+\binom d2,\quad
 a\le ie+lz+mK+\binom d2+\delta,\quad
 R\le1+iz+l(v+z)+\binom d2 .
$$
Entonces (8) sale de $l-q_0\le2K$, $e\le K/3$, $z\le K/2$ y $m\le t$.

### Un dibujo periódico para el borde

Usamos el siguiente período de cuatro columnas y seis filas de
arriba abajo, con la columna final en el borde derecho.

~~~text
0211
0022
1110
2221
2102
2100
~~~

Al repetirlo verticalmente todas las entradas positivas cumplen la
regla de sucesoras. En la última columna la edad se determina solo
por la sucesora superior. Cada período tiene $k=0,C=9,J=8$.
Para truncar tras $P$ períodos ponemos encima dos filas, la más
alta de ceros, la siguiente de ceros salvo unos sobre los doses de la
primera fila del dibujo. De este modo la regla sigue cumpliéndose.
Podemos usar el dibujo solo en las cuatro últimas columnas del
rectángulo, marcando todo a la izquierda. El bloque resultante de
$(6P+2)K$ celdas da
$$
                   C_0=9P,\qquad \eta_0=-P+1,\qquad k_0=0 .
$$

También podemos usar $w=\lfloor K/4\rfloor$ copias contiguas,
terminando en el mismo borde. Cada copia se desfasa una fila hacia
arriba respecto de la de su izquierda. Numerando desde cero, en la
fila $r$ la copia $j$ usa la fila $(r+j)\bmod6$ de la tabla.
Cada dos en la última columna de una copia queda al lado de una
entrada positiva en la copia siguiente pues a las filas 1 y 4 de
la tabla corresponden las filas 2 y 5. Las $K-4w$ columnas sobrantes
van a la izquierda, cada una con edades periódicas $0,1,2,0,1,2$.
Sus doses también quedan protegidos por la columna siguiente.
El mismo remate de dos filas añade $j_c\le K$ unos, tomados sobre
todos los doses de la primera fila. En total tenemos
$$
               C_0=(2K+w)P,\qquad \eta_0=-wP+j_c,\qquad k_0=0 .
$$
En cada alternativa las edades no dependen de las marcas por
encima. Solo necesitamos el borde derecho verdadero a lo largo
de estas filas.

### Barras y cota de área

Se elegirá uno de esos bloques, o ninguno ($C_0=\eta_0=0$), con
$C_0\le a_1$ y $\eta_0\le\eta_1$. Encima ponemos $k_1$ barras de
dos por tres y $a_1-C_0$ de uno por tres como en el §3, en franjas
de tres filas completas. Agrupamos por separado barras del mismo
ancho. Caben respectivamente $\lfloor K/2\rfloor$ y $K$ por franja.
Se alinean a la derecha y se marca todo espacio sobrante a la
izquierda. Las edades se conservan porque la barra final tiene a su
derecha el borde real. El área de las franjas no supera
$$
 3(C_1-C_0)+3\left(\left\lceil k_1/\lfloor K/2\rfloor\right\rceil+2K\right)
      \le3(C_1-C_0)+10KG .
$$
En efecto se pierde a lo sumo una columna por franja llena y menos de
dos anchos completos en las franjas finales. Se usan $k_1\le3KG$,
$\lfloor K/2\rfloor\ge K/3$, $K\ge6$ y $G\ge7$.

Solo quedan $J_*=\eta_1-\eta_0$ edades uno y el resto marcas.
Ponga $\rho=v+2z=K-3e$. Denote por $N_f$ el área que queda de las
$KB'$ celdas después del bloque y las barras. Un saldo no negativo
basta para que quepan, pues se trabaja por filas completas.

**Si $\rho\ge K/10$.** Si $e=0$, omitimos el bloque. Si $e>0$,
usamos el de las últimas cuatro columnas con $P=K+e+1$. Tenemos
$9P\le14K\le a_1$, $\eta_0=-K-e$ y $(6P+2)K\le10KG$.
En ambas alternativas
$$
 \begin{aligned}
 0\le J_*&\le iz+5KG,\\
 N_f&\ge iK-6K-3C_1-20KG\ge i\rho-48KG>0 .
 \end{aligned}
$$
Sea $N_0\ge N_f$ el área restante total. Es un ideal de orden
trasladado, de ancho a lo sumo $K$ y altura a lo sumo $N_0/K+K$,
pues sobre las filas completas quedan a lo sumo $K$ filas más.
Así podemos usar $D'=N_0/K+2K$. Se tiene
$$
 2N_0-3J_*-D'\ge i(2v+z-\rho/K)-113KG
             \ge i\rho/3-113KG\ge0 .
$$
Se completa por colores.

**Si $\rho<K/10$.** Ahora $e>3K/10$. Usamos el bloque de $w$ copias
con $P=400G$. Como $w\ge K/7$ se tiene
$$
 C_0\le900KG\le e(i-K),\qquad
 0\le wP-2K-e\le J_*\le iz+4KG+wP .
$$
Contando el bloque y las barras,
$$
 \begin{aligned}
 N_f&\ge iK-6K-(6P+2)K-3(C_1-C_0)-10KG\\
    &\ge i\rho+3wP-39KG,\\
 N_f-2J_*&\ge iv+wP-47KG\ge K .
 \end{aligned}
$$
Por tanto en las filas completas caben $J_*$ dominós verticales
disjuntos, incluso perdiendo una fila. En ellos se marca la celda
superior y se marca también todo lo demás, incluidas las celdas
sobre las filas completas. Esto termina la construcción y la
demostración.

## 6. Comprobaciones auxiliares

El [control](control_muchos_unitarios_con_triples.py) comprueba las
distancias a las marcas de las dos tablas cuadradas, las franjas,
los casos de borde y los dibujos periódicos. Lo hace con las marcas
propias y añadiendo todas las marcas externas permitidas. También
ensaya las cotas en ejemplos con una recta y todas las demás
ordinarias, calculando $T$ por incidencias y $J$ a partir de $F$.
En el §3 toma los cortes de una celda a la izquierda. En el §4
ensaya ambos extremos del intervalo de la contribución a $M$.
En el §5 prueba los dos extremos de $j_c$ cuando hay varias copias.
Los ejemplos recorren las alternativas de los §§3–5. Son pruebas
de consistencia, sin intervención en la demostración.

Para reproducir el [registro](muchos_unitarios_con_triples.log),

~~~sh
python3 -B control_muchos_unitarios_con_triples.py
~~~
