# Muchas incidencias de unitarios con cualquier número fijo de caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y reducción a dos tableros

Quitamos los colazos de un matroide de corrango tres. Sean $r$ el
rango restante y $h$ el vector de su complejo de independencia.
El dual sin lazos tiene rango tres. Su simplificación tiene $m$
puntos de pesos $a_x$ iguales a las multiplicidades de las clases
paralelas. Sean $f_x$ el número de rectas por $x$ y $w_L$ la masa
de una recta $L$. Contamos también las rectas de dos puntos.

**Teorema candidato a mano.** Para cada entero fijo $k\ge1$ existe
una constante $c(k)$ con la propiedad siguiente. Si $h$ tiene a lo
sumo $k$ caídas estrictas y
$$
            F=3h_r-h_{r-1}=\sum_{a_x=1}(f_x-1)\ge c(k)m ,             \tag{1}
$$
entonces es una O-sucesión pura. Se toma $h_{-1}=0$. La constante
de esta prueba no es explícita. No hay hipótesis de representabilidad
ni se acotan los pesos.

La igualdad en (1) sale del coeficiente de grado $r+2$ del
numerador de [Diferencias](DIFERENCIAS.md), §2. Se fortalece el
criterio de [Edades sin cota](EDADES_SIN_COTA.md), ES, sin
mantener su cota explícita. Se pide solo la primera de sus
diferencias normalizadas y el factor de tamaño es $m$.

Supongamos lo contrario y tomemos una sucesión de contraejemplos
con $F/m\to\infty$. Entonces $m\to\infty$, pues $f_x<m$.
En lo sucesivo se admiten subsucesiones. Cada recta deja fuera
una cantidad de puntos que tiende uniformemente a infinito.
En efecto si deja $e$ puntos, cada punto de la recta tiene
$f_x-1\le e$, de donde $F\le 2em$.

Podemos fijar el número de caídas. Sin caídas basta marcar todas
las celdas del tablero de diferencias positivas de ES, §2. En
otro caso ponemos $s$ igual a uno más el número de caídas.
Por el orden de signos de Diferencias hay un máximo en $r-s+1$.
Llamamos $q$ al vector de ES, §1, con $s$ coordenadas, y
$D_j(q)=(j+1)q_{j-1}-j q_j$. En particular $D_1(q)=F$.

**Tablero ordinario.** Podemos usar ES, §2, con los pesos a lo sumo
$s$. El tablero es un ideal de orden en dos variables, de ancho
y alto $O(m)$. Basta realizar el histograma de edades $q$ sobre él.
Se tiene
$$
  \sum_L(w_L-s-1)_+\le n-s-1,\qquad n=\sum_x a_x .
$$
En la primera desigualdad, si $r-s+1=0$, se tiene $n=s+2$ y
todos los sumandos son cero. Llamamos buenas a las rectas de masa
a lo sumo $s+1$. La suma de las masas de las demás es $O(m)$,
pues cada una es a lo sumo $s+2$ veces su exceso positivo.

**Cuándo pasar al tablero de un punto.** Si hay un peso de al
menos $s+1$, las rectas que evitan ese punto tienen todas masa
a lo sumo $s+1$ por ES, §2. Usaremos el tablero del punto que
se describe a continuación. También hacemos el cambio si en el
caso ordinario, para algún $1\le j<s$, la cuenta $q_j$ se mantiene
acotada y hay un punto $p$ con $a_p\ge j+1$. En efecto, con
$z=j+1$, por Diferencias, (2),
$$
         q_j=\sum_{L\not\ni p}
                    \left(\sum_{x\in L}\min(a_x,z)-z\right)_+ .      \tag{2}
$$
Así las rectas que evitan $p$ tienen longitud acotada y como
todos los pesos eran a lo sumo $s$, también masa acotada.
Podemos hacer las selecciones porque hay finitos índices y para
cada cuenta se puede pasar a una subsucesión acotada o que tienda
a infinito.

**Tablero de un punto.** Para $p$ como en el cambio usamos
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), §2. Las rectas por $p$
sin ese punto se llaman rayos. Trabajamos en los $m-1$ puntos
restantes. Las rectas buenas son las que evitaban $p$. Sus masas
están acotadas y por ellas pasa cada punto restante, pues hay al
menos dos rayos. Por tanto los pesos restantes están acotados.
Las clases de pares que quedan fuera de las rectas buenas son los
rayos, de suma de tamaños $m-1$. El tablero de Contacto es un
ideal de orden de ancho y alto $O(m)$. A partir de ahora, para
este tablero redefinimos $q$ como la suma de los polinomios $T_L$
de ES, §2, sobre las rectas buenas. Redefinimos $s$ como una cota
fija para la cantidad de coeficientes, al menos dos, completando
con ceros. Basta realizar este nuevo $q$. No hay más cambios de
tablero.

En ambos casos llamamos bloques a las rectas buenas y a las rectas
restantes, que en el segundo caso son los rayos. Dos puntos de
trabajo pertenecen a un único bloque. Los bloques que no son
buenos suman $O(m)$ incidencias. Llamamos
$$
                  V=\sum_{L\ {\rm buena}} T_L .
$$
Tenemos $\|V-q\|_\infty=O(m)$ por ES, (2), o por igualdad. Para
una recta buena, $D_1(T_L)$ es el número de puntos de peso uno
en ella, por la fórmula de sus coeficientes. En el segundo tablero
$D_1(V)$ difiere de $F$ a lo sumo en la contribución de $p$,
pues cada otro punto pierde exactamente una recta. En consecuencia
$$
                     D_1(V)/m\longrightarrow\infty .                \tag{3}
$$

## 2. Cuentas mayores que el orden lineal

Pasamos a una subsucesión donde cada $q_j/m$ tiene límite finito
o tiende a infinito. Los índices con límite infinito forman un
prefijo $0,\ldots,d-1$ no vacío. En efecto, cada $T_L$ es suma
de rectángulos $[a][b]$ de longitud a lo sumo $s$, positivos en
todo su soporte inicial, y (3) asegura el primer índice.

Afirmamos que
$$
                D_j(V)/m\longrightarrow\infty\quad(1\le j<d).        \tag{4}
$$
Supongamos $D_j(V)=O(m)$ en una subsucesión. Cada sumando
rectangular da una diferencia no negativa. Separemos los puntos
en dos clases, los de peso a lo sumo $j$ y los de peso mayor.
Una recta buena con puntos de ambas clases da diferencia positiva.
Basta comenzar la descomposición de $T_L$ con el punto de la
primera clase. El primer rectángulo tiene lado menor a lo sumo $j$
y longitud $w_L-1\ge j$. Por ES, §4, aporta al menos uno. Lo
mismo vale si hay un punto de la primera clase y $(T_L)_j>0$.

Llamemos buenos a los pares que están en rectas buenas. Hay solo
$O(m)$ pares buenos entre clases porque las rectas buenas tienen
tamaño acotado. Por (3), hay una cantidad de pares buenos dentro
de la primera clase cuyo cociente por $m$ tiende a infinito. En
efecto cada recta con unitario aporta a lo sumo una constante y
las mixtas son $O(m)$. Lo mismo vale dentro de la segunda clase
por $V_j/m\to\infty$ y el párrafo anterior.

Esto es imposible. La clase mayor tiene al menos $(m-1)/2$
puntos. Podemos elegir en ella dos puntos distintos, cada uno con
$O(1)$ vecinos buenos en la otra clase y perteneciente a $O(1)$
bloques que no son buenos. Basta promediar la suma de ambas cuentas.
Salvo $O(1)$ excepciones, cada punto de la clase menor está en un
bloque no bueno por el primero y en uno por el segundo. Dos bloques
distintos se cortan a lo sumo en un punto. Así, salvo $O(1)$
puntos, la clase menor está en el bloque común de los dos elegidos,
que debe ser no bueno. Si no lo hubiera, la clase menor sería
acotada. En ambos casos tiene solo $O(m)$ pares buenos internos,
contradicción. Esto prueba (4).

## 3. Cuentas de orden a lo sumo lineal

Afirmamos para $d\le j<s-1$ que
$$
 q_{j+1}\le q_j+o(m),\qquad
        q_j=o(m)\ \Longrightarrow\ q_{j+1}\le q_j
        \text{ desde cierto término}.                              \tag{5}
$$

En el tablero ordinario, sea $H$ el conjunto de puntos de peso
al menos $j+2$ y $e_L=|H\cap L|$. Por ES, (3),
$$
 q_j-q_{j+1}=\#\{L:w_L\ge j+2,\ e_L=0\}
       -\left(1-|H|+\sum_L(e_L-1)_+\right).
$$
Para $H$ vacío se tiene $q_j-q_{j+1}=\#\{L:w_L\ge j+2\}-1\ge0$
por $q_j\ge0$ y la fórmula de Diferencias. Aquí $n>j+1$ y la
ausencia de tales rectas daría $q_j<0$. Para $H$ no vacío, (2)
con cualquier $p\in H$ da
$$
                   q_j\ge\sum_{x\in H\setminus\{p\}}(f_x-1).
$$
Cada recta que evita $p$ con $e_L>0$ aporta al menos $e_L$, pues
$z\ge2$. Para $|H|\ge2$ podemos así acotar la suma de $f_x-1$
sobre todo $H$ por $2q_j$.

Para cualesquiera dos puntos distintos $x,y$ y su recta $A$ se
tiene
$$
 n-w_A\le (s+1)(f_x+f_y-2).
$$
En efecto las rectas por uno u otro distintas de $A$ cuentan dos
veces toda la masa exterior y sus excesos suman a lo sumo
$n-s-1-(w_A-s-1)_+\le n-w_A$. Por ello hay una única recta
que contiene todos los puntos con $f_x-1<m/(10(s+1))$ si hay
al menos dos de ellos. Cualquier pareja de esos puntos determina
una recta con más de $4m/5$ puntos, y dos rectas así no pueden ser
distintas para $m$ grande. Además entre dos puntos el mayor
$f_x-1$ tiende uniformemente a infinito por la cota del §1 para
los exteriores.

De aquí $|H|=o(m)$ y salvo $O(1)$ puntos, $H$ está en una recta.
En efecto la suma está acotada por $2q_j=O(m)$ si hay al menos dos
puntos y solo uno puede tener $f_x-1$ inferior a la mitad de la
cota uniforme de la suma por parejas. Si $q_j=o(m)$ todos están
en una recta. Para $H$ no vacío, el paréntesis de la diferencia
es cero en el caso colineal. En el otro caso es $o(m)$, pues
fuera de esa recta cada aporte $(e_L-1)_+$ se acota por los pares
de $H$ en $L$, que usan al menos un punto excepcional. Esto da (5).

En el tablero de un punto usamos el mismo $H$ en los puntos
restantes. Cada $x\in H$ pertenece a $b_x$ rectas buenas y
$\sum_{x\in H} b_x\le q_j$ por la misma cuenta de puntos
truncados en cada $T_L$. Si su rayo deja $e$ puntos fuera,
$b_x\ge e/(s+1)$, tomando $s+1$ como cota de las masas buenas.
Por el §1 todos los $b_x$ tienden uniformemente a infinito.
Por tanto $|H|=o(m)$ y salvo $O(1)$ puntos está en un mismo rayo,
pues fuera de un rayo de más de la mitad del tamaño total todos
los $b_x$ son de orden al menos lineal. Si no hay tal rayo,
$|H|=O(1)$. Para $q_j=o(m)$ no hay excepciones. La diferencia
ahora se obtiene sumando $1_{w_L\ge j+2}-e_L$ en las rectas
buenas. Las pérdidas se acotan por pares de $H$ en distintos rayos.
Esto prueba (5).

Finalmente, si $q_j$ se mantiene acotado, la cola desde $j$ es
decreciente en sentido amplio y convexa, con un cero añadido en
$s$ y luego ceros. En el tablero de un punto no hay pesos de al
menos $j+1$ fuera de $p$, por el mismo argumento con $b_x$ y
$q_j$. Así la cola es suma de las funciones $(w_L-i-1)_+$ para
$i\ge j$. En el ordinario tampoco hay pesos de al menos $j+1$,
pues habríamos cambiado de tablero. Por (3) de ES se obtiene la
misma clase de suma sobre todas las rectas, menos la función lineal
$n-i-1$. Su prolongación en $i=s$ vale a lo sumo cero por el
máximo elegido en §1. Reemplazar ese término por cero mantiene
la convexidad hasta $s$, y añadir más ceros la conserva porque
$q_{s-1}\ge0$. Esto da también la monotonía.

## 4. Cuadrados para las últimas edades

Un cuadrado con las cuatro orillas marcadas conserva sus edades
en cualquier tablero que lo contenga, y cambiar su interior no
modifica las edades externas. Para $1\le a\le b$ consideramos las
cuentas de edades de $a$ a $b$ en tales cuadrados, sin edades
mayores que $b$. Las edades menores que $a$ quedan libres.

**Lema de los cuadrados.** Sea $v$ un vector real de coordenadas
positivas no crecientes en esos índices. Si $t\to\infty$ y vectores
enteros $y$ cumplen $y/t\to v$, para todo término suficientemente
avanzado se puede obtener $y$ por suma de $O(t)$ cuadrados de lados
acotados independientemente del término.

En efecto, tomemos el cono de combinaciones reales no negativas de
los vectores de los cuadrados. Su clausura contiene las proyecciones
de los vectores periódicos de ES, §3, de longitud $b+1$. Para cada
patrón basta copiarlo en cuadrados de lado creciente y marcar las
cuatro orillas. Solo cambia una zona de ancho acotado junto a ellas,
pues las edades periódicas están acotadas por $b$. Dividiendo por
el área se obtiene el vector medio, lo que basta por homogeneidad.
Por (5) de ES la proyección de $[b+1]$ es interior a la clausura.
Además están en ella las proyecciones de todas las barras más
cortas. Descomponiendo $v$ por sus diferencias se obtiene un
múltiplo positivo de la primera proyección más una suma no negativa
de las demás. Así $v$ es interior a la clausura.

Por cada $i$ entre $a$ y $b$ existen dos cuadrados cuyos vectores
difieren en el vector unitario de índice $i$. Se toma el dibujo
de ES, §5, con $j=i$ y una orilla adicional marcada en los cuatro
lados, y se cambia solo el origen del dibujo. Reservemos una
cantidad positiva pequeña de cada uno de estos dos cuadrados por
índice, de modo que al restar sus contribuciones $v$ siga siendo
interior a la clausura. Alrededor del resto elegimos un símplex
pequeño en la clausura con el resto en su interior. Aproximando sus
vértices por puntos del cono, el resto sigue en el interior. Las
expresiones de esos vértices usan solo un conjunto finito de
cuadrados. Sirven también para $y/t$ con la misma reserva, con
coeficientes acotados por convexidad. Multiplicamos por $t$ y
redondeamos hacia abajo. El error queda acotado y se corrige
intercambiando los cuadrados reservados, en cualquier sentido.
Esto prueba el lema.

### Aplicación al sufijo desde $d$

Si $d=s$ no hace falta ningún cuadrado. En otro caso dividimos
las cuentas de índice al menos $d$ en grupos consecutivos.
Separamos al final las acotadas y hacemos que sean constantes
en una subsucesión. Esto es posible por (5). En la parte no
acotada tomamos como escala $t$ la primera cuenta. Si $t$ es de
orden lineal respecto de $m$, por (5) las siguientes son $O(t)$
y los límites tras dividir por $t$ son no crecientes. Si $t=o(m)$,
las siguientes no aumentan desde cierto término, por (5).
Pasamos a subsucesiones para que existan los límites. El primer
grupo termina en el último límite positivo. Repetimos a partir de
la primera cuenta restante que tienda a infinito. Las escalas de
los grupos sucesivos son de orden estrictamente menor, es decir
el cociente de cada una por la anterior tiende a cero. Se hacen a
lo sumo $s$ elecciones.

Construimos desde las edades más altas hacia las menores.
Para el grupo acotado usamos la convexidad del §3. El vector desde
su comienzo es suma entera no negativa de las restricciones de
$(l+1-i)_+$ como función de la edad $i$, con $l$ en el grupo.
Las multiplicidades son las segundas diferencias hacia adelante.
Cada sumando se realiza hasta las edades menores libres por el
triángulo sin marcas $x+y<l$ de ES, §5, con una orilla adicional
marcada. En efecto hay $l+1-i$ celdas de edad $i$ para $1\le i\le l$.

En cada grupo no acotado restamos de sus cuentas lo que ya aportan
los cuadrados elegidos para grupos posteriores. Esto cambia el
vector en $o(t)$ por las escalas y los lados acotados. Aplicamos
el lema de los cuadrados. No altera las edades superiores.
Obtenemos para todo el sufijo $O(m)$ cuadrados de lados acotados.

## 5. Las edades iniciales y la conclusión

Reservemos a la izquierda del tablero una franja de columnas
completas de área $O(m)$ donde quepan los cuadrados. Es posible
porque el área total dividida por $m$ tiende a infinito y ambas
dimensiones son $O(m)$. En detalle, sea $b_0$ una cota fija para
los lados. Cubrimos por cuadrados de lado $b_0$ alineados desde
abajo a la izquierda, reteniendo solo los completos. En cualquier
franja inicial se pierden $O(m)$ celdas, con constante uniforme,
por la estimación de períodos completos de ES, §5. Basta tomar
el primer prefijo cuya área alcance una constante suficientemente
grande por $m$. Se usa un cuadrado completo por dibujo. Marcamos
todo el resto de la franja, sin modificar los dibujos.

Separamos la franja y descontamos sus cuentas de $q$. El tablero
restante sigue siendo un ideal de orden al trasladarlo. Ninguna
celda restante necesita sucesoras de la franja. En ella los
dibujos tienen orillas marcadas y conservan sus edades. Queda por
realizar un histograma $q'$ de longitud $d$ cuya suma es el área
restante. Si $d=1$ basta marcar todo.

Para $d\ge2$ descartemos de $V$ todos los rectángulos de longitud
mayor que $d$. Son $O(m)$, pues cada uno aporta al menos uno en
el índice $d$ cuando $d<s$. Queda $V'$ con
$\|V'-q'\|_\infty=O(m)$. Por (4) y por el límite de la última
cuenta, todas las diferencias $D_j(V')$ para $1\le j\le d$,
incluida $D_d(V')=(d+1)V'_{d-1}$, divididas por $m$ tienden a
infinito.

Se aplican ES, §§4 y 5, en longitud $d$. Para precisar las
constantes, en esos dos apartados se sustituye el parámetro $n$
por $N=\lceil C m\rceil$, con $C$ fijo suficiente para acotar
ambas dimensiones por $N$ y el error por $4dN$. Para reservar
los rectángulos se usa directamente $D_j(V')\ge C_d N/2$ para
todo $j$, válido desde cierto término con la constante de ES.
Los cambios de orígenes dan las cuentas exactas. Así se completó
el tablero, en contradicción con la elección de contraejemplos.
Esto prueba (1) en el sentido del teorema.

La prueba deja abiertos los regímenes con $F/m$ acotado. Por
ejemplo, no resuelve por sí misma el caso sin unitarios.

## 6. Controles

El [programa auxiliar](control_incidencias_sin_cota.py) se ejecuta
con Python 3 y aserciones activas. El [registro](incidencias_sin_cota.log)
comprueba las cuentas de los §§1–3 sobre 4565 expansiones de cuatro
geometrías. Incluye 67 739 pares de puntos, 13 269 elecciones de
punto pesado y 17 586 transversales contadas en los tableros de
un punto. El control de los cuadrados para la cola convexa y de
los cambios de una unidad recorre 476 280 celdas. Estos controles
no sustituyen los argumentos de paso a subsucesiones.
