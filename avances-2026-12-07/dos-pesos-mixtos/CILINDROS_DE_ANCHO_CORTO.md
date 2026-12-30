# Cilindros de ancho corto

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Escribimos $[t]=1+z+\cdots+z^{t-1}$, $R_t=[4][t]$.
Se marcan celdas en tableros y se miden las edades por la menor
distancia a una marca en pasos arriba o a la derecha.
Para $q$ el histograma de edades, sea $|q|$ la suma de coeficientes.
Usamos
$$
 E_{a,B}=\{q\in\mathbb R^{B+1}: q_j=(j+1)q_0 \text{ para }0\le j<a\}.
$$
Incluimos estos espacios por ceros cuando crece la edad máxima.
La separación $a$ significa que los triángulos de predecesoras a
distancia menor que $a$ de las marcas son internos y disjuntos.
Para edad máxima $B$ equivale a $q\in E_{a,B}$.

**Lema candidato CACR1.**
Sean $b_1,\dots,b_e$ pesos exteriores positivos, $b=\max b_i\ge7$,
$K=\sum b_i\ge21$, $a=\min(4,\min b_i)$ y $B=b+2$.
Supongamos que se puede elegir una parte $I$ de al menos tres
índices con pesos al menos cuatro y suma $4M$ múltiplo de cuatro.
Sea $l$ el menor de los pesos elegidos.
Pedimos una de las condiciones siguientes sobre la elección.

1. Contiene un múltiplo de cuatro.
2. Contiene un par $y\equiv2\bmod4$ con $2y<4M$.
3. Se tiene $l$ impar, $M>l$ y hay un peso elegido mayor que $l$.

En particular se admite cualquier elección de pesos todos pares.
Si ninguno de ellos es múltiplo de cuatro basta usar el menor en 2.

En el orden con los elegidos a la derecha, sea $w$ un funcional
real como en [Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX, §2, con $c=4$. Es decir, $w(\sum_i R_{b_i})=0$ y $w$ es no
positivo en los cambios de una pila de capas ordinarias de altura
cuatro, con separación $a$, edad máxima a lo sumo $B$ y más de
$B$ capas ordinarias intactas en ambos extremos.
Entonces
$$
                w|_{E_{4,6}}=0,\qquad w(R_{b_i})=0\quad(1\le i\le e).
$$

**Lema candidato CACR2.**
Sea $b\ge7$ y $M\ge\max(3,\lfloor b/4\rfloor+1)$.
Un bloque es un rectángulo de ancho $4M$, con separación cuatro,
edad máxima a lo sumo $b+2$ y edad a lo sumo tres en la fila
superior. Si un funcional $w$ es no positivo en los histogramas
de los bloques y $w(R_4)=w(R_b)=0$, entonces $w|_{E_{4,b+2}}=0$.

**Teorema candidato CACR3.**
Sea $N$ un matroide de rango tres sin lazos, con una recta $A$
en su simplificación. Los puntos tienen por pesos las
multiplicidades. Si todos los puntos exteriores a $A$ tienen
peso al menos cuatro y hay suficientes puntos de peso cuatro en
$A$, el vector $h$ de independientes de $N^*$ es una O-sucesión
pura. La cantidad suficiente solo depende de la masa exterior $K$.

Usaremos [Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
PLAR, §2. En particular, en ancho $4M$ para los bloques de CACR2
o con otra cota $d+2$ en lugar de $b+2$, si $W_t=w(R_t)$,
$W_d=0$ y $M\ge\lfloor d/4\rfloor+1$, se tiene
$$
                   W_{4j}=j W_4\quad (4\le4j\le d).                \tag{1}
$$

## 2. Operaciones de ancho doce

En ancho doce representamos un bloque por las máscaras
hexadecimales de las marcas de sus filas de abajo arriba.
El bit de valor uno es el extremo izquierdo. Toda lista de
la tabla se precede de
~~~
0 0 0 888 0 0 0
~~~
y se sigue de
~~~
0 0 0 888
~~~
La última parte es una banda ordinaria de altura cuatro.
Decimos ordinaria en este ancho a la banda con las tres marcas
a abscisas $4,8,12$ en su fila superior, numerando desde uno.
La altura $H$ es múltiplo de cuatro en todas las filas de la tabla.

~~~
A  208 0 820 0 0 0 208 0 820
B  208 0 820 0 80 0 208 0 820 0 80 0 208 0 820 0 80 0 208 0 820
C  408 40 0 800 80 8 0 100 810 0 0 80 408 0 0 810 80 0 0 408 40 0 800 0 8 0 820 0 80 0 208 0 820
D  408 40 0 800 0 8 0 220 0 800 0 8 0 820 0 80 0 808 0 20 0 400 0 8 840
E  408 40 0 800 0 88 0 200 0 808 0 20 0 400 0 8 840
F  880 8 0 0 400 10 0 840 0
G  208 0 0 820 0
H  880 8 0 0 800 10 0 40 800
I  100 8 0 800 10 0 0 200 0 0 8 800 0 0 20 800 0
J  408 0 0 40 0 800 0 0 0 408 0 0 40 0 800 0 8
L  408 0 0 0 208 0 820 0 0 0 408 0 0 0 208 0 820
P  8 0 200 0 0 0 880 0 0 0 200 0 20 0 0 0 800
Q  40 0 0 400 10 0 800 0 0 80 0 8 0 800 0 40 0
S  8 0 400 40 0 800 80 8 0 0 80 408 0 0 40 0 800
T  20 0 800 0 20 0 0 0 408 0 0 800 0 10 0 0 400
~~~

Por recurrencia con las edades de arriba y de la derecha se
verifican separación cuatro, fila superior ordinaria y fila
inferior de edades $6,5,4,3$ repetidas tres veces.
Si se completa un ancho múltiplo de cuatro a su izquierda con
cuadrados ordinarios, no hay acortamientos. En efecto, desde el
borde izquierdo exterior del bloque se requieren al menos cuatro
pasos horizontales para usar sus marcas.

Escribamos $\Delta=q-(3H/4)R_4$.
Para A a E la edad máxima es seis y las coordenadas
$\Delta_0,\Delta_4,\Delta_5$ son respectivamente
$$
 (-1,1,6),\quad (1,-1,-6),\quad (0,0,2),\quad
 (-2,2,10),\quad (-1,2,4).
$$
Sea $w$ no positivo en los bloques de ancho $4M\ge12$ y edad
máxima seis, con $w(R_4)=0$.
El funcional es no positivo en esos cinco vectores de suma cero.
Los dos primeros son opuestos y el cuarto más dos veces el segundo
es el opuesto del tercero. Por tanto se anula en los cuatro.
El último fija el signo del único parámetro libre. En efecto,
las tres coordenadas elegidas determinan un vector de $E_{4,6}$
de suma cero. La forma siguiente se anula en los cuatro primeros
cambios y en $R_4$, y vale $-1$ en el quinto.
Resulta
$$
     w(q)=\lambda V(q)\quad(q\in E_{4,6}),\qquad
     V(q)=|q|/4-q_0-q_4,\qquad \lambda\ge0 .                        \tag{2}
$$

Para el retículo observamos que F, A, G, H tienen edad máxima
a lo sumo siete y dan en coordenadas
$\Delta_0,\Delta_4,\Delta_5,\Delta_6$ las filas de
$$
 \begin{pmatrix}
 -2&2&4&7\\
 -1&1&6&3\\
 -2&1&5&7\\
 -2&1&4&7
 \end{pmatrix}.
$$
Su determinante es uno. Por tanto generan como grupo todo
el retículo de suma cero con separación cuatro hasta siete.

## 3. Un período abreviado

Trabajemos en los bloques de ancho $4M$ y cota $d+2$, con
$d$ el mayor peso elegido en CACR1.
Supongamos que el funcional es no positivo en ellos y que
$W_t=0$ para todo peso elegido $t$. Como hay al menos dos
pesos más de valor al menos cuatro, se aplica (1).
Probaremos $W_4=0$. El caso 1 ya lo da (1).

En el caso 2 pongamos $p=y$ y $n=2$.
En el caso 3 pongamos $p=l$ y $n=4$.
Así $4M>np$ y $4\mid np$.
En los intervalos de ancho cuatro usamos solo sus extremos
derechos. Leemos las filas hacia abajo desde tiempo cero.
Si no hay marca, la edad de borde es el mínimo de la de la fila
previa más uno y la de la derecha más cuatro, omitiendo el
término inexistente en el extremo derecho.
Las demás edades del intervalo suman uno por cada paso a la izquierda.

En el último intervalo usamos un período de longitud $np-4$
con marca en cero y los siguientes saltos cíclicos.
$$
\begin{array}{c|l}
p\bmod4 & \text{saltos}\\ \hline
2 & p-2,\ p-2\\
1 & p-1,\ p-1,\ p-1,\ p-1\\
3 & p-3,\ p+1,\ p+1,\ p-3
\end{array}
$$
Son múltiplos de cuatro entre cuatro y $d$.
En el intervalo inmediato a la izquierda usamos la lista de
edades de borde
$$
                  (4,\dots,p-1),\quad
                  (0,\dots,p-1) \text{ repetida }n-1\text{ veces}.
$$
Solo se marcan los ceros. La primera edad cuatro viene de
la derecha. En las otras marcas de la derecha esta lista
toma valores entre cero y cuatro, pues las sumas parciales de
las diferencias entre $p$ y los saltos están entre cero y cuatro.
Así los reinicios de la derecha no acortan la lista.

En cada intervalo siguiente a la izquierda se retrasa la lista
anterior $p-4$ lugares cíclicos. El nuevo comienzo usa un cero
de la derecha. En el comienzo anterior la nueva lista tiene valor
cuatro y en los ceros anteriores posteriores al primero también
vale cuatro. En el primer cero anterior está el nuevo comienzo.
La recurrencia queda verificada. En cada intervalo los saltos
entre ceros son al menos cuatro y la edad de borde no llega a $d$.

Se puede entrar y salir del período como en PLAR, §2, pues $d>4$.
El valor por período es no positivo. Con (1) resulta
$$
  0\ge\frac{np-4}{4}W_4 +(M-1)(nW_p-W_4)
               =\left(\frac{np}{4}-M\right)W_4 .
$$
Como $W_4\le0$, se concluye $W_4=0$.

## 4. El precio por celda y los cilindros

Probamos CACR1. Usamos la regla de inserción de RMEX, §2.
Basta para ella el relleno de
[Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), TOCX, §2,
válido en todo ancho desde $a$ para alturas suficientemente
grandes con edades hasta $2a-1\le B$.
En efecto la corrección superior a una altura múltiplo de cuatro
cuesta una cantidad acotada. Al insertar una franja de altura
creciente en pilas ordinarias solo cambian alturas en una
distancia acotada de los contactos. Se conservan los triángulos
iniciales y las edades no aumentan. Al dividir por la cantidad
de copias internas, quedan las desigualdades para los períodos.

Definamos $\mu$ como el máximo de $w(R_t)/(4t)$ sobre los
pesos exteriores de toda la lista. Es no negativo, pues su
promedio ponderado por los pesos es cero.
En el ancho derecho $4M$ podemos reemplazar toda la contribución
de los elegidos por bandas ordinarias de uno cualquiera de los
pesos $t$ de la lista. Cada banda da $MR_t$ con sus $M$
intervalos de ancho cuatro y altura $t$, aun para $t<4$.
Los cortes están alineados, la separación es al menos $a$ y
desde la izquierda no hay acortamientos por la distancia
horizontal de cuatro hasta la primera marca. El resto de la
pila queda ordinario. El mismo argumento vale para copias
apiladas de un bloque de ancho $4M$ como en el §3.
La regla de inserción da, para cada elección de $t$ y cada bloque $Q$,
$$
 \frac{w(R_t)}{4t},\quad \frac{w(Q)}{|Q|}
     \quad\le\quad \frac{\sum_{i\in I} w(R_{b_i})}{4\sum_{i\in I} b_i}
     \quad\le\quad\mu .
$$
Así todos los elegidos tienen precio por celda $\mu$.
Al funcional $q\mapsto w(q)-\mu|q|$ le aplicamos el §3 y
después (2). Por tanto
$$
                w(q)=\mu|q|+\lambda V(q)\qquad(q\in E_{4,6})
$$
con $\lambda\ge0$.

Para obtener simultáneamente $\mu=\lambda=0$ damos cuatro
cilindros. Un cilindro de ancho $U$ y período vertical $h$ se
describe por columnas de derecha a izquierda. Cada entrada es
la lista de residuos de las filas marcadas de esa columna,
leídos de abajo arriba desde cero. Un guion indica una lista
vacía. Agregamos siempre tres columnas vacías a la izquierda.

~~~
11 11  0,4 8 - - 4 10 - 3,8
21  9  0,4 - - 8 3 - 7 2 - - 1 5 - 0 4 - - 8,3
22 11  0,4 8 - - 4 10 - 3,8 - - - 10,3 7 - - 3 9 - 2,7
24 13  0,6 10 4 - 9 0 4 8 12 3 7 11 2 6 10 - 1,5 9 - - 0,4,8
~~~

Las primeras dos columnas de la tabla son $U,h$.
Elegimos la línea con $U\equiv K\bmod4$, de modo que $U\le K$.
Se coloca en el extremo derecho. La cuenta por período por
distancias directas en el cilindro da, en el mismo orden,
$$
\begin{array}{c|rrrrrrr|r}
U & q_0&q_1&q_2&q_3&q_4&q_5&q_6&4V\\\hline
11&7&14&21&28&23&18&10&1\\
21&12&24&36&48&35&24&10&1\\
22&14&28&42&56&46&36&20&2\\
24&21&42&63&84&56&34&12&4
\end{array}
$$

Para la versión finita anteponemos tres filas vacías abajo a
$n$ períodos y agregamos cuatro filas arriba. En la última fila
marcamos las abscisas $U,U-4,\dots$ hasta la última que sea
al menos cuatro. Así hay separación cuatro y la edad máxima
es a lo sumo nueve. Estas comprobaciones para $n=4$ bastan
para todo $n\ge4$. Al aumentar $n$ solo se repite una zona
periódica. En detalle, hasta seis filas antes del corte de
arriba se tienen las distancias del cilindro salvo en las tres
filas iniciales añadidas. Ninguna marca de encima puede acortar
esas distancias. Las últimas seis filas del cilindro y las
agregadas arriba son idénticas en coordenadas relativas al corte.
Las tres inferiores usan la misma zona cercana de altura nueve.

Tomamos $n$ creciente con $nh+7$ múltiplo de cuatro, posible
por la imparidad de $h$. A la izquierda en el ancho restante
se colocan cuadrados ordinarios de lado cuatro. El cruce
horizontal requiere al menos cuatro pasos por las tres columnas
vacías. Así la valoración de la franja por período en el límite es
$$
                        \mu Kh+\lambda V(q).
$$
Es no positiva por inserción y $V(q)>0$, luego ambos parámetros
son cero. Todos los $w(R_{b_i})$ son no positivos y suman cero.
Esto prueba CACR1. $\square$

## 5. De la edad seis a las edades arbitrarias

Probamos CACR2. El §2 da (2). En $E_{4,t+2}$ podemos por
tanto escribir $w$ como forma en las coordenadas
$$
                     V(q), q_7,\ldots,q_{t+2}.
$$
En efecto las demás coordenadas se anulan en la diferencia
del funcional con $\lambda V$ restringida a $E_{4,6}$.
Para $b=7$ tomamos $t=7$. Para $b\ge8$ tomamos $t=8$, con
$W_8=0$ por (1).

En la tabla del §2 los bloques E, I, J, L usados en $t=7$ y
E, P, Q, S, T usados en $t=8$ tienen edades a lo sumo $t+2$.
Las filas de coordenadas indicadas son respectivamente
$$
 U_7=\begin{pmatrix}
 -1&0&0&0\\
 10&24&8&0\\
 13&24&13&0\\
 6&8&6&4
 \end{pmatrix},\qquad
 U_8=\begin{pmatrix}
 -1&0&0&0&0\\
 23&28&23&18&9\\
 15&27&13&7&0\\
 10&17&9&1&1\\
 15&26&18&5&1
 \end{pmatrix}.
$$
Sus determinantes son $-480$ y $5119$. Se tiene
$$
\begin{aligned}
 (2,1,4,30)U_7 &=120(2,3,2,1),\\
 (180,539,20,236,32)U_8 &=5119(3,4,3,2,1).
\end{aligned}
$$
Los vectores de la derecha son múltiplos de las coordenadas de
$R_7$ y $R_8$. Cada fila tiene valor no positivo al completar
el ancho con cuadrados de valor cero. Así todas las filas
valen cero, y por los determinantes se anula $w$ en $E_{4,t+2}$.

Cuando $b>8$ aplicamos el descenso de PLAR, §6, con $a=4$
y $t_0=8$. Solo hay que precisar el relleno para cada edad
$s$ requerida, con $s\ge12$. Recordemos la cuenta.
Si $t$ es múltiplo de cuatro y ya se anula $w$ hasta $J_0=t+2$,
tomamos $J=\min(t+4,b)+2$. Representamos $w$ por coeficientes
$w_j$ con $w_j=0$ en $0\le j\le J_0$, usando los empates.
Para $F(x)=\sum_{j=0}^{x-2}(x-1-j)w_j$ se cumple
$$
       F(s+2)=W_{s-2}\le0 \quad(J_0<s\le J),\qquad F(J+2)=0 ,
$$
por las bandas ordinarias, (1) y $W_b=0$.

Para $J_0+2\le s\le J$ usamos en las últimas doce columnas
las marcas de PLAR, §6, numerando desde uno y con $H=s+2$.
Son $(4,5),(8,5),(12,4),(12,H)$ y las de una banda ordinaria
de altura cinco encima de $H$. En las siete primeras columnas
entre las filas seis y $H$ usamos solo dos marcas, $(6,11)$
y $(7,H)$. El rectángulo de este relleno tiene tamaño
$7$ por $s-3$. Las dos marcas están separadas porque
$1+H-11=s-8\ge4$. En el cuadrado inicial de lado seis las
edades son a lo sumo diez. En el resto son a lo sumo $s-4$
por la esquina superior derecha. Ambas cotas son a lo sumo $J_0$.
Si quedan intervalos a la izquierda se rellenan con alturas
cuatro y cinco, pues $H+5\ge19$.

Como en PLAR, fuera de los rellenos y las bandas bajas queda
el rectángulo de abscisas $8,\ldots,12$ y ordenadas $5,\ldots,H$
con la celda inferior izquierda recortada. Se usa $(12,H)$
en lo restante pues las marcas auxiliares laterales quedan a la
izquierda y las de arriba no reducen la suma de coordenadas.
La edad máxima es $s$. Por (5) de PLAR el valor es
$$
            2F(s+2)-F(s+1)-F(5)-F(s-2)\le0 .
$$
Los dos últimos términos son cero. Descendiendo desde $s=J$
se deduce $F(s+1)=0$ en todos esos pasos.
Por diferencias se anula $w$ hasta $J$. Esto prueba CACR2.
$\square$

## 6. Elección de los pesos y aplicación

Probamos CACR3. Usamos los casos de hasta cinco exteriores de
[Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
y el caso $b\le6$ de TOCX1. En adelante $e\ge6$, $b\ge7$
y $a=4$. En particular $K\ge b+20$.

### Elección para CACR1

Si todos los pesos son iguales salvo a lo sumo uno basta
[Un peso exterior distinto](UN_PESO_EXTERIOR_DISTINTO.md), UPED1.
En los demás casos haremos una elección de CACR1.
Usamos dos observaciones.

* Una elección de suma múltiplo de cuatro que contenga al menos
  dos pares y un tercer índice cumple 1 o 2, usando el menor par.
* Cuatro impares no todos iguales cuya suma es múltiplo de cuatro
  cumplen 3, pues su media es estrictamente mayor que el mínimo.

Si hay al menos tres múltiplos de cuatro tomamos tres de ellos.
Si hay uno o dos, los tomamos junto con una parte de los
no múltiplos cuya suma sea divisible por cuatro. En efecto,
entre cuatro no múltiplos hay una parte no vacía con esa propiedad,
por dos sumas parciales congruentes contando la inicial cero.
Tal parte tiene al menos dos elementos.

Quedan solo pares de residuo dos e impares.

* Si hay al menos cuatro pares, tomamos cuatro.
* Si hay tres pares, los tomamos junto con dos impares del mismo
  residuo, que existen pues hay al menos tres impares.
* Si hay dos pares, los tomamos con dos impares de residuos
  opuestos si existen, y con cuatro impares en otro caso.
* Si hay un par y hay impares de ambos residuos, lo tomamos
  junto con tres impares de un mismo residuo y uno del opuesto.
  La suma es múltiplo de cuatro. Si el mínimo es impar se cumple
  3 por haber cinco pesos. Si es par se cumple 2.
  Si hay un par y todos los impares tienen el mismo residuo,
  tomamos cuatro impares no todos iguales, por la exclusión
  inicial de UPED1.
* Si no hay pares y hay al menos dos impares de cada residuo
  tomamos dos de cada uno. De lo contrario tomamos cuatro
  no todos iguales del residuo mayoritario.

### Anulación global

En el orden de CACR1 sea $w$ como allí. Ya se anula en
$E_{4,6}$ y en cada producto de la lista, en particular $R_b$.
Pongamos $4M'$ igual al mayor múltiplo de cuatro a lo sumo
$K-4$. Así $4M'\ge K-7>b$ y $M'\ge3$.

Cualquier bloque de CACR2 en el ancho $4M'$ del extremo derecho
puede apilarse tantas veces como se quiera sumando sus cuentas.
En la izquierda queda un ancho de cuatro a siete.
Para ancho cuatro usamos cuadrados ordinarios. Para ancho $4+r$
con $1\le r\le3$ usamos rectángulos de alto $8-r$, marcando
$(4,4)$ y la esquina superior derecha en coordenadas desde uno,
por [Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB1.
Se repite hasta un múltiplo común de las alturas.
El relleno puede sufrir acortamientos, pero conserva la separación
cuatro y la cota seis, pues cualquier marca de la derecha dista
al menos cuatro pasos horizontales de su borde.
Por tanto su valor es cero. Por inserción el valor de cada
bloque de CACR2 es no positivo. Concluimos por ese lema que
$w|_{E_{4,B}}=0$.

### Cambios enteros

Como en RMEX, §7, esto da el cono real de todos los cambios
de suma cero en $E_{4,B}$. Verifiquemos el grupo para el ancho
disponible. Se pueden restar dos sustituciones de la misma pila
en el grupo generado.

En las últimas doce columnas comparamos cada bloque F, A, G, H
del §2 con cuadrados ordinarios de la misma altura total.
Ponemos una columna de ancho cuatro de cuadrados ordinarios
inmediatamente a su izquierda. En el ancho restante, al menos
cuatro, usamos el relleno de TOCX, §2, igual en ambas opciones.
Se puede prolongar la banda hacia arriba por cuadrados ordinarios
en las últimas dieciséis columnas hasta una altura común múltiplo
de cuatro suficientemente grande para ese relleno.
En ambos extremos de la banda ponemos más de $B$ capas
ordinarias de la lista exterior.

Solo cambia el histograma del bloque. En efecto, su fila superior
se protege por las tres filas inferiores vacías de la pieza de
encima. La fila inferior conserva las edades de la comparación.
La columna inmediata a la izquierda no cambia edades porque
desde su borde derecho subir cuesta a lo sumo tres y cruzar a
las marcas cambiadas cuesta al menos cuatro.
Por recurrencia de arriba abajo y de derecha a izquierda no
cambia nada más. Por el determinante del §2 obtenemos todo el
retículo hasta siete.

Para $8\le j\le B$ comparamos en las cuatro últimas columnas
una banda de altura $j-2$ con rectángulos de alturas cuatro y
cinco. Precisamente, a esa banda añadimos abajo una de altura
cuatro, y arriba tantas de alturas cuatro y cinco como haga
falta para una altura total múltiplo de cuatro suficientemente
grande. Cada banda lleva la marca en la esquina superior derecha.
La otra opción usa solo cuadrados de lado cuatro. Como antes
protegemos la izquierda por una columna ordinaria de ancho
cuatro y completamos el resto por el mismo relleno en ambas
opciones. El cambio vale uno en $j$ y cero por encima.
Esto completa el grupo por eliminación descendente.

El paso del cono real y el grupo al monoide es el de RMEX, §7.
Se pueden dejar tantas capas originales intactas en ambos
extremos como se quiera. Por TOCX3 basta una cantidad de centros
de peso cuatro que depende solo de $K$, como se quería. $\square$

## 7. Certificado y reproducción

El [control](control_cilindros_de_ancho_corto.py) lee directamente
las tablas de los §§2 y 4. La parte necesaria para la prueba
verifica los quince bloques de un total de 4 944 celdas, las
cuentas enteras y los tres determinantes, los cuatro cilindros
y sus cierres para cuatro períodos. La búsqueda de los bloques
usó retornos de filas como en TOCX, §3. Para los cilindros se
eligieron columnas en un período vertical minimizando
$q_0+q_4$. No hace falta reproducir las búsquedas.

Como controles auxiliares se prueban también los cierres con
cinco a nueve períodos, 87 ejemplos del §3 y 72 de los
recortes del §5. Se reproduce el
[registro](cilindros_de_ancho_corto.log) con Python 3.10 o
posterior y aserciones activas.

~~~sh
python3 -B control_cilindros_de_ancho_corto.py | diff - cilindros_de_ancho_corto.log
~~~
