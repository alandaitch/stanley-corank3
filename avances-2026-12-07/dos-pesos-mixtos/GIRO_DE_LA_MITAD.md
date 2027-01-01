# Giro de las capas superiores y dos proyecciones iguales

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Propagación

Use las hipótesis de [Dos mitades de rayos](DOS_MITADES_DE_RAYOS.md), §1.
Un núcleo de masa $qD$ admite un certificado puro con proyección en
$P(q,D)$, la escalera de $q$ partes iguales a $D$. Se le agregan
$q\ge2$ puntos de peso $C$ en una recta disjunta del núcleo.
Cada uno agrupa el núcleo en $q$ rayos de masa $D$.
Los pesos son enteros positivos. La geometría de rango tres está dada.

Usamos coordenadas positivas, sumando uno a cada exponente.
Así $P(q,D)$ es la unión de los rectángulos de lados $(iD,(q-i)D)$,
$1\le i<q$. Suponga que la proyección del núcleo en $xy$ cabe en
$P(q,D)$ y que la tercera coordenada $z$ no supera $L$.
El núcleo puede ser colineal, con certificado vacío y $L=0$.

**Teorema candidato GMIX1.** Escriba $S=D+C$, suponga $D\ge C$ y elija
un entero $p$ con $\lceil q/2\rceil\le p\le q-1$ y $pC\le S$.
Ponga $u=q-p$. Suponga además uno de estos dos permisos.

1. $L+uC\le D$.
2. $q\ge4$, $D\le uC$ y $L+uC\le S$.

Entonces el dual de la expansión de la unión tiene un certificado puro
con ambas proyecciones $xy,yz$ contenidas en $P(q,S)$.

En particular, dos rayos de $q$ puntos cada uno, disjuntos,
con pesos respectivos $D\ge C$ constantes en cada rayo, admiten
estas dos proyecciones si $D\ge(\lceil q/2\rceil-1)C$.
Tome $p=\lceil q/2\rceil$. Para $q\le3$ se aplica el primer permiso
y para $q\ge4$ alguno de los dos, pues $u\le p$.

## 2. Demostración

Aplique DMREX1. En sus listas de longitudes $\lfloor q/2\rfloor$
y $\lceil q/2\rceil$ no se necesita el ajuste del último índice,
pues $D\ge(p-1)C$.
En las alturas $(q-t-1)C< z\le(q-t)C$ se encuentra la fila de índice
$t$, para $0\le t<q$. Encima de ellas está el núcleo desplazado
en $qC$ hacia arriba. El ideal tiene proyección en $P(q,S)$ en $xy$.
Solo necesitamos describir sus filas $0\le t\le u$.
Para ellas $t+j\le q$ en ambas listas de DMREX1.
Las esquinas de la fila son
$$
   (jD,(q-j)D+tC),\quad 1\le j\le\lfloor q/2\rfloor,
$$
y las reflejadas
$$
   ((q-j)D+tC,jD),\quad 1\le j\le\lceil q/2\rceil .
$$
En $t=0$ las dos centrales son una sola.
Todas las esquinas tienen suma $qD+tC$.

Deje fijo $z\le pC$. En todo el resto haga el giro
$$
                   (x,y,z)\longmapsto(x,z-pC,y+pC).                 \tag{1}
$$
Es una permutación de las dos últimas coordenadas en el sistema local
de la región superior. Conserva el grado y el cierre por divisores
dentro de esa región. Los maximales superiores conservan su grado
$qS-3$. Los de la parte inferior considerada por separado también tienen
ese grado. En efecto, los que tienen $z<pC$ ya eran maximales antes.
Los de $z=pC$ son las esquinas de la fila $t=u$, todas con suma
de coordenadas $qD+uC+pC=qS$.

Para el cierre en la juntura basta que cada proyección girada en $xy$
quepa en la fila $t=u$. Esta fila contiene el rectángulo
$$
                   ((q-1)D+uC,D)
$$
y, para $q\ge4$, también
$$
                   ((q-2)D+uC,2D).
$$
Las filas giradas $t<u$ satisfacen
$x\le(q-1)D+tC$, $y\le(u-t)C$ y $z\le(q-1)D+(t+p)C$, con $t+p\le q-1$.
El núcleo girado tiene primera a lo sumo $(q-1)D$ y segunda a lo sumo
$L+uC$. Con el primer permiso basta el primer rectángulo.
Con el segundo permiso, las filas giradas de $t\ge1$ caben en el primero
porque $(u-1)C\le D$. La fila cero y el núcleo caben en el segundo
porque $uC\ge D$ y $L+uC\le S\le2D$.
Esto establece el cierre. La biyección conserva la serie, y por lo anterior
el nuevo ideal es puro.

En la parte inferior tenemos $z\le pC\le S$ e $y\le(q-1)S$, lo que da
la segunda proyección. En la parte superior girada $y\le L+uC\le S$.
Allí $x,z\le(q-1)S$, pues en cada fila $t<u$ ambas coordenadas
están acotadas por $(q-1)D+(t+p)C$, y en el núcleo por
$(q-1)D+pC$. Esto prueba las dos inclusiones. $\square$

El giro usa la libertad de cambiar el interior de la proyección del núcleo.
En [Corona de rectángulos](CORONA_DE_RECTANGULOS.md), OCREX2 garantiza
una teselación monótona del incremento para
$D\ge(\lfloor q/2\rfloor-1)C$.
Aquí el requisito $pC\le S$ es igual de fuerte en orden par para el menor
$p$ y más restrictivo en orden impar. Además se limita la altura del núcleo.
A cambio se controlan dos proyecciones simultáneas. No se infiere
una mejora del umbral de las teselaciones.

## 3. Un rayo de pesos libres y el cruce

En un plano proyectivo de orden $q$ tome $m+1$ rectas por un punto $o$,
$2\le m\le q$. Llame rayo a los $q$ puntos de una de ellas distintos de $o$.
En los primeros $m$ rayos cada punto del rayo $i$ pesa $b_i$.
En el rayo restante $A$ use pesos $a_h$ propios de cada punto $h$.
Todos estos pesos son enteros positivos y en $o$ se permite
un peso entero $c\ge0$, donde cero indica supresión.
Escriba $S=\sum_i b_i$. Llamamos base a los primeros $m$ rayos sin $o$.
Bastan también $q^2$ transversales con un punto de cada rayo
que cubran cada pareja de puntos de rayos distintos exactamente una vez.

**Corolario candidato GMIX2.**
Suponga que la base admite un certificado puro con proyecciones
$xy,yz$ contenidas en $P(q,S)$.
Si $c>0$, pida además un orden de los $b_i$ con sumas parciales
$B_k=\sum_{i\le k}b_i$ tal que
$$
       \max_{h\in A}a_h\ \ge       \max_{1\le j<q}\left(\min_{k:\ qB_k\ge jS}qB_k-jS\right).   \tag{2}
$$
Entonces el dual de la expansión de toda la geometría tiene un
certificado de Stanley.

**Prueba.** Elija un punto $h_0$ de peso máximo en $A$ y un punto
$v\ne h_0$ del mismo rayo. Use [Marcas](../../continuacion-ponderada/raiz/MARCAS.md),
(2), en $v$. Tome en la contracción primero la clase de masa
$G=c+\sum_{h\ne v} a_h$ y a continuación las $q$ clases de masa $S$.
El tablero tiene una franja izquierda de anchura $G$ y altura $qS$,
seguida de una copia de $P(q,S)$ desplazada $G$ a la derecha.
Las marcas de la parte derecha en coordenadas locales son las
proyecciones en $xy$ de los maximales de la base y todas las esquinas
de $P(q,S)$.

Escriba $[r]=1+t+\cdots+t^{r-1}$ y $[0]=0$.
Llame $E(b_1,\ldots,b_m)$ a la serie invertida de rango dos de una recta
con estos pesos. Si su masa es $S$, al agregar un punto de peso $w$
la serie aumenta en $[w][S]$, por la primera franja de la escalera
que empieza por $w$. Aplique Marcas en $v$ a la restricción
a la base y $v$ solamente. En ella las rectas que evitan $v$ son
$q(q-1)$ transversales de la base y los $m$ rayos.
Por el recíproco de Marcas, el polinomio de edades local de la parte
derecha es
$$
 q(q-1)E(b_1,\ldots,b_m)+\sum_{i=1}^{m} E(\underbrace{b_i,\ldots,b_i}_{q}).
$$
En la geometría completa, por cada $h\ne v$ hay $q$ transversales de las
anteriores que reciben el nuevo punto $h$. Cada rayo de la base recibe $o$
si $c>0$. Por tanto el incremento de edades que falta es
$$
                    q[S]\sum_{h\ne v}[a_h]+[c]\sum_i[q b_i].       \tag{3}
$$

Al principio de la franja izquierda, si $c>0$, tome una subcolumna
de ancho $c$ dividida de abajo arriba en alturas $q b_i$, en el orden
de (2). A continuación tome subcolumnas de anchos $a_h$ para los
$h\ne v$, empezando por $h_0$. En cada una trace $q$ bloques de altura $S$.
Marque los extremos superiores derechos de todos los bloques.
Las edades locales de los bloques dan (3) y el tablero tiene marcadas
todas sus esquinas, pues en particular está marcada $(G,qS)$.

Para el contacto de dos subcolumnas consecutivas basta que cada marca
de la siguiente a altura $y$, de abscisa local $x$, tenga $x$ al menos
igual a la distancia desde $y$ hasta el primer corte de la anterior que
alcance $y$. En efecto, desde cualquier altura $w\le y$ de la última
columna de la anterior cuesta $x+y-w$ llegar a esa marca, y el primer
corte que alcanza $w$ no es mayor que el que alcanza $y$.
La misma comparación sirve al pegar la parte derecha.
Se pega de derecha a izquierda, con lo que basta el contacto inmediato
porque las edades de la pieza ya pegada conservan sus valores locales.

El primer contacto desde la subcolumna de $c$ está dado por (2),
incluido el corte final de desfase cero. Los demás entre subcolumnas
tienen cortes idénticos. Para pasar a la parte derecha hay que verificar,
para cada marca local $(x,y)$, la desigualdad
$$
                          x\ge(-y)\bmod S .
$$
Es inmediata en las esquinas. En las proyecciones de los maximales
se tiene $x+y+z=qS$ y $y+((-y)\bmod S)+z\le qS$ por la proyección en $yz$.
Así se conservan las edades, y Marcas da la afirmación. $\square$

## 4. Ejemplo

Tome $q=5$ y pesos de la base $26,10,1$.
Empiece por $26$ e inserte el rayo de peso uno mediante DMREX1.
Queda $D=27$ y altura $L\le5$.
Agregue $C=10$ mediante GMIX1 con $p=3,u=2$.
Se cumple $5+20\le27$ y quedan las dos proyecciones en $P(5,37)$.
En el orden indicado de los pesos de la base los cortes $qB_k$
son $130,180,185$. Los desfases de los cuatro cortes internos son
$93,56,19,32$. Por tanto basta que un punto de $A$ pese al menos $93$.
Por ejemplo, sirven los pesos $100,16,17,18,19$ y todo $c\ge0$.

## 5. Controles

El [programa](giro_de_la_mitad.py) construye los maximales de las
filas sin ajuste de DMREX1 y comprueba la juntura antes y después
del giro. Comprueba ambas proyecciones y, por barrido de las cajas,
el numerador de la serie de tres variables, comparándolo con el de las
rectas. En la aplicación añade las marcas de la franja izquierda y
la pila del punto contraído y vuelve a verificar el numerador.

El [registro](giro_de_la_mitad.log) cubre 1202 giros para $2\le q\le13$,
con 1112 casos del primer permiso y 90 del segundo. En 457 había
un núcleo no vacío. Se cuentan 156 262 maximales tras los giros.
Hubo 648 aplicaciones con un rayo adicional de pesos individuales,
la mitad con cruce presente, y ocho comprobaciones más del ejemplo
del §4, incluidas cuatro en el umbral $93$.
Las pruebas numéricas usan las cantidades formales de rectas,
sin exigir existencia de un plano para cada orden ensayado.
No intervienen en las demostraciones.

~~~sh
python3 -B giro_de_la_mitad.py | diff - giro_de_la_mitad.log
~~~
