# Exceso de parejas en el canje de rayos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usamos los datos de [Canje de rayos](CANJE_DE_RAYOS.md), abreviado CR,
§2. En la simplificación del dual de rango tres y sin lazos hay una
recta $A$ que contiene al centro $p$ y a otros $u+t$ centros.
Son $u\ge1$ de peso $a$ y $t\ge1$ de peso $a+b$ con $a>0$, $b\ge2$.
Todos los ordinarios tienen peso $b$. Hay $g$ en $A$ y $s\ge6$ fuera.
Cada centro parte los exteriores por sus rayos distintos de $A$.

Forme una lista de enteros positivos con repeticiones.

- Por cada parte $k\ge3$ de un centro de peso $a$ distinto de $p$,
  anote $k-2$.
- Por cada parte $k\ge2$ de un centro de peso $a+b$ distinto de $p$,
  anote $k-1$.

Sean $R$ la suma de la lista, $o$ la cantidad de entradas impares y
$l$ la cantidad de entradas uno. Con la notación de CR se tiene
$R=R_1+D$. Escriba $B=B_1$, suma de $k-1$ para todas las partes de
los $u$ centros. Sean $d_p$ la suma de $k-1$ para las partes de $p$ y
$R_0$ la suma de $|L|-2$ para las rectas que evitan a todos los centros.

**Teorema candidato a mano.** Suponga
$$
                 d_p+2R+R_0\le s.                                    \tag{1}
$$
Basta cualquiera de estas condiciones para que $h$ sea una O-sucesión pura.

1. $u=1$, sin restricción sobre el peso de $p$.
2. $s$ es par y $a_p\ge2b$.
3. $s$ es impar y $o\le u$, sin restricción sobre el peso de $p$.
4. $s$ es impar, $a_p\ge b$ y
   $0<o-u\le \min(l,us-2B+R)$.

Por CR, §2, para $a<b$ la hipótesis (1) se deduce de
$a_p\ge 2b+a-1$ y $h_{r+2-2b-a}\ge h_{r+1-2b-a}$, donde $r$ es el
rango del dual de la matroide de rango tres. Así, para tres caídas
con un cuádruple sobre $A$, exteriores dobles, un triple o más en
$A$ y los demás de pesos uno y dos, basta que $s$ sea par, cualquiera
sea la cantidad de unitarios. Si no hay unitarios se usa CR con $u=0$
cuando $t\ge2$, o [Tres colas](TRES_COLAS.md) cuando $t=1$.

## 2. Cómo repartir la lista

Si $B\le u\lfloor s/2\rfloor$ ya se aplica CR. Supongamos lo contrario.
Así $R_1\ge1$ porque de otro modo las $u$ particiones solo tendrían
unos y doses y no podrían dar tal valor de $B$.

Una entrada $q$ puede usarse como parte de tamaño $q+2$ en una fila
de peso $a$ o de tamaño $q+1$ en una de peso $a+b$. Elegir la otra
opción es el canje de CR, §1, en uno u otro sentido. Si se elige
la primera opción para $m$ entradas de suma $S$, en las $u$ filas
deben quedar además
$$
       P=B-S-m\ \text{doses},\qquad J=us-2B+S\ \text{unos}.           \tag{2}
$$
En efecto la suma de $k-1$ no cambia en esas filas. En las $t$ filas
las partes $q+1$ ocupan a lo sumo $2R\le s$. Se completa con unos.
El recuento de parejas del núcleo y la identidad de series se conservan
por CR en cuanto logremos el reparto. Las filas correspondientes a
$p$ y los ordinarios sobre $A$ no intervienen en el canje.

### Un único centro de peso menor

Sea $u=1$. Ordene la lista $q_1\ge\dots\ge q_n$. Aquí $n$ cuenta
entradas. Sea $L=2B-s>0$. Tome el prefijo más corto de suma al menos
$L$, de longitud $i$. Existe porque en el reparto original (2) da
$R_1\ge L$. Denote su suma por $S_i$. Afirmamos
$$
                            S_i+i\le B.                              \tag{3}
$$
En efecto $B\ge R+1$ y $B\ge R+L/2$ por (1). Para $i=1$ basta la
primera cota. Si $x=q_i=1$, la suma es exactamente $L$. La cantidad
original de entradas en la primera opción es al menos $i$ por el orden
de la lista. Luego $L+i\le B$ por (2) en el reparto original. Si
$x\ge2$ e $i\ge2$, entonces
$$
               L\ge(i-1)x+1\ge2i-1.
$$
La segunda cota y la integridad dan $B\ge R+i$, como se pedía.

Alargue el prefijo si hace falta hasta $m=\max(i,\lceil n/2\rceil)$.
Para $m=\lceil n/2\rceil$ la cola suma al menos $m-1$, luego
$S_m+m\le R+1\le B$. Así (2) es no negativa en las dos cuentas.
La partición de peso $a$ recibe el prefijo. Cada parte $q_j+1$ de
la cola cabe en una parte distinta $q_{j-m}+2$ del prefijo.
Por subdivisión en esa parte y unos, y en unos en todo otro espacio,
la primera fila de peso $a+b$ refina a la de peso $a$. Las demás son
de unos. En el eje $X$ se pone solo $p$ y en el eje $Y$ las filas en
el orden descrito.

### Dos o más centros de peso menor

Ahora $u\ge2$ y $B>u\lfloor s/2\rfloor$, por lo que
$B\ge s\ge2R$. Se pueden elegir todas las entradas en la primera
opción en cuanto al número de doses, pues $S+m\le2R$.
El número de unos sería $J_*=us-2B+R$, que es el número original
de unos en las $u$ filas más $D$. En particular es no negativo.

**Exterior impar.** Si $o>u$ en el caso 4, deje $o-u$ entradas uno en
la segunda opción y ponga todas sus partes de tamaño dos en una fila
de peso $a+b$. Es posible por (1) y (2). En el caso 3 no deje ninguna.
Hay ahora $o'=\min(o,u)$ entradas impares en la primera opción y
$J\ge u-o'$. En efecto, en el caso 4 esto se deduce de $J_*\ge o-u$.
En el caso 3, entre las $u$ filas originales por lo menos $u-o$ no
tenían parte impar larga, por lo que necesitaban al menos un uno.

En la primera fila de peso $a$ ponga todas las partes largas pares
y la mayor de las impares si hay alguna. Caben porque para $q\ge2$
se cumple $q+2\le2q$ y a lo sumo una parte usa la unidad adicional
de $q=1$. Así se ocupan a lo sumo $2R+1\le s$ posiciones.
Reparta las demás largas impares en orden decreciente, una por fila,
y deje las filas sin largas para el final.

Complete cada fila con todos los doses que quepan. Quedan $u-o'$ unos.
Cada fila refina a la anterior. Una larga impar se parte en la
siguiente larga impar y doses, o bien en un uno y doses si no queda
otra larga impar. Las largas pares se parten en doses. Para llegar a
$J$, parta doses en dos unos, desde la última fila hacia la primera.
La paridad y la cantidad disponible se siguen de (2). Si se cambia
una fila, las siguientes ya no tienen doses y su parte larga impar,
si la tienen, se sigue obteniendo de la larga impar anterior.

En $X$ ponga $p$ y después las filas de peso $a+b$, empezando por
la que lleva los doses si la hay. En $Y$ ponga las $u$ filas en su
orden. En la transición desde $p$ solo se necesita $a_p\ge b$ si
hay doses de llegada. Para filas de unos se trata de un refinamiento.

**Exterior par.** Tome todas las entradas en la primera opción.
Ponga en una fila $V$ de peso $a$ las partes con $q\ge2$. Su longitud
total $H$ es a lo sumo $2(R-l)\le s-2l$. Las $l$ ternas se reparten
entre $V$ y otra fila $W$ del mismo peso. Queremos que a lo sumo una de
las dos filas tenga longitud impar antes de completar con doses.

Si $l=0$ no hay nada que hacer. Si $l=1$ y cabe la terna en $V$,
póngala allí. Si no cabe, $H=s-2$ es par y se pone en $W$.
Si $l\ge2$, tome un entero par $x$ entre $l/3$ y $\min(l,s/3)$.
Para $l=2,3,4,5$ sirve dos pues $s\ge6$. Para $l\ge6$ basta
el intervalo de $l/3$ a $2l/3$, que mide al menos dos. Ponga $x$ ternas en $W$ y el resto en $V$. Caben pues
$3x\le s$ y $H+3(l-x)\le s$. En este caso $l\ge2$, la longitud usada en $W$ es par.

Complete las $u$ filas con todos los doses posibles. Quedan cero o
un uno en total. Por paridad, (2) permite alcanzar $J=J_*$ partiendo
doses. En $X$ ponga $p$ seguido por $W$. En $Y$ ponga $V$, después
las $t$ filas de unos de peso $a+b$ y por último las $u-2$ filas
restantes ordenadas por cantidad no creciente de doses. Los dos
pasos que pueden no ser refinamientos tienen tamaños de llegada a
lo sumo tres desde $p$ y dos desde el último centro de peso $a+b$.

## 3. El núcleo y las inserciones

El canje inverso puede aumentar un tamaño del núcleo. Justificamos
expresamente la separación que usaba CR. Sea $d=s+g$ y forme la lista
de rectas ordinarias como en CR, §3. Su cuenta de parejas es
$\binom d2$. Las partes que no han crecido siguen satisfaciendo la
cota $K+K'\le d+1$ para dos rectas distintas, pues las largas que
no han crecido se identifican con rectas anteriores distintas.
Para las partes de tamaño dos basta que toda longitud sea menor que $d$.

Si una parte ha crecido a $K=q+2$, entonces $R\ge2$ y $q\le R-1$
porque ya había una entrada de los $u$ centros en la primera opción.
Con una segunda entrada se tiene $K+K'\le R+4\le s+1$.
Una parte por $p$ mide a lo sumo $d_p+1\le s-2R+1$. Una recta sin
centros mide a lo sumo $R_0+2\le s-2R+2$. Con cualquiera de ellas
la suma es a lo sumo $s+3-R\le s+1$. Con el grupo de $g$ ordinarios
la cota es inmediata. Ninguna longitud alcanza $d$, pues ya había una
parte larga de los $u$ centros, de tamaño a lo sumo $R+2<s$, y las
demás rectas originales no podían contener todos los ordinarios.

Llamamos visibles a las filas iniciales en $X,Y$. Para el coste de
[Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), §3, cada entrada
$q$ aporta a lo sumo $3q$, tanto si es visible y cuesta a lo sumo
$2(q+2)-3$ como si pasa al ancho libre por el doble de su exceso
sobre dos. Las partes largas por $p$ cuestan a lo sumo $2d_p$.
Con las rectas sin centros el coste total queda acotado por
$$
                   2d_p+3R+2R_0\le2s-R<2s.
$$
Por tanto se usan los argumentos numéricos de CR, §3, con parámetro
auxiliar cero, sin trasladar ninguna parte entre las dos filas visibles.
En particular, las partes largas no visibles cuentan como conos libres.
Las dos proyecciones admiten los órdenes visibles que da esa construcción.
Se dilata por $b$.

En cada refinamiento se subdivide siguiendo el orden ya fijado.
En las demás transiciones, si las partes de llegada miden a lo sumo
$h$, el peso de salida es al menos $b(h-1)$. Para un corte exterior
en $j$ puntos antes de la transición, el último corte de llegada no
mayor que $j$, admitiendo cero, queda a distancia a lo sumo $h-1$.
El aumento en la parte inicial por el peso de salida permite por tanto
la inclusión, como en [Formas de cuatro](FORMAS_DE_CUATRO.md), §4.
Esto vale en cualquier orden de la fila de llegada. Las inclusiones
y la cuenta de la serie de CR, §3, completan la prueba. $\square$

## 4. Control del reparto

El [programa](control_exceso_de_parejas.py) prueba todas las listas
ordenadas de suma entre uno y $\lfloor s/2\rfloor$ para $6\le s\le34$.
Para $1\le u\le7$ recorre los enteros $B>u\lfloor s/2\rfloor$ tales
que $us-2B+R\ge\max(0,u(s\bmod2)-o)$. Esta cota se deduce del
número de unos originales. Para $u=1$ descarta $L+i>B$ como en (3)
y para $u>1$ solo toma las ramas de los casos 2 a 4.

Hay 7909 pares de tamaño exterior y lista, y 331 999 repartos.
Se verifican las sumas, la conservación de $B$ y de la lista, y las
subdivisiones de las filas por sus cortes. Para comprobarlas se elige
un orden inicial conveniente. La prueba a mano usa que un orden
cualquiera de la fila anterior admite el refinamiento prescrito.
El control no comprueba geometrías ni es parte de la prueba.
El [registro](exceso_de_parejas.log) se reproduce con Python 3
y las aserciones activas.
