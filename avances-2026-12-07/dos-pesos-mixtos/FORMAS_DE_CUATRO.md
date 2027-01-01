# Dos puntos pesados y centros de peso cuatro con exteriores dobles

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Sea $N$ de rango tres sin lazos, con pesos enteros positivos $a_x$ en
los puntos de la simplificación, iguales a las multiplicidades de sus
clases paralelas. Se incluyen todas las rectas de dos puntos. Sean $r$
el rango del dual y $h$ el vector de su complejo de independencia.
Se usa $h_i=0$ si $i<0$.

**Resultados candidatos.** Suponga $h_{r-3}\ge h_{r-4}$. En cualquiera
de los siguientes casos $h$ es una O-sucesión pura.

1. Hay dos puntos de peso cuatro y no hay puntos de peso uno fuera
   de la recta que los une.
2. Hay una recta $A$ con un punto de peso cuatro y fuera de ella
   todos los puntos pesan dos. En $A$ los pesos son arbitrarios, con
   esta salvedad para los puntos de peso uno. Cada uno de esos puntos
   parte los exteriores en grupos por las rectas que pasan por él.
   Todas sus partes deben ser de tamaño a lo sumo tres y a lo sumo uno
   de los puntos de peso uno puede tener partes de tamaño tres.
   En particular no hay condición adicional si no hay unitarios.
   El §4 relaja la salvedad mediante recuentos de partes.
3. Hay un punto de peso cuatro en una recta y todos los exteriores
   pesan al menos tres, aunque no pesen lo mismo.

Las deducciones de esta nota son a mano. Los resultados anteriores
que se aplican en algunas ramas son asistidos por cómputo.
El §2 vale para cualquier cantidad de caídas. Por
[Tiras de dos columnas](TIRAS_DE_DOS_COLUMNAS.md), con la hipótesis
sobre $h$ ya basta cualquier peso de al menos cinco.

## 2. Descontar dos puntos

Tome $z\ge3$, $z\le r+2$, y suponga
$$
                     h_{r+2-z}\ge h_{r+1-z}.
$$
Trunque cada peso a $a'_x=\min(a_x,z)$ y denote por $w'_L$ la masa
truncada de una recta. Por [Diferencias](DIFERENCIAS.md), §2, la
diferencia de esos coeficientes es
$$
             \Delta=\sum_x a'_x-z-\sum_L(w'_L-z)_+ .                \tag{1}
$$
El recorte mantiene la diferencia, pues al bajar un exceso sobre
$z$ todas las rectas incidentes siguen superando $z$.

Sean $p,q$ dos puntos de pesos al menos $z-1$, $A=pq$ y $s$ la
cantidad de puntos exteriores a $A$. Para cada $v=p,q$, sea $d_v$
la cantidad $s$ menos el número de partes de su partición de los
exteriores. Ponga $\epsilon_v=a'_v-(z-1)$, que vale cero o uno.
La recta $A$ absorbe su propia masa menos $z$. La suma de los costes
$(w'_L-z)_+$ por $v$ fuera de esa recta es
$$
          \sum_{x\notin A}a'_x-(1-\epsilon_v)(s-d_v).
$$
Por tanto
$$
 \Delta+d_p+d_q+\sum_{v=p,q}\epsilon_v(s-d_v)
       +\sum_{L\not\ni p,q}(w'_L-z)_+
                    =\sum_{x\notin A}(2-a'_x).                     \tag{2}
$$
La última suma de la izquierda es sobre rectas que no pasan por
ninguno de los dos puntos. En particular los unitarios exteriores
pagan todos los excesos de los otros exteriores sobre dos, además de
las pérdidas que aparecen a la izquierda.

Con $z=5$ y sin unitarios exteriores, todos los exteriores pesan dos,
$d_p=d_q=0$ y cada recta que evita a ambos tiene masa a lo sumo cinco.
Así ningún trío de exteriores es colineal. Se aplica
[Pesos exteriores iguales](../iguales/RESULTADO.md). Esta rama prueba
el caso 1 a mano.

**Exteriores de peso al menos tres.** Volvamos a $z=5$ con solo un
punto $p$ de peso cuatro exigido sobre $A$. Podemos suponer $s\ge6$
por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
La masa de $A$ alcanza cinco y podemos descontarla. Tras contar las
demás rectas por $p$ queda para las que lo evitan a lo sumo el número
$s-d_p$ de partes.

Si hay una única parte, todo el espacio está en dos rectas por $p$.
El tablero de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md)
es un rectángulo. En cada eje use las anchuras de los puntos de una
de las rectas sin $p$. Marque la esquina superior derecha de cada
subrectángulo de la cuadrícula resultante. Las distancias a una marca
hacia arriba y a la derecha se cuentan dentro del propio subrectángulo.
Cada recta que evita $p$ es una pareja de puntos de lados distintos.
Las celdas de su subrectángulo de lados $a,b$ dan precisamente el
histograma $[a]_t[b]_t$ de esa pareja. Esto prueba el resultado.

Si hay dos o más partes, las parejas entre partes forman un grafo
conexo sobre los $s$ puntos. Agrúpelas por sus rectas. Cada recta con
$j\ge2$ exteriores de partes distintas evita $p$, reúne un conjunto
de $j$ vértices y cuesta al menos $3j-5$. Para conectar esos conjuntos
se necesita $\sum(j-1)\ge s-1$, pues cada conjunto reduce la cantidad
de componentes en a lo sumo $j-1$. Si algún $j\ge3$, el coste supera
$s$, pues $3j-5\ge(j-1)+2$ en esa recta. De otro modo el coste es
al menos el número de parejas entre partes y $d_p\le1$. Entonces hay
al menos $\binom s2-1>s$ parejas, imposible. Así queda el caso 3.

## 3. Exterior doble y cuenta para dos cadenas

Queda el caso 2. Podemos suponer que todos los pesos son a lo sumo
cuatro, que cada recta tiene al menos seis exteriores y que hay un
solo punto $p$ de peso cuatro. Si hay otro sobre $A$ se aplica el
caso 1. Sean $s$ la cantidad de dobles exteriores y $g$ la de dobles
sobre $A$. Llame centros a todos los puntos de $A$ que no son dobles.
Si hay a lo sumo dos centros se aplica [Tres colas](TRES_COLAS.md).
Por tanto se puede suponer que hay al menos tres.

Para cada centro $v$ escriba $P_v$ para la partición de los $s$
exteriores por las rectas que pasan por $v$. Una parte de tamaño $k$
cuesta $(a_v+2k-5)_+$ en (1). La recta $A$ deja un presupuesto $2s$.
Las rectas por $p$ fuera de $A$ cuestan en total $s+d_p$. Ponga
$$
 D=\sum_{v:\ a_v=3}\sum_{k\in P_v}(k-1),\quad
 R_1=\sum_{v:\ a_v=1}\sum_{k\in P_v}(k-2)_+,\quad
 R_0=\sum_{L\text{ sin centros}}(|L|-2).
$$
Las rectas sin centros con $j\ge3$ dobles cuestan $2j-5\ge j-2$.
Se obtiene
$$
                       d_p+2D+2R_1+R_0\le s .                       \tag{3}
$$

**Reparto de los centros de peso tres.** Si los hay, se pasan todas
sus partes de tamaños $k\ge2$ a una sola partición. En efecto suman
a lo sumo $2D\le s$. Se completan todas las particiones con unos.
La lista total de partes de esos centros no cambia. Según
[Centros de pesos mixtos](CENTROS_COLINEALES_DE_PESOS_MIXTOS.md), §2,
tampoco cambia la serie al redistribuir las partes entre centros de
igual peso o cambiar el orden de inserción. La identidad allí probada
usa solo el recuento de las partes para cada peso y vale aunque no se
impongan refinamientos. Los reemplazos no necesitan describir otra
geometría.

Usaremos dos listas de centros, con una coordenada de inserción para
cada una. Sus primeras filas se llaman visibles. La primera fila de
la primera lista será $p$. Si hay un centro de peso tres, comience la
segunda lista con el que recibió todas las partes no triviales.
Si no, comience esa lista con un unitario. Precise la distribución de
los unitarios como en el §4.

**Núcleo de dobles.** Verificamos la construcción de
[Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), en adelante DC,
§3, para las dos filas visibles. El núcleo simple son los $s+g$
dobles, considerados primero con pesos uno. Una parte larga, de tamaño
$k\ge3$, corresponde a una recta de $k$ puntos en el núcleo. Las de
centros distintos corresponden a rectas distintas, pues los centros
están en $A$ y las partes son exteriores. Esta afirmación solo se usa
para el conjunto original de partes antes de redistribuirlas.
En el núcleo también se incluyen las rectas sin centros y, si
corresponde, la recta de los $g$ dobles sobre $A$.

El argumento de DC, §3, usa para cada parte larga visible el coste
$2k-3$. Para cada una no visible y para cada recta de $k\ge3$ dobles
sin centros el ancho del cono libre es $k-2$. Si $B$ es la suma de
esos anchos, tenemos
$$
     \sum_{\text{partes largas visibles}}(2k-3)+2B
               \le 2d_p+2D+3R_1+2R_0\le2s .                         \tag{4}
$$
En efecto las partes largas de los centros de peso tres son visibles
y para cualquier parte larga de unitario basta $2k-3\le3(k-2)$.
La cota para $p$ usa
$2k-3<2(k-1)$ si $k\ge3$. La desigualdad en (4) entre el primer
y el último miembro es estricta si hay alguna parte larga visible.

Para aplicar DC no se necesita pagar por los tamaños dos. Se usa (3)
de DC con el parámetro auxiliar $e=0$, pues ya tenemos la primera
desigualdad de ese sistema por (4) y la segunda es consecuencia suya.
En la separación del vértice común solo podría necesitarse mover una
parte entre filas si hubiese igualdad y dos lados activos, lo que
se acaba de excluir. Si no hay lados activos y se alcanza la igualdad,
rige el caso de separación de DC, §3, con $j=0$. En particular se
permite $B=s$ aun cuando todos los conos libres tengan ancho uno.
No se usa el lema de reparto de DC, §2.

Obtenemos así un ideal puro del núcleo simple con las dos proyecciones
visibles de DC. Si el núcleo no genera, se toma vacío. Dilate los tres
ejes por dos como en DC, §4. El grupo común de $A$ en cada escalera
inicial tiene ahora masa $2g$ si es positivo, y las partes exteriores
tienen masas $2k$.

## 4. Dos listas y las transiciones que no son refinamientos

**Reparto de unitarios.** Sean $u$ el número de centros de peso uno
y $J$ la cantidad total de partes de tamaño uno en sus particiones.
Se puede reemplazar la salvedad del caso 2 por la siguiente condición.
Hay dos listas de longitudes $u_1,u_2$ no negativas con $u_1+u_2=u$.
Para cada lista de longitud positiva se fija una multilista $M_i$ de
tamaños al menos tres, con suma $h_i\le s$, que se repetirá en cada
fila de esa lista. Para una de longitud cero se usa la multilista vacía
y $h_i=0$. Se pide lo siguiente.

- La unión con repeticiones de $u_1$ copias de $M_1$ y $u_2$ copias de
  $M_2$ da todas las partes largas de los unitarios, con sus tamaños.
- En $M_1$ solo se permiten treses. Si hay centros de peso tres,
  $M_2$ debe ser vacía. Si no los hay, exigimos $u_2>0$.
- Se cumple
$$
       J\ge u_1\big((s-h_1)\bmod 2\big)+u_2\big((s-h_2)\bmod 2\big).
                                                                        \tag{5}
$$

La salvedad del enunciado implica esto. Si un centro de peso uno tiene
partes de tamaño tres, póngalo solo en la primera lista de unitarios
y envíe los demás a la segunda. Sin esas partes, ponga todos en la
segunda. Hay al menos tres centros, así que si falta el peso tres, no
puede quedar vacía la segunda.

Para completar las filas asignamos primero todos los doses que caben.
Queda el mínimo del lado derecho de (5) en unos. La diferencia con $J$
es par, pues todas las longitudes de las filas y las partes largas se
han conservado en total. Se parten tantos doses como haga falta para
llegar a $J$. Ordenamos las filas de cada lista de unitarios por
cantidad no creciente de doses. Cada una refina a la anterior en su
lista, dejando las partes largas intactas.

Por ejemplo, si todas las partes largas de unitarios tienen tamaño
tres y su cantidad es $l>0$, puede tomarse $u_1$ igual a un divisor
de $l$ no mayor que $u$, con $3l/u_1\le s$ y con (5) para
$h_1=3l/u_1$, $h_2=0$. Si no hay centros de peso tres y $u_1=u$,
intercambie las dos listas de unitarios para que la segunda no sea vacía.

**Orden de las inserciones.** En la coordenada $X$ inserte primero
$p$, seguido de la primera lista de unitarios. En la coordenada $Y$
inserte después todos los centros de peso tres, comenzando por el
que recibió las partes no triviales, y luego la segunda lista de
unitarios. De ser vacía la familia de peso tres, se empieza directamente
por la segunda lista de unitarios. Esto fija las dos filas visibles
del §3. Todas las transiciones internas de cada eje son refinamientos,
salvo quizá dos. Al pasar de $p$ a un unitario todos los tamaños de
llegada son a lo sumo tres. Al pasar de un triple a un unitario todos
los tamaños de llegada son a lo sumo dos.

Escriba $v$ para la suma de pesos de centros insertados antes de la
fila actual. Su escalera tiene parte inicial $2g+v$ si es positiva,
seguida de las masas $2k$ para las partes de su partición. Ordenamos
las partes de las filas visibles como prescribe DC. En un refinamiento
se sigue ese orden subdividiendo las partes. Si se cambia de lista
sin refinamiento dentro de un eje, puede usarse cualquier orden de
las partes exteriores de llegada y seguir los refinamientos desde él.

Compruebe la inclusión anterior en cada una de las dos excepciones.
Escriba $a$ para el peso del centro de salida y $t$ para un corte
propio de su escalera. En los ejes transversales su esquina tiene
anchuras $(t,2g+v+2s-t)$. Basta hallar un corte propio $t'$ de la
escalera de llegada entre $t$ y $t+a$, ambos incluidos. Si
$t=2g+v$, use el corte $2g+v+a$. Si $t=2g+v+2j$ con $0<j<s$,
tome el último corte exterior en cantidades de puntos no mayor que
$j$, contando el cero. Es $j'$ con $0\le j-j'\le2$ cuando $a=4$,
y $0\le j-j'\le1$ cuando $a=3$, por las cotas de tamaños de llegada.
Así $t'=2g+v+a+2j'$ es un corte propio y cumple lo requerido.

En los refinamientos basta $j'=j$. En la primera inserción de cada eje
se usa la inclusión del núcleo comprobada en el §3. Al comenzar el
segundo eje la porción del núcleo ya trasladada en $X$ está cubierta
por el traslado de los cortes visibles. Las capas añadidas en el primer
eje tienen $X<v$ y $Z<2s$, así que las cubre el corte $2g+v$.
Después cada fila se antepone en tantas capas como su peso, trasladando
el ideal anterior esa misma cantidad en el eje correspondiente. Las
inclusiones mantienen el cierre por divisores. Las esquinas de cada
escalera tienen el grado de su masa menos dos, así que los maximales
resultantes son del grado de la masa total menos tres. La serie es
la requerida por la identidad del §3 y [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).
$\square$

## 5. Comprobaciones auxiliares

El [programa](control_formas_de_cuatro.py) comprueba (2) con 625
asignaciones de pesos, cada una con cuatro valores de $z$. En otras
30 pruebas hay un punto de peso cuatro, dos de peso tres y varios
unitarios sobre la recta. Se redistribuyen las partes de los triples.
En la primera lista de unitarios hay una parte de tamaño tres por
fila y en la segunda solo aparecen tamaños uno y dos. Las dos filas
visibles tienen partes de tamaño a lo sumo dos. En estos ejemplos
basta omitir en el núcleo simple un monomio del último grado por
cada terna colineal de dobles, evitando los que usan la variable $Z$.
Los cálculos de las proyecciones y el recuento por divisores dan los
1140 coeficientes pedidos. El [registro](formas_de_cuatro.log) se
reproduce con Python 3 y aserciones activas.
