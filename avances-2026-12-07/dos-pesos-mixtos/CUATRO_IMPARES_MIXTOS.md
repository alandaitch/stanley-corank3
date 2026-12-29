# Cuatro impares mixtos y tres caras del núcleo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano bajo las reducciones indicadas.**
Sea $N$ de rango tres, sin lazos. Los puntos de su simplificación tienen
pesos uno, dos y tres según sus multiplicidades. Sean $n$ los dobles, $t$
los triples, $U$ los puntos de peso impar. Usamos estas letras para las
cantidades. Suponemos $t=1$ o $2$, los puntos impares tienen rango tres
y toda recta deja al menos seis puntos fuera. Si $r$ es el rango del dual
y $h$ el vector de su complejo de independencia, supongamos
$h_{r-2}\ge h_{r-3}$. Basta cualquiera de estas condiciones para que $h$
sea una O-sucesión pura.

- $U=3$.
- $U=4$ y $n\ge7$.

La condición de las seis exteriores implica que el núcleo $Q$ de los
dobles tiene rango tres. Si se desea retirar las dos condiciones geométricas,
se usan [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
y [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md). Con esos
antecedentes la conclusión es asistida por cómputo. Con $U=4$ y $n\le6$
resuelve el [Corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md).
Si $U\le2$, se aplica directamente Peso común en el exterior.

Sea $w_L$ la masa de una recta. El presupuesto es
$$
                    \sum_L(w_L-4)_+\le 2n+U+2t-4 .                 \tag{1}
$$
Se obtiene por la primera diferencia de $h$ como en
[Conos en tres caras](CONOS_EN_TRES_CARAS.md), abreviado CC.
Si $U=3$, reduzca a uno el peso de cada triple por turno. En cada paso
hay al menos dos rectas por ese punto con algún doble. Cada una ahorra
al menos una unidad en (1). La desigualdad resultante es precisamente
la hipótesis de CC para tres centros. Se pueden usar sus pesos originales
por el §8 de CC.

## 2. Cuatro centros de peso impar

Suponga $U=4$. Llamamos centros a los impares. Le damos al centro $i$ peso
$w_i$. El tamaño de una recta es su número de dobles. Una privada
contiene un solo centro y su tamaño es positivo. $V_i$ es la lista de
tamaños de las privadas del centro $i$, de suma $f_i$.
Usamos [Cuatro unitarios sin terna](CUATRO_UNITARIOS_INSERTOS.md) y
[Cuatro unitarios con terna](CUATRO_UNITARIOS_TERNA.md), abreviados CI y CT.

Sin terna colineal entre los centros tenemos el tipo 0, con seis tamaños
compartidos
$$
      t_{12}=a,\quad t_{13}=b,\quad t_{23}=d,\quad
      t_{14}=e,\quad t_{24}=f,\quad t_{34}=c .
$$
Se permiten ceros. Con terna tenemos el tipo 1. Sus centros son $1,3,4$,
su tamaño es $b$ y los otros tamaños son $t_{12}=a,t_{23}=d,t_{24}=f$.
En cada caso $f_i$ se obtiene restando de $n$ los tamaños compartidos
incidentes en $i$ sin repeticiones de recta.

### Regla de reparto

Se permite redistribuir los tamaños compartidos entre parejas con los
mismos dos pesos sin orden. Se deja fijo el tamaño de la terna si existe.
Las privadas se redistribuyen entre centros de igual peso. Exigimos que
los $f_i$ sean no negativos y que las sumas de las listas coincidan con
ellos. Pedimos $d\ge f$ y, en el tipo 0, $b\ge e$. La lista $V_4$ debe
obtenerse subdividiendo las partes de $V_3$ y $d-f$ y además $b-e$ en
el tipo 0. El orden de las partes se elige después. Se omiten tamaños cero.

Usamos las tres primeras caras de CI, §3, o CT, §2. Sus tamaños compartidos
son $a,b,d$. En el tipo 0 se agregan $e,f,c$ a las privadas de las caras
$1,2,3$ respectivamente si son positivos. En el tipo 1 solo se agrega $f$
a la segunda si es positivo. Las privadas de la cuarta de tamaño al menos
tres pasan a libres, además de las libres originales.
Escribimos $B$ para el coste de CC, (2). Se calcula dando a los tres
centros peso uno, a los dobles peso dos y omitiendo el cuarto centro en
el lado izquierdo de (1) tras el reparto. Una cara es activa cuando tiene
alguna privada de tamaño al menos tres después de los agregados.

Basta alguna de las condiciones siguientes para construir el núcleo y
las caras sin cambiar los extremos de la cara 3.

1. $B\le2n-3$.
2. $B\le2n-1$ y $\max(a,b,d)\ge3$.
3. $B\le2n-1$ y la cara 3 es inactiva.

Las dos primeras son CI, §6. La tercera se sigue de CC, §§5 y 6, donde
solo se trasladan bloques de caras activas. Se usan las condiciones de
capacidad y coste y la intersección de dos rectas largas, que conservamos
pues la lista de tamaños de al menos tres del núcleo no ha cambiado.
La comprobación de suficiencia es también la de
[Cuatro unitarios por perfiles](CUATRO_PERFILES.md), §3.

### Verificación del pegado y de la serie

Dilate núcleo y caras por dos y pegue los tres primeros centros con sus
pesos originales por CC, §8. Sea $I$ el ideal resultante. Por el argumento
de CI, §3, su proyección en los dos primeros ejes tiene composición
$$
              2b+w_1,\quad (2k),\quad 2d+w_2 .
$$
Los tamaños $k$ son los de $V_3$ y, en el tipo 0, también $c$ si es positivo.
Los extremos incorporan las longitudes completas $w_1,w_2$ de los intervalos
de umbral del pegado. En efecto la sección de tercer exponente cero es
la cara 3 trasladada en las otras coordenadas en $w_1,w_2$, con dos franjas
de las aristas y la caja del origen.

La nueva escalera $E$ en esos ejes tiene masa $2n+w_1+w_2+w_3$.
En el tipo 0 sustituya los extremos por $2e+w_1,2f+w_2$ y las partes
duplicadas asignadas a las diferencias. Subdivida los demás bloques según
la regla, salvo $2c$, que pasa a $2c+w_3$ o se inserta con tamaño $w_3$
si $c=0$. En el tipo 1 prolongue el primer extremo a $2b+w_1+w_3$ y
subdivida el último y el interior como antes. Cada corte interno reaparece
con desplazamiento entre cero y $w_3$. Así la nueva escalera contiene la
proyección anterior, pues las esquinas de una composición de masa $m$ en
un corte $j$ tienen exponentes $(j-1,m-j-1)$.
Por tanto las $w_4$ capas iniciales con $E$ seguidas por $I$ trasladado
$w_4$ en la tercera coordenada forman un ideal puro de grado
$2n+\sum_i w_i-3$.

Para la serie, con los datos originales se separan los soportes generadores
que usan el cuarto centro y los que no lo usan, como en CI, §3. Se obtiene
$[w_4]_y H_E+y^{w_4}H_I$, donde $[w]_y=1+\cdots+y^{w-1}$.
La invariancia por redistribución se ve separando también por los demás
centros que se usan. Con uno solo de peso $w$ la serie de la contracción
sobre los dobles depende aditivamente de los tamaños de sus grupos por la
fórmula de rango dos. El factor exterior es $[w]_y y^{\sum_i w_i-w}$.
Cada recta de tamaño positivo con centros aporta su grupo una vez por
centro incidente. Con dos centros de pesos $w,w'$ la contribución usa
$[2(n-k)]_y$ por la contracción a rango uno, con $k$ el tamaño compartido.
El factor exterior depende solo de $w,w'$. Con tres o cuatro centros el
único dato adicional posible es el tamaño de la terna, que queda fijo.
Sin centros solo se usa el núcleo. Estas descomposiciones son identidades
de las series pegadas, también para listas redistribuidas, pues para las
capas de $E$ se aplican las mismas contracciones de rango dos y uno a
sus bloques. Más explícitamente, al usar el cuarto centro, los otros
centros se adjuntan a bloques de dobles de tamaños prescritos o forman
bloques nuevos. En rango dos basta tocar dos bloques. Con otros centros
presentes quedan las mismas pruebas de pertenencia a un solo bloque,
sin importar el orden ni los puntos que componen cada bloque.
Así el resultado solo usa la lista de tamaños con los pesos incidentes
en cada recta, conservada por la regla.

## 3. Un triple y tres unitarios

Abreviamos por $H$ la suma de los tamaños $k\ge3$ de las privadas de
unitarios, por $\delta$ la suma de $k-3$ en ellas y por $P,T$ las cantidades
de privadas de unitarios de tamaño dos y uno respectivamente.
Sean $L$ la suma de $k-1$ para las privadas del triple y $Z$ la suma
de los tamaños compartidos que tocan al triple.
La suma de cortes de las rectas por el triple es $n+Z+L$ salvo cuando
el triple está en la terna, en cuyo caso es $n+Z+L+1$. En efecto una privada
de tamaño $k$ por el triple cuesta $2k-1$, una pareja con un unitario
cuesta $2k$ y la terna con dos unitarios cuesta $2k+1$.

### Tres distribuciones de los compartidos

En cada caso designamos por $i$ el unitario anterior a los centros 3 y 4,
que también son unitarios. Vamos a colocar las privadas largas de unitarios
en las filas $i$ y 3. Damos una cota $C$ para $H+\delta+P$ omitiendo el
coste no negativo de las libres.

**Tipo 0.** Sea 1 el triple y sea $i=2$. Se toman $a\ge b\ge e$ y
$c\ge d\ge f$. Para $X=c+d+f$, sea $g$ la cantidad de esos tres
sumandos que son positivos. La capacidad de la segunda fila es
$n-a-X+c\ge0$, pues en la distribución original la pareja de tamaño $a$
llega a un unitario y la pareja opuesta mide a lo sumo $c$.
La tercera y cuarta tienen capacidad al menos $n-Z/2-X\ge-1/2$ por (1),
pues $Z+2X\le n+2+2g\le n+8$ y $n\ge7$. Al ser enteras son no negativas.
Tenemos
$$
 C=n+2-Z-L-2X+2g,\quad H+2P+T=3n-Z-2X,\quad
 f_2+f_3\ge2n-Z-2X .
$$

**Tipo 1 con el triple fuera de la terna.** El triple es 2 y $i=1$.
Elegimos $a\ge d\ge f$. Se conserva la lista de capacidades de unitarios.
Con $\lambda=[b>0]$ resulta
$$
 C=n+2-Z-L-2b+\lambda,\quad H+2P+T=3n-Z-3b,\quad
 f_1+f_3\ge2n-Z-2b .
$$

**Tipo 1 con el triple en la terna.** El triple es 1 y $i=2$.
Se toma $d\ge f$, solo intercambiando dos unitarios si hace falta.
Para $X=d+f$, sea $g$ el número de estos dos sumandos que son positivos.
Se tiene
$$
 C=n+1-Z-L-2X+2g,\quad H+2P+T=3n-Z-b-2X,\quad
 f_2+f_3\ge2n-Z-2X .
$$

### Privadas para $n\ge7$

El argumento de reparto que sigue es de otra instancia de Codex.
Para las tres distribuciones anteriores escribimos
$\epsilon(j)=[j\ \text{impar}]$. Al repartir las privadas largas entre
las filas $i,3$, llamemos $H_i,H_3$ a sus tamaños totales en ellas y
$h_3$ a la cantidad de largas impares en la tercera. Llene ambas filas
con doses y a lo sumo un uno en cada una. Subdivida para la cuarta cada
parte de la tercera y las diferencias prescritas en doses y a lo sumo
un uno. El número de unos así construido es
$$
 \Omega=\epsilon(f_i-H_i)+2\epsilon(f_3-H_3)+h_3+\Delta,
 \qquad
 \Delta=\epsilon(d-f)+[\text{tipo 0}]\epsilon(b-e).
$$
Su paridad coincide con la de $T$. Si $\Omega\le T$, para llegar a $T$
se dividen doses en dos unos en la fila $i$, luego en la cuarta y al final
en la tercera. Cuando se toca un dos de la tercera, la cuarta tiene solo
unos, por lo que se conserva el refinamiento.

**Cabida de las largas.** Colóquelas en orden no creciente. Si una parte
$k$ no cabe en ninguna de las dos filas, se tiene
$$
 f_i+f_3\le H+k-2\le H+\delta+1\le C+1 .
$$
En los dos tipos con terna, en orden, las diferencias $f_i+f_3-C$
son $n-2+f+L-\lambda$ y $n-1+f+L-2g$, ambas mayores que uno.
En el tipo 0 la diferencia es
$$
                       n-2+e+L+c+f-2g\ge n-6.
$$
Así un fallo obliga a $n=7$, $e=L=0$, $c=d=f=1$ y a la igualdad en
todas las cotas. En particular $P=0$, $H+\delta=C$, no queda ninguna
parte tras $k$ y las anteriores miden tres porque $\delta=k-3$.
Si $k>3$, la única parte larga sería esa misma. En ese caso
$f_i=f_3=k-1$, de modo que $a=b=6-k$. Por los seis exteriores
se tiene $k\le n-3=4$, luego $k=4$ y $a=b=2$.
Elijamos otra distribución. Como $e=0$, podemos dar a la fila $i$
el tamaño compartido cero con el triple y conservar para las filas 3
y 4 los dos tamaños iguales $a=b$ anteriores. Entonces hay capacidad
cinco en la fila $i$ y las otras dos tienen la misma capacidad.
Se pone $k$ en la primera de estas tres filas y solo unos en los huecos.

Si $k=3$, las dos filas quedan con un hueco de dos cada una antes del
fallo. Como sus capacidades son $5-a,5-b$, resulta $a,b\in\{0,3\}$.
Hay $3-(a+b)/3$ privadas de tamaño tres. Ponemos una en cada fila de
unitario de capacidad cinco. La de la cuarta fila se obtiene de una de
la tercera o de la diferencia $b-e=3$ si la tercera tiene capacidad dos.
Todos los huecos se llenan con unos.
En estas excepciones el triple tiene al menos tres grupos no vacíos
y el ahorro de cinco unidades de la sección siguiente ya basta.

**Tipo 1.** Con el triple fuera de la terna,
$$
 T\ge n-4+Z+2L+b-2\lambda+H+2\delta\ge 2+Z+H.
$$
Como $\Delta\le Z$, la cota $\Omega\le3+H/3+\Delta$ y la paridad
son suficientes. Con el triple en la terna,
$$
 T\ge n-6+a+2L+H+2\delta+2(X-g)+2(2-g).
$$
El último par de términos domina $\Delta$, estrictamente si $\Delta=1$.
Un déficit de dos solo sería posible para $n=7$, $a=L=H=0$, $d=f=1$.
En ese caso las capacidades se conservan y $f_3=f_4$.
La cantidad original de unos es al menos la cantidad de capacidades
impares, precisamente $\Omega$.

**Tipo 0.** Ponga $E=2(X-g)+2(3-g)$.
La condición de coste da
$$
                T\ge n-10+Z+E+2L+H+2\delta .
$$
Si falla la cantidad de unos, $\Omega\ge T+2$, luego
$$
        (Z-\epsilon(b-e))+(E-\epsilon(d-f))+2L+
                   H-\lfloor H/3\rfloor+2\delta\le11-n\le4.       \tag{*}
$$
Cada sumando es no negativo. En todos los casos de (*) el triple
tiene al menos tres grupos no vacíos. En efecto su cantidad es
$n-L-Z+\#\{a,b,e\text{ positivos}\}\ge n-4$. Así se aplica el
ahorro de cinco unidades de la sección siguiente, incluso si permutamos
los tamaños compartidos como haremos a continuación.

Si $H=6$ se requieren $n=7$, dos privadas de tres,
$Z=E=L=0$, $c=d=f=1$. En ese caso $f_i=f_3=5$ y poniendo una
privada de tres en cada fila se obtiene $\Omega=1$.
Si $H=3$, entonces $Z-\epsilon(b-e)\le2$ y
$E-\epsilon(d-f)\le2$. En particular $a\le2$, $b\le1$,
$d,f\le1$ y $c\le2$. Las dos capacidades son al menos tres.
Ponga la privada de tres en la fila 3 si $f_3$ es impar y en la fila
$i$ en otro caso. Queda $\Omega\le2+\Delta$. Un déficit de dos exige
$n=7$ y $Z=E=L=0$, pues si alguna de las diferencias es impar entonces
$Z+E>\Delta$. Las tres capacidades originales son ahora cinco. Dos filas
deben contener algún uno pues solo hay una privada de tres.
Esto basta. Ningún otro valor positivo de $H$ satisface (*).

Queda $H=0$. Podemos permutar libremente los dos tríos de compartidas.
Para cada fila de unitario, denote por $\ell$ el tamaño de su pareja
con el triple y por $m$ el de la pareja opuesta. La capacidad es
$n-X+m-\ell$. Es no negativa para cualquier permutación porque
$a+c+d\le Z-\epsilon(b-e)+2+(X-g)\le6$ por (*).
Asigne los miembros de $(a,b,e)$ a las tres filas como valores de $\ell$
y los de $(c,d,f)$ como valores de $m$. Entre las filas 3 y 4 se impone
que la tercera reciba el mayor $\ell$ y el menor $m$ de los dos valores
restantes, para cumplir las diferencias exigidas.

Elija primero en la fila $i$ la paridad minoritaria de cada trío, cuando
la haya. Las diferencias son pares, así que $\Omega=\epsilon(f_i)+2\epsilon(f_3)$.
Si no alcanza resulta $T=\epsilon(f_i)\le1$ y en las filas 3 y 4, que
recibieron las paridades mayoritarias, ambas capacidades son impares.
Si algún trío tuviera una sola paridad, en los datos originales también
dos capacidades serían impares, imposible. Así ambos tríos tienen
dos paridades y $T=1$.

Si el $m$ minoritario es menor que algún mayoritario, en la fila $i$
deje el $\ell$ minoritario y asigne un $m$ mayoritario que permita
dar el minoritario a la fila 3, como menor de los dos restantes.
En las filas 3 y 4 hay una sola diferencia impar. La tercera tiene
capacidad par y también la fila $i$, por lo que $\Omega=1$.
Análogamente, si el $\ell$ minoritario es mayor que algún mayoritario,
en la fila $i$ deje el $m$ minoritario y asigne un $\ell$ mayoritario
que permita dar el minoritario a la 3 como mayor de los dos restantes.

Solo falta el caso en que el $\ell$ minoritario es el menor de su trío
y el $m$ minoritario el mayor del suyo. Así $Z\ge2$ y $E\ge2$.
Por $T=1$ se obtiene $n=7$, $L=0$, $Z=E=2$. Esto fuerza los tríos
$(1,1,0)$ y $(2,1,1)$ y $P=5$.

**Escalera especial.** En este último caso todas las privadas del triple
tienen tamaño uno. El presupuesto de cortes se agota, así que tampoco hay
libres de tamaño al menos tres. El núcleo simple es uniforme. Tomamos
$$
 (a,b,d,e,f,c)=(0,1,1,1,2,1),\qquad
 V_1=(1,1,1,1,1),\quad V_2=V_3=(2,2),\quad V_4=(1,2).
$$
Sustituimos aquí las condiciones de diferencias y subdivisión del §2
por la inclusión directa. Como todos los grupos miden a lo sumo dos,
el núcleo de CC es el símplex hasta grado cuatro y los órdenes interiores
de los bloques son libres. Se usan en las tres caras las listas de tamaños
$$
        (1,1,1,1,1,1,1),\qquad(2,2,2,1),\qquad(1,1,2,2,1),
$$
con los ejes en orden creciente y el uno de la segunda cara hacia
el vértice para la pareja 2,3.
La proyección sobre los ejes 1 y 2 y la escalera del cuarto centro
tienen composiciones
$$
                    (5,2,4,4,3),\qquad(5,2,4,5,3).
$$
Cada corte interno queda en su lugar o se desplaza una unidad, como se
requiere en el §2. El resto del pegado y la identidad de series se conservan.

### Coste de las tres caras

Al reducir el triple a uno, cada recta por él con dobles ahorra al menos
uno, y al menos dos si tiene dos o más dobles. Esta cuenta depende solo
de las listas. Las rectas de ese haz reparten $n$ dobles y cada una tiene
a lo sumo $n-3$, pues a lo sumo tres unitarios pueden quedar fuera.
Por tanto se ahorran al menos cinco salvo si dos rectas se llevan todos
los dobles. En efecto, con tres rectas o más y a lo sumo una de tamaño
mayor que uno, acompañan a la mayor al menos tres de tamaño uno.
Con cinco unidades de ahorro ya se tiene $B\le2n-3$.

En el caso restante se ahorran al menos cuatro, de modo que $B\le2n-2$.
Ambas rectas miden al menos tres. Si el triple está en la terna se ahorra
una unidad adicional al reducirlo y quitar al cuarto centro, incluso para
$b=0$. Si alguna de las dos rectas grandes es de pareja, el tamaño $a$
es al menos tres en los otros dos casos y sirve el criterio 2 del §2.

Queda que las dos rectas sean privadas del triple. En tipo 0 si $c\ge2$
se ahorra una unidad al quitar el cuarto centro. En tipo 1 si $b\ge1$
se ahorra también una unidad. En el resto el coste de las privadas del
triple fue $2n-2$, de modo que $H\le4$. Se ponen todas las privadas
largas de unitarios en la fila $i$, que admite al menos $n-2$.
Se tienen $T\ge3n-6-8\ge7$ porque en las tres filas de unitarios
hay al menos $3n-6$ posiciones y $H+2P\le8$. Alcanza para los unos
requeridos. La cara 3 queda inactiva y sirve el criterio 3. Se completa el caso
de un triple.

## 4. Dos triples y dos unitarios

Sea $z$ el tamaño de la recta común de los triples y $q$ la cantidad
de unitarios en ella. Restemos de (1) dos unidades por esa recta y una por
cada pareja de triple y doble en su recta. Queda un presupuesto de dos.
La recta común cuesta ahora $q$. Una recta con un solo triple, $k$ dobles
y $j$ unitarios cuesta $k+j-1$. Las rectas sin triples conservan su coste.
En particular las privadas de unitarios miden a lo sumo dos, con cada
dos gastando una unidad. Las privadas de triples miden a lo sumo tres.

**Tipo 0.** Sean 1 y 2 los triples. Entonces $a=z$.
Se toma $b\ge e$ y $d\ge f$ permutando dentro de cada pareja de tamaños.
Se conservan las sumas de cada triple. Como $b+e+d+f\le2$ y $c\le2$,
las filas 3 y 4 tienen capacidad al menos $n-4$. En realidad
$b+e+d+f+2(c-1)_++P\le2$, con $P$ las privadas de unitarios de tamaño
dos. Se ponen todos esos doses en la tercera fila. Para $n\ge7$ alcanza,
pues si $P=2$ se tiene $c\le1$ y $b=e=d=f=0$.
Las demás privadas de unitarios miden uno. La cuarta fila se obtiene
por subdivisión. No cambian las privadas de los triples.

**Tipo 1 con la terna en la recta de los triples.** Sean 3 y 4 los triples,
de modo que $b=z$ y $q=1$. Entonces $a\le1$ y podemos tomar $d\ge f$
con $d+f\le1$. A lo sumo hay una privada de triple de tamaño dos y no hay
mayores. Se puede poner en la tercera fila, pues $n-z\ge5$ por los seis
exteriores. El resto de esas dos filas consta de unos.
Las privadas de unitarios quedan sin cambios.

**Tipo 1 con un triple en la terna.** Sean 1 y 2 los triples, $a=z$.
Se tiene $b+1+d+f+P\le2$. Elija $d\ge f$ y ponga en la tercera fila
la única privada posible de unitario de tamaño dos. Caben esas dos
unidades, pues $n-b-d\ge n-1$. El resto de las dos filas de unitarios
consta de unos. Se conservan las capacidades y las privadas de los triples.

En todos los casos basta el criterio 1 del §2. En efecto al reducir ambos
triples a uno, una recta con un solo triple y $k$ dobles ahorra al menos
$k$, salvo una posible privada con $k=3$ que ahorra dos. Hay a lo sumo
una de esas privadas por el presupuesto de dos. Así se ahorra al menos
$2(n-z)-1\ge7$, pues $n-z\ge4$. Por (1) se tiene $B\le2n-3$ incluso
antes de contar el ahorro por el cuarto centro. Esto termina la prueba.
$\square$

## 5. Controles

El [programa](control_cuatro_impares_mixtos.py) y el
[registro](cuatro_impares_mixtos.log) son controles auxiliares.
Se recorren 152 299 perfiles con un triple y entre siete y catorce dobles,
incluyendo opciones no realizables. Se comprueba también la pureza y la serie
completa del ideal de la escalera especial. Los resultados numéricos no se
usan en la prueba.
