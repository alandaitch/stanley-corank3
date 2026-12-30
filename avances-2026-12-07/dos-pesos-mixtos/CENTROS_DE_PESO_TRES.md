# Centros de peso tres con pesos exteriores arbitrarios

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos.
En la simplificación con pesos dados por multiplicidad,
fijemos una recta $A$ de centros. Los otros $e\ge2$ puntos
tienen pesos $b_i$ con suma $K$, mínimo $a$ y máximo $b$.

**Teorema candidato CPTRE1.** Para cada $K$ basta que haya
suficientes centros de peso tres para que el vector $h$ de
independientes de $N^*$ sea una O-sucesión pura.
Se permiten todos los pesos exteriores de esa suma y pesos
arbitrarios en los demás centros. No se acotan las caídas.

El enunciado es el análogo de
[Centros de peso dos](CENTROS_DE_PESO_DOS.md), CPDO1.
Para $e\le5$ basta [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Fijemos una lista con $e\ge6$. Por
[Tiras hasta seis caídas](TIRAS_HASTA_SEIS_CAIDAS.md), TSCX1,
y [Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md), TEG1,
podemos suponer que $b\ge6$ y que al menos dos pesos superan
tres. Si $a=b$ basta [Intercambiar alturas](INTERCAMBIAR_ALTURAS.md),
IAL1. Si a lo sumo dos pesos no son múltiplos de tres basta
[Excepciones en una recta](EXCEPCIONES_EN_UNA_RECTA.md), EXUR1.

## 2. Cómo elegir las columnas

Hay por tanto al menos tres pesos no divisibles por tres.
Entre dos de ellos, contando la posibilidad de no tomar ninguno,
se puede elegir un subconjunto que sume cualquier residuo dado
módulo tres. En particular podemos quitar hasta dos índices,
evitando un índice fijado, para dejar una lista de suma divisible
por tres que lo incluya. Usaremos solo índices no divisibles
en cada eliminación. La lista conservada tendrá al menos cuatro
índices. Fijamos índices distintos de pesos $a$ y $b$.

### Mínimo uno o dos

Aplicamos [Reservas por configuraciones](RESERVAS_POR_CONFIGURACIONES.md),
RPC1, con $c=3$. Tomamos con probabilidad mitad cada una de dos
configuraciones. Sus columnas conservadas en la terminología de
RPC son los índices que aquí quitamos. En una elección evitamos
quitar el mínimo fijado y en la otra evitamos quitar el máximo
fijado. En ambas las cantidades por índice son cero o uno.
Por tanto se cumple la condición (1) de RPC1.

En la segunda elección minimicemos la suma quitada y sea $W$
la suma restante. Probamos $W\ge b+4a$. En efecto, si quedan
al menos cinco puntos, es inmediato. En otro caso había seis
y se quitaron dos. Si $W<b+4a$, los tres pesos que quedaron
junto con $b$ son $1,1,1$ para $a=1$ o bien $2,2,2$ o $2,2,3$
para $a=2$. En cualquiera de esos casos hay dos pesos $a$
disponibles para quitar en vez de los dos quitados, sin tocar
el máximo. Con uno o ambos se consigue el residuo requerido.
La masa quitada era por lo tanto a lo sumo $2a$, así que ambos
pesos quitados eran $a$. Esto contradice que al menos dos pesos
superaban tres.

Tomemos ahora $s=0$ si $W=K$ y $s=3$ en otro caso.
Para $a=2$, si $W-s$ es impar sumemos tres a $s$.
Así $A'=W-s$ es divisible por $a$ y cumple $A'\ge b+1$ para
$a=1$ o $A'\ge b+2\ge8$ para $a=2$. Son las cotas (2) de RPC1
con ancho $A'$, lo que termina esta rama.

### Mínimo al menos tres

Si hay un peso múltiplo de tres elegimos uno y lo llamamos $l$.
Retenemos su índice y el del máximo fijado, que pueden coincidir.
Como a lo sumo uno de ambos índices no es divisible por tres,
todavía se puede quitar entre los demás un subconjunto de hasta
dos índices dejando suma múltiplo de tres.
Si no hay ningún múltiplo, elegimos $l=a$ y retenemos de nuevo
su índice y el del máximo. Hay al menos cuatro índices más y
se hace lo mismo.

Sea $I$ el conjunto de índices que quedaron y $3M$ su masa.
Se tiene $3M\ge b+9$, por lo que $M\ge5$ y
$M\ge\lfloor b/3\rfloor+1$. Si $l$ no es múltiplo de tres
entonces $3M\ge4l$, luego $M>l$, y además $l<b$.

## 3. El período para resto dos

Escribamos $R_t=[3][t]$, con $[s]=1+z+\cdots+z^{s-1}$.
En todos los casos de la última elección del §2 vale la
conclusión de [Pulsos de ternas](PULSOS_DE_TERNAS.md), PTNA1.
Solo hay que ampliar su prueba al caso $l\equiv2\bmod3$ con
$5\le l<b$ y $M>l$.

En la notación de PTNA sus ecuaciones (1) a (3) siguen
valiendo. En el período de altura $3l-3$ del final del §3
de PTNA cambiemos únicamente las marcas de la terna de la
derecha. En vez de intervalos iguales usemos
$$
                    l-2,\quad l+1,\quad l-2 .
$$
Los tres son múltiplos de tres de al menos tres y a lo sumo $b$.
Marcamos pues en las filas $0,l-2,2l-1$ desde arriba.
La lista de la terna inmediata a la izquierda sigue siendo
$$
              (3,\ldots,l-1,\ 0,\ldots,l-1,\ 0,\ldots,l-1).
$$
En efecto, la primera edad tres proviene de la derecha.
En las dos marcas siguientes de la derecha esta lista tiene
los valores uno y dos, por lo que no hay acortamiento.
Las demás ternas y la entrada y salida del período son las de
PTNA. Para el funcional de soporte de esa prueba se obtiene
$$
      0\ge 2W_{l-2}+W_{l+1}+(M-1)(3W_l-W_3)=(l-M)W_3.
$$
Se usaron (3) de PTNA y $W_l=0$. Por tanto $W_3=0$ y los
§§4–6 de PTNA se aplican sin cambios. En particular la
ampliación requiere que la altura mayor permita el salto $l+1$.

## 4. El ajuste en la tira

Volvamos al tablero de TSCX, §3, con un centro simple $p$ y
una reserva de $R$ centros simples de peso tres distintos de él.
Un centro es simple si todas las rectas que lo contienen salvo
$A$ tienen dos puntos. Se pierden a lo sumo $\binom e2$ centros
por no ser simples.

Medimos las edades por pasos hacia arriba o a la derecha hasta
una marca. El tablero tiene una tira de ancho $K$ con tantas
filas como masa de centros distintos de $p$. Encima está la
escalera de los exteriores. Cada centro simple de peso $d$
distinto de $p$ pide $[d]\sum_i[b_i]$. Llamemos
$B=b+1$ y trabajemos con los dos empates iniciales de PTNA.

### Parte excepcional

Para cada recta de un centro no simple distinta de $A$ o
cada recta sin centro la contribución objetivo es la de (2)
de TSCX en los índices $j>B$ y en los déficits de los dos
empates. En efecto, en el numerador los pesos exteriores
individuales no superan $b$ y son al menos tres.
Con masa exterior $w$ en la recta y peso de centro $d$, nulo
si no lo hay, su cuenta en $j>B$ es
$\min\{w,(w+d-1-j)_+\}$. Para $j=1,2$ su déficit, es decir
$(j+1)q_0-q_j$, es $(j+1-d)_+$ si $d>0$ y cero si $d=0$.

Se aplica TSCX, §4, con la siguiente precisión. Se divide cada
ancho exterior mayor que cinco en anchos de tres y cuatro, lo
que es posible para cualquier entero desde seis. Esto se hace
dentro de los rectángulos de relleno de la escalera con su banda
inferior y dentro de los grupos para la diagonal de marcas.
La escalera mantiene sus alturas originales.
La suma de coordenadas que se usa en cada grupo es $w+d-2$
en coordenadas desde cero. La última marca queda en la misma
posición que antes de dividir. Se pierde a lo sumo cuatro de
abscisa en cada columna dividida, así que el argumento de TSCX
sigue contando todas las diagonales de edades mayores que $B$.
En los rellenos se usan las opciones de TSCX para cota seis,
admisibles ya que $B\ge7$.

Para $d=0,1,2$ se conserva la regla de ancho reducido de TSCX
cuando $w+d-2>B$. Ese ancho es $\max(3,w+d-2-B)$, salvo que
se sube de cinco a seis. Queda al menos tres a la izquierda
porque $w+d-2\le K$, $B\ge7$ y $K\ge18$. Se conservan las
bandas de déficits para $d=1,2$. Así se obtienen las frecuencias
altas y los déficits exactos con exceso de altura no negativo y
acotado según $K$ sobre la masa de los centros no simples.
Las frecuencias hasta $B$ de las rectas de esta parte son acotadas
en función de $K$ aun para $d$ arbitrario, por su numerador.
Por la igualdad en las frecuencias altas y la diferencia de áreas
también lo son las de las bandas correspondientes.

### Reserva

Ordenemos los exteriores con los índices de $I$ al final.
Al pie se ponen los centros simples no reservados salvo $p$ con
las capas de sus propias alturas y los anchos $b_i$ en ese orden.
Ponemos encima un número fijo de capas ordinarias de altura tres
con los mismos anchos y marcas en las esquinas superiores derechas,
gastando centros reservados. Elegimos su altura total mayor que
$B+1$. Las capas del pie mantienen sus edades exactas.
En efecto la primera capa de protección tiene todos los cortes
alineados con el pie y su marca propia se alcanza antes de poder
aprovechar ninguna alteración posterior, pues en esa capa bastan
$B$ pasos. El contacto inferior queda así fijado incluso para
centros del pie de peso arbitrario.

Elegimos un entero fijo $\lambda$ tan grande que $3\lambda$ cubra
el exceso anterior, la protección del pie y al menos ocho filas
más. Completamos el sobrante por relleno sin déficit de ancho
$K$ y edad máxima seis encima de la zona de ajuste y debajo de
las bandas excepcionales. Se usan anchos tres y cuatro como en
TSCX. Sea $R=\lambda+U$, con $U$ múltiplo grande de $2M$.
Queda entre la protección y el relleno una zona de alto $3U$.

En el ancho izquierdo de esa zona se conservan los anchos $b_i$
de los índices fuera de $I$ y las $U$ alturas tres.
El borde derecho de esta parte necesita a lo sumo dos pasos
verticales para llegar a una marca. A la derecha están las
$3M$ columnas de ajuste. Todas sus marcas distan horizontalmente
al menos tres pasos del borde izquierdo exterior porque tienen
triángulos iniciales internos.

En esas $3M$ columnas ponemos, por cada $i\in I$, $U/M$ bandas
de ternas de altura $b_i$. El alto es $3U$ y el histograma es
$U\sum_{i\in I}R_{b_i}$. Podemos agrupar las de $l,b$ por parejas,
usando dos bandas de la misma colección si el índice es el mismo.
Hay una cantidad de parejas que tiende a infinito con $U$.
Las restantes bandas se dejan ordinarias. Las bandas y los bloques
de PTNA tienen edad superior a lo sumo dos y no tienen marcas en
las dos filas de abajo. Sus histogramas se suman exactamente,
incluso en contacto con el relleno superior. En el ancho izquierdo
las capas de altura tres pueden sufrir acortamiento en las últimas
$B$ filas por contacto con el relleno, independientemente del
ajuste interior. En efecto para entrar directamente en un bloque
de ajuste hacen falta al menos tres pasos desde el borde, donde
bastan dos, y los caminos hacia el relleno no dependen de las marcas
en el bloque.

### Terminación

Elijamos primero las bandas ordinarias y tomemos la diferencia
entre el histograma requerido y el construido. Tiene suma cero
por el área, los dos empates por el control de los déficits y
soporte hasta $B$ por las cuentas exactas de la parte excepcional
y del pie. Como en TSCX la unión de piezas con triángulos internos
suma los déficits, y el pie se cuenta por separado con sus edades
exactas. La diferencia tiene tamaño acotado según $K$ por la
cancelación de las $U$ capas salvo los contactos de altura acotada.
Las alteraciones de PTNA pueden dejar más de $B$ filas intactas
a ambos extremos de su pila. Por ello tampoco afectan la protección
inferior. Solo se requiere realizar uno entre un número finito de
cambios, lo cual es posible para $U$ suficientemente grande por
el §3. Para $K$ fijo solo hay un número finito de listas.
Esto completa la prueba de CPTRE1. $\square$

## 5. Control auxiliar

El [programa](control_centros_de_peso_tres.py) recorre las
287 742 listas no decrecientes de longitud seis a nueve y pesos
de uno a doce. En las que pasan las reducciones iniciales revisa
las elecciones y cotas del §2. También verifica 49 períodos del
§3 para $l$ de cinco a 149 con resto dos, $b=l+1$ y $M=l+1$.
La parte asistida de la demostración está en los resultados
citados. El [registro](centros_de_peso_tres.log) se reproduce
con Python 3.12, el control de PTNA y aserciones activas.

~~~sh
python3 -B control_centros_de_peso_tres.py | diff - centros_de_peso_tres.log
~~~
