# Ternas de dos superiores sobre una base de dos colores

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Una condición suficiente en las cantidades reales

Sea $N$ simple de rango tres sobre una base de dos colores $B,C$ de tamaños $b,c\ge1$ y pesos $\beta\ge\gamma$, y puntos superiores $a_1,\ldots,a_r$ de pesos propios
$$
 \beta\le w_1\le\cdots\le w_{r-1},\qquad w_r>0.
$$
Todos los pesos son enteros positivos. Toda recta de cuatro o más puntos está contenida en $C$. Por ahora no hay ternas de tres superiores. Se admiten las ternas con dos superiores y una letra inferior. Se admiten todas las incidencias de la base dentro de la restricción sobre rectas largas.

En la fila de $a_i$ contamos sus ternas con dos puntos anteriores. Estos puntos incluyen todas las letras de la base. Usamos la notación
$$
 x_i=\#BC,\quad l_i=\#BB,\quad z_i=\#CC,\quad e_i=\#a_jB+\#a_jC\quad (j<i),
$$
con suma sobre los índices anteriores en $e_i$. Sea $h$ el número de índices $j$ que sirven como índice menor de alguna terna de dos superiores. Sea $m$ el menor entero par estrictamente mayor que $h$.

**Teorema.** Supongamos
$$
 b,c\ge m+3,\qquad
 2l_i+\max(m,x_i+e_i)\le b,\qquad
 2z_i+\max(m,x_i+e_i)\le c \quad (1\le i\le r). \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

El número de superiores es arbitrario. No se pide una cota inferior de $x_i$ ni un orden particular en las cantidades $x_i$. Por ejemplo, con $l_i=z_i=0$ basta que ambos colores tengan tamaño al menos $\max(m+3,\max_i(x_i+e_i))$. Si además $x_i=0$ en toda fila, automáticamente $e_i\le h<m$. En el §5 se da una variante para gastar menos letras de un color. Cuando $h=0$ se usa directamente [Exteriores con pesos propios](EXTERIORES_PESOS.md), sin (1).

La idea es conservar una posición para cada superior que necesita una pareja posterior. La posición dispone desde la primera fila de una letra de cada color. La pareja dentro de esa posición puede variar libremente con la fila.

## 2. Un lugar reservado para un superior

Llamamos sitio al tramo de palabra asignado a un índice $j$ contado en $h$. Usamos $U$ para la letra $a_j$ y $u$ para su peso. El sitio directo tiene estas opciones, donde $X=[BC]$ y los corchetes representan parejas cerradas.
$$
 \begin{array}{c|l}
 i\le j & X,\ B\,C\\
 i>j & X\,U,\ B\,C\,U,\ [UB]\,C,\ [UC]\,B
 \end{array}
$$
El sitio inverso usa las palabras en orden contrario de bloques. También hay sitios auxiliares sin letra superior, con las dos opciones de la primera línea para siempre.

**Comparación local.** En un sitio directo que no cambia de inventario todo corte viejo alcanza uno nuevo con avance entre cero y $u$ si $U$ ya está presente, y entre cero y $\beta$ antes. En un sitio inverso se usan los avances opuestos. En el paso que inserta la propia $U$, en ambos sentidos los avances están entre cero y $u$.

En efecto, antes de insertar $U$ el posible corte tras $B$ llega al final de $X$ o de $B\,C$. Con $U$ presente, el corte tras dos letras siempre alcanza el final, añadiendo una sola letra de peso a lo sumo $u$. El otro corte interior posible es el de la primera $B$ en $B\,C\,U$. Puede alcanzar el final de las dos primeras letras de cualquiera de las cuatro palabras. Los posibles aumentos son
$$
 \gamma,\qquad u,\qquad u+\gamma-\beta .
$$
Todos están entre cero y $u$. Esto vale también para el posible corte tras $B$ al insertar la propia $U$. Los extremos en la inserción se desplazan en cero y $u$. Por complementos, al invertir ambas palabras con igual masa se cambia el signo del avance. Al insertar $U$, la inversión cambia el avance $v$ por $u-v$. Los sitios sin letra superior funcionan con cualquiera de los dos signos si se mantienen en su correspondiente orientación.

## 3. Construcción de todas las filas superiores

Tomamos $m$ sitios, de los cuales $h$ son los de los índices indicados y los demás auxiliares. Cada sitio consume una $B$ y una $C$ en toda fila. En la fila $i$ hay $e_i$ sitios con obligación de usar $[UB]$ o $[UC]$. Son distintos, pues los pares de una fila forman un emparejamiento. Entre los demás $m-e_i$ sitios usamos $X$ en $\min(x_i,m-e_i)$ de ellos, abriendo las otras parejas. En el centro de la palabra quedan
$$
 b'=b-m,\quad c'=c-m,\qquad s_i=\max(0,x_i+e_i-m)
$$
letras de cada color y parejas mixtas, respectivamente. Por (1)
$$
 b'-s_i\ge2l_i,\qquad c'-s_i\ge2z_i.
$$
Usamos por tanto la familia $P_{s_i}$ de [Exteriores, §3](EXTERIORES_PESOS.md) sobre $b',c'$, abriendo las puras sobrantes. Todas las parejas inferiores tienen las cantidades exactas. Las identidades de las letras de cada color pueden asignarse en cada fila a sus parejas reales. Los sitios de los superiores conservan el nombre de la letra superior que les corresponde.

Asignamos un lado a cada $j<r$. Si $s_{j+1}\le s_j$ se coloca a la derecha y en otro caso a la izquierda. Los índices no contados en $h$ usan una posición vacía hasta ser insertados y luego su letra sola. Los de la izquierda tienen sus posiciones en orden creciente de índice, directas. Los de la derecha están en orden decreciente, inversas. Los sitios auxiliares se ponen en los extremos exteriores con la orientación de su lado. Repartimos los auxiliares para que el número de sitios de cada lado sea par. Si $h$ es impar se agrega uno al lado impar. Si es par y ambos lados son impares se agrega uno a cada lado. Si ambos son pares se agregan los dos al mismo lado.

Al insertar $a_j$ solo su posición cambia de masa. Las posiciones de superiores ya presentes que quedan a la izquierda del centro están antes de esa inserción y las de la derecha después. Así los sitios directos presentes usan avance local positivo o cero y los inversos negativo o cero, con desplazamiento exterior cero y $w_j$, respectivamente. El peso de cualquier superior ya presente es a lo sumo $w_j$ por el orden. Los sitios de índices futuros pueden caer a cualquier lado de la inserción. Aún solo usan $X$ o dos letras sueltas y admiten ambos signos, pasando un corte perdido al final o al comienzo de $X$. Las posiciones vacías y las letras solas no tienen cortes interiores.

En el tramo central la convención de lados da el signo positivo de Exteriores si $s_{j+1}\le s_j$, sin desplazamiento exterior, y el negativo si $s_{j+1}>s_j$, con desplazamiento $w_j$. Esto controla todos los cortes en la ventana $[0,w_j]$. La última letra $a_r$ solo aporta el espesor final.

## 4. Entrada y serie

Sea $k$ el número de $X$ de la última fila $R$ de $B$ según [Exteriores, §§4–5](EXTERIORES_PESOS.md), de modo que $0\le k\le\min(b-1,c)$. Ponemos
$$
 K'=\min(b'-1,c')\ge2.
$$
Elegimos $t$ par con $0\le t\le m$, $0\le k'=k-t\le K'$ y $k'>0$ si $k>0$. Basta el menor par no negativo con $t\ge k-K'$. En efecto $k\le m+K'$ y, cuando $t>0$, queda $k'\ge K'-1$.

Para el tramo central elegimos $R'$ y el orden común de los paquetes de $P_s$ mediante el lema de Exteriores, §4, con $b',c',k'$. Agrupamos de dos en dos los sitios de cada lado. Antes de la primera inserción superior las demás posiciones están vacías. En $R$ usamos $XX$ en $t/2$ de esos grupos de dos sitios. En los demás usamos $SL$ a la izquierda y $LS$ a la derecha, con $S=[CC]$, $L=[BB]$.

En la primera fila superior cada grupo será $XX$ con posibles aperturas. Desde $XX$ sirven sus mismos cortes. Desde $SL$ abierto a $XX$, los tres cortes interiores alcanzan los finales de la primera, primera y segunda $X$, con avances $\beta,\beta-\gamma,\beta$. Desde $LS$ en la derecha se aplica la comparación invertida, desplazada por $\beta$ debido al aumento de masa en el tramo central. Abrir las $X$ en el destino no quita esos testigos. $R'$ sirve al centro por el lema citado.

En $R$ hay exactamente $k$ mixtas y se conserva el máximo de parejas puras de cada color. Cuando se pide contacto de una suelta $C$ con alguna $X$, se conserva dentro de $R'$ porque $c'-k'$ tiene la misma paridad que $c-k$ y $k'>0$ si $k>0$. Esto permite bajar las filas de $B$ con los inventarios originales como en Exteriores, §5. Se recibe la pieza de $C$ incluso en rango bajo.

Por encima de la base todas las ternas se computan en el último de sus puntos, con los pesos reales de ambos extremos en cada pareja. Así el pegado por losas da la serie por soportes y la pureza por las ventanas, como en [Tres sobre dos, §§1–3](TRES_SOBRE_DOS.md). Esto prueba el teorema. $\square$

## 5. Variante con sitios de un solo color

Si un índice contado en $h$ solo se empareja con $B$ en sus filas posteriores, se le puede asignar un sitio de una sola $B$ en lugar de uno doble. La opción directa es $B$ hasta insertarlo y después $B\,U$ o $[BU]$. El único corte interior posible alcanza el final añadiendo $u$. Análogamente se puede usar solo $C$ para un índice que solo se empareje con $C$. La versión inversa se deduce por complementos.

Elegimos de antemano qué índices usarán cada tipo de sitio. Elegimos cantidades pares $m,p,q$ de sitios dobles, de solo $B$ y de solo $C$, respectivamente. Para cada tipo se puede tomar el menor par estrictamente mayor que su cantidad de índices, o cero cuando no haya ninguno. Esto permite completar con auxiliares hasta tener en cada lado un número par de sitios de cada tipo. Más generalmente se puede usar cualquier cantidad que permita tal distribución una vez elegidos los lados.

Sea $e_i^*$ el número de parejas de un superior anterior con una inferior en los sitios dobles de la fila $i$. Ponemos
$$
 b'=b-m-p,\qquad c'=c-m-q,\qquad s_i=\max(0,x_i+e_i^*-m).
$$
Basta que $b',c'\ge1$, $2l_i+s_i\le b'$, $2z_i+s_i\le c'$ y que exista un par $0\le t\le m$ con
$$
 0\le k'=k-t\le\min(b'-1,c'),\qquad
 k'>0\ \text{si}\ k>0\ \text{y}\ c-k\ \text{es impar}.
$$
Se usan los mismos lados de §3 calculados con estos $s_i$. En la entrada, las parejas de sitios de solo $B$ o solo $C$ usan $L$ o $S$ en $R$ y dos individuales en la primera fila superior. La comparación es inmediata y no se altera la paridad. El resto sigue las mismas pruebas. Las condiciones más ajustadas de este apartado también sirven para la construcción exclusiva con sitios dobles de §§1–4.

Si la base es uniforme se puede omitir el requisito sobre $k,t$ y la paridad de los sitios. Se elige la primera fila superior y se entra por apertura como en [Filas fijas, §4](FILAS_FIJAS.md). En ese caso se puede omitir el tramo central si no contiene letras ni se le piden parejas. Si contiene solo un color, basta su lista de parejas puras y una eventual suelta, con todas las aperturas necesarias y cualquiera de los dos signos.

## 6. Aprovechar sitios cuyos superiores todavía no llegaron

Esta mejora usa solo sitios dobles. Retenemos $b,c\ge m+3$. En lugar de reservar todas las letras en todas las filas, dejamos que algunos grupos de dos sitios funcionen como paquetes ordinarios de Exteriores hasta que llegue su primer superior.

Definimos $D_i=x_i+e_i$. Cada índice $j<r$ usa el lado derecho si $D_{j+1}\le D_j$ y el izquierdo en otro caso. En empates se puede elegir cualquiera. Distribuimos los auxiliares de manera que cada lado tenga una cantidad par de sitios. Los colocamos en los extremos interiores de cada lado, con índice formal infinito. En cada lado emparejamos sitios consecutivos de dos en dos, comenzando por el exterior.

En cada grupo de dos sitios elegimos una de las siguientes opciones.

- Está activo desde la primera fila.
- Queda pendiente hasta que se inserte el primer superior de sus dos sitios. Si solo hay auxiliares puede quedar pendiente indefinidamente.

Al insertar $a_j$ con un grupo que se activa en ese paso, el primer sitio en su orden cronológico pasa a contener $a_j$. El otro todavía usa $X$ o sus dos letras abiertas. Antes de activarse, el grupo es un paquete ordinario $LS$ o $XX$. Sus dos sitios están efectivamente juntos, pues las posiciones intermedias de índices sin sitio corresponden a superiores todavía ausentes.

Sea $a(i)$ el número de sitios activos en la fila $i$, antes de insertar $a_i$. Sustituimos las dos últimas desigualdades de (1) por
$$
 2l_i+\max(a(i),D_i)\le b,\qquad
 2z_i+\max(a(i),D_i)\le c . \tag{2}
$$
Exigimos además la condición de entrada y la salvedad de activación a la derecha que se precisan abajo. Esta versión contiene el teorema de §1 tomando todos los sitios activos desde el comienzo.

### Distribución de las mixtas

En los activos se procede como en §3, usando las $e_i$ parejas obligatorias con superiores y tantas $X$ como quepan. Todas las obligaciones son de sitios activos. Para el resto de las letras se necesitan
$$
 y_i=\max(0,D_i-a(i)),\qquad
 H_i=\left\lfloor\frac{\min(b,c)-a(i)-1}{2}\right\rfloor,\qquad
 v_i=\min(H_i,\lfloor y_i/2\rfloor)
$$
como cantidad de mixtas, de paquetes ordinarios y de paquetes ordinarios con $XX$, respectivamente. De los $H_i$ paquetes ordinarios, $(m-a(i))/2$ son los grupos pendientes y el resto pertenece al tramo central de tamaños $b'=b-m,c'=c-m$. La distribución se hace por la numeración siguiente. Primero van los grupos pendientes en orden de su futura activación y luego los ordinarios del tramo central con su orden de numeración de Exteriores. Los primeros $v_i$ usan $XX$ y los demás $LS$. El especial de Exteriores usa $y_i-2v_i$. Su tamaño es constante, pues se quitan las mismas cantidades pares de ambas clases y el mínimo restante nunca baja de tres. Las parejas puras fijas del tramo central tampoco cambian. Queda el máximo de parejas puras en cada color sobre las letras no usadas por los sitios activos. Alcanza por (2).

En la parte central el resultado es exactamente $P_s$ para $s=\max(0,D_i-m)$, ya que los paquetes pendientes se llenan primero. No se exige mantener contiguos los paquetes pendientes y los del centro. Las comparaciones se hacen paquete por paquete. Todos los paquetes que siguen pendientes y todo el centro quedan a la izquierda de una inserción derecha y a la derecha de una inserción izquierda. Esto también vale si se activa un grupo en el paso.

Si no se activa ningún grupo se aplica Exteriores en su signo habitual. Si se activa un grupo a derecha, $a(i+1)=a(i)+2$ y $D_{i+1}\le D_i$. Resulta $y_{i+1}\le\max(0,y_i-2)$ y $H_{i+1}=H_i-1$. Luego
$$
 v_{i+1}\le\max(0,v_i-1).
$$
Si se activa a izquierda, $D_{i+1}\ge D_i$ y $y_{i+1}\ge y_i-2$, de donde $v_{i+1}\ge\max(0,v_i-1)$. Para la última desigualdad se usa $H_{i+1}=H_i-1$. Como se ha retirado el primer paquete de la numeración, la cantidad con $XX$ entre los que siguen era precisamente $\max(0,v_i-1)$. Esto da las transiciones permitidas entre ordinarios, con signo positivo a la derecha y negativo a la izquierda. En el especial solo importa la dirección al cruzar el estado 2. Ese estado se presenta exactamente cuando $\min(b,c)$ es par y $D_i=\min(b,c)$, de modo que también se conserva su dirección. En los empates se permite cualquiera de los dos lados.

### El paso de activación

En la activación izquierda la palabra nueva del grupo, cerrando provisionalmente los sitios donde se pueda, es
$$
 X\,U\,X,\quad [UB]\,C\,X,\quad [UC]\,B\,X,\qquad U=a_i.
$$
El $XX$ viejo solo tiene un corte interior, servido por el final de las dos primeras letras. En $LS$ abierto los cortes tras una, dos y tres letras usan los cortes tras dos, tres y tres letras. El primer aumento es $\gamma,u$ o $u+\gamma-\beta$ y los otros dos son $u+\gamma-\beta,u-\beta$, donde $u=w_i$. Abrir las $X$ en el destino conserva los testigos.

Para la derecha invertimos la fuente y el destino. Así las opciones de origen son $XX$ o $SL$. Desde $XX$ sirve la comparación anterior. Desde $SL$ pedimos la siguiente salvedad.

**Salvedad de activación.** Si un grupo derecho se activa saliendo de $LS$ en su orden físico, es decir $v_i=0$, y $\beta>\gamma$, el primer índice $i$ del grupo no debe estar obligado a $[a_i B]$ en la fila $i+1$.

En efecto, para las opciones $X\,U\,X$ y $[UC]\,B\,X$ usamos desde $SL$ abierto los cortes tras dos, dos y tres letras. Los aumentos son $\beta,\beta-\gamma,u-\gamma$ o $u,u-\gamma,u-\gamma$, respectivamente. En la opción $[UB]\,C\,X$ con $\beta=\gamma$ vale el mismo cálculo. La inversión vuelve a dar la ventana de ancho $u$. Con $\beta>\gamma$ esta última comparación podría fallar tras la primera $C$. Se puede declarar activo desde la primera fila cualquier grupo que dé dificultades, recalculando (2) y los estados.

En los grupos ya activos se aplica §3 sin cambios. Los sitios futuros de un grupo ya activo todavía pueden usar ambos signos. Los auxiliares tampoco necesitan un signo determinado.

### Entrada

En la primera fila superior sea $J$ el número de grupos de dos sitios que son activos, están pendientes a la izquierda o están pendientes a la derecha con estado $XX$. Contamos cada grupo una vez. Pedimos
$$
 k\le 2J+\min(b'-1,c'). \tag{3}
$$
En $R$ elegimos el mismo $t$ de §4, que por (3) no supera $2J$. Ponemos $XX$ en $t/2$ de esos grupos. Desde $XX$ se llega a cualquiera de los grupos activos iniciales y de los pendientes con estado $XX$. A un pendiente izquierdo $LS$ se llega con el signo positivo, pues el primer corte de $XX$ alcanza el final de $L$. En los demás grupos usamos la palabra pura de §4 ante activos o pendientes con $XX$, y la propia $LS$ ante pendientes con $LS$. En este último caso, el corte perdido en una pura alcanza su final o su comienzo según el signo. Se conserva el contacto del tramo central y se sigue como en §4.

En una base uniforme puede usarse la entrada por apertura de §5, sin (3). Las condiciones (2), (3) y la salvedad son suficientes. No son condiciones necesarias para la existencia de una pila.

[Revisión independiente](REVISION_SITIOS_SUPERIORES.md).

**Actualización del 19 de diciembre.** La [activación por la derecha](ACTIVACION_SIN_SALVEDAD.md) ya permite retirar la salvedad de §6. Se conservan las demás hipótesis.
