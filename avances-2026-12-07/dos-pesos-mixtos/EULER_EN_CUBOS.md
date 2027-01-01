# Ensayo de Euler en cubos y rigidez de las orientaciones

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Un ensayo local en todo rango

Use las definiciones de [Tipos en todo rango](TIPOS_EN_TODO_RANGO.md), §2.
Una celda tiene una parte no vacía $A_i$ por fila y dimensión
$d=\sum_i(|A_i|-1)$. Es el producto de los símplices de sus partes.
Los vértices de esa celda son las tuplas de $\prod_i A_i$.
Un complejo es **inducido por sus vértices** si contiene todo producto
cuyos vértices le pertenecen. Una restricción por listas limita en
cada fila los elementos permitidos.
La condición de Euler pide característica de Euler uno en toda
restricción por listas no vacía.
Contamos cada celda con signo $(-1)^d$.

**Teorema candidato EUCBX1.** En cualquier número $r\ge1$ de filas,
para un complejo finito inducido por sus vértices, basta comprobar
la condición de Euler en las restricciones con una o dos letras
permitidas por fila.

Una fila con dos letras da un segmento y una de una letra da un punto.
Por eso los productos del ensayo son cubos, de dimensión a lo sumo $r$.
Para $r$ fijo el número de listas por ensayar es polinómico en la
cantidad de letras. Si se parte de una colección de productos que ya
es un complejo, se debe comprobar por separado que es inducido por
sus vértices. Esta última condición es necesaria por la primera parte
de la prueba de TTRGX2.

### 1.1. Olvidar una fila

En un complejo $X$ de al menos dos filas elija una de ellas.
Para un producto $B$ en las restantes sea $M_X(B)$ el conjunto de letras
$e$ que admiten la celda $(\{e\},B)$.
Llame $\pi X$ al complejo formado por los $B$ con $M_X(B)\ne\varnothing$.
Si $X$ es inducido por sus vértices, todas las partes posibles en la
fila elegida sobre $B$ son exactamente los subconjuntos no vacíos de
$M_X(B)$. La suma alternada sobre esas partes vale uno cuando las hay,
luego
$$
                       \chi(X)=\chi(\pi X).
$$
Si $X$ cumple la condición de Euler, es inducido por sus vértices.
La proyección también cumple la condición porque conmuta con las
restricciones en las filas conservadas y respeta el vacío.
Por tanto $\pi X$ también es inducido por sus vértices.

### 1.2. Dos secciones

En un complejo con la condición de Euler distinga una fila y dos letras
$a,b$ de ella. Las secciones $X_a,X_b$ son los complejos en las demás filas
obtenidos fijando la primera parte a $\{a\}$ o $\{b\}$.
Ambos cumplen la condición de Euler.
Para olvidar otra fila afirmamos que, para todo producto $B$ de las
filas que quedan,
$$
               M_{X_a}(B),\ M_{X_b}(B)\quad
               \text{son comparables por inclusión}.                 \tag{1}
$$
Se permite que no quede ninguna fila en $B$.
En ese caso $B$ es un producto vacío de dimensión cero.

Si no se cumple (1), elija $p$ en el primer conjunto pero no en el
segundo y $q$ en el segundo pero no en el primero.
Use las listas $\{a,b\},\{p,q\}$ y las de $B$.
Para cada cara $D$ de $B$, incluido el propio $B$,
la restricción a esas dos listas y a las partes de $D$ contiene las
dos diagonales $(\{a\},\{p\},D)$ y $(\{b\},\{q\},D)$.
Por tanto su característica es uno.
Sea $g(D)$ la suma de signos de las dos primeras filas
sobre las celdas que tienen exactamente $D$ en las demás.
Entonces
$$
          \sum_{C\text{ cara de }D}(-1)^{d(C)}g(C)=1 .
$$
Estas ecuaciones determinan $g$ por dimensión, pues el coeficiente de
$g(D)$ es una unidad. La solución constante uno sirve porque cada
producto de símplices tiene característica uno.
Pero en $D=B$ solo están las dos diagonales, sin ninguna de las
dos combinaciones cruzadas. Así $g(B)=2$, contradicción.

### 1.3. Intersección de secciones

Suponga dada una fila de índices $a$ con secciones $X_a$ en $s\ge1$
filas restantes. Suponga que las restricciones a una o dos letras de
la fila de índices cumplen la condición de Euler para todas las listas
restantes. No suponemos el resultado para más letras simultáneas.

Para cualquier conjunto no vacío $A$ de índices tales que todos los
$X_a$, $a\in A$, sean no vacíos, se tiene
$$
        \bigcap_{a\in A} X_a\ne\varnothing,\qquad
        \chi\left(\bigcap_{a\in A}X_a\right)=1.                       \tag{2}
$$

En una sola fila restante, por (1) los conjuntos de letras de las
secciones están anidados. La intersección es el símplice del menor.
Si $s\ge2$, olvide una de las $s$ filas.
Por (1) los conjuntos $M_{X_a}(B)$ están anidados para cada $B$.
Si todos son no vacíos tienen una letra común.
Por tanto
$$
               \pi\left(\bigcap_{a\in A} X_a\right)
                    =\bigcap_{a\in A}\pi X_a .
$$
Las secciones proyectadas cumplen las mismas hipótesis en $s-1$ filas
porque la proyección conmuta con limitar la fila de índices y se aplica
el §1.1 a cada restricción de una o dos letras.
Por inducción el miembro derecho es no vacío de característica uno.
La intersección antes de proyectar es inducida por sus vértices porque
cada $X_a$ lo es. Por el §1.1 conserva su característica y se obtiene (2).

### 1.4. Conclusión

Con una fila el complejo es vacío o un símplice. En otro caso, si el
ensayo del enunciado no bastara, elija una restricción no vacía de
característica distinta de uno con el mínimo total de letras permitidas.
Alguna fila tiene al menos tres letras. Úsela como fila de índices.
Sus restricciones a una o dos letras cumplen la hipótesis del §1.3 por
minimalidad. Sea $M$ la lista de índices con sección no vacía.
Puesto que el complejo es inducido por sus vértices, las celdas con
primera parte exacta $A$ corresponden a la intersección de las
secciones de índices de $A$. Luego su característica total es
$$
        \sum_{\varnothing\ne A\subseteq M}(-1)^{|A|-1}
             \chi\left(\bigcap_{a\in A}X_a\right)
          =\sum_{\varnothing\ne A\subseteq M}(-1)^{|A|-1}=1.
$$
Esto contradice la elección de la restricción y prueba EUCBX1. $\square$

## 2. Los patrones prohibidos en tres filas

**Corolario candidato EUCBX2.**
En tres filas y para complejos inducidos por vértices, la condición
de Euler equivale a excluir los siguientes patrones de vértices
en todas las listas indicadas, permitiendo permutar las filas.

* En un producto $2\times2\times1$, exactamente dos vértices opuestos.
* En un producto $2\times2\times2$, exactamente dos vértices opuestos,
  o bien todos salvo dos vértices opuestos.

Los patrones de dos vértices tienen característica dos.
El último da un hexágono sin relleno, de característica cero.
Para probar la suficiencia quedan los cubos tridimensionales por EUCBX1.
Los cuadrados sin la pareja prohibida ya cumplen la condición.
En un cubo con algunos vértices presentes y otros ausentes, tanto los
presentes como los ausentes inducen grafos conexos sobre sus respectivas
aristas. En efecto dos vértices del mismo tipo a distancia dos tienen
un vecino común de ese tipo por la regla del cuadrado.
Dos componentes distintas exigirían entonces que cada pareja que las
cruce estuviese formada por antípodas. Solo cabrían dos vértices de
ese tipo y serían opuestos, lo que está prohibido.

Dibuje el grafo de los presentes en la esfera formada por la frontera del
cubo. Cada cuadrado con todos sus vértices presentes aporta una región
complementaria en su interior.
Los demás interiores de cuadrados pueden unirse dentro del complemento
del grafo a un vértice ausente de su respectivo cuadrado.
Toda arista no incluida tiene por lo menos un extremo ausente.
Como los ausentes son conexos, queda una única región adicional.
La fórmula de Euler del grafo conexo da por ello
$v-e+f=1$, donde $f$ cuenta los cuadrados completos.
Este es el valor pedido. El cubo lleno tiene característica uno
por separado. $\square$

## 3. Qué ocurre al orientar las bases

Una aplicación posible de TTRGX2 consiste en buscar productos cuyos
números de celdas por dimensión sean los coeficientes de $H(1+t)$,
con $H$ el polinomio $h$ de los independientes del dual de una matroide.
Así, al volver a $t$ e igualar las variables de TTRGX2 se obtiene $H$.
La pureza queda asegurada si las celdas maximales tienen una dimensión común.
Se podría intentar tomar como vértices las bases en algún orden de sus puntos
y permitir varias letras de una misma etiqueta en cada fila.

**Teorema candidato EUCBX3.**
Sea $N$ una matroide sin lazos de rango tres sobre $m$ puntos etiquetados
por $E$. Defina $T(S)$ como en [TTRGX1](TIPOS_EN_TODO_RANGO.md).
Tome un complejo de productos en tres filas con una etiqueta de $E$ por letra.
Se permiten etiquetas repetidas. Pida lo siguiente.

1. Cada vértice da una base al olvidar el orden de sus tres etiquetas,
   y esta aplicación de los vértices a las bases es biyectiva.
2. La cantidad de aristas es al menos $\sum_{S\subseteq E,\ |S|=4}T(S)$.
3. La cantidad de celdas de dimensión $m-3$ es al menos $T(E)$.

Entonces $N$ admite un tipo universal. No se supone la condición de Euler,
ni que el complejo sea inducido por vértices o puro.
Los umbrales son los coeficientes de grado uno y de grado $m-3$
respectivamente de $H(1+t)$ por la identidad del §4 de TTRGX1.

**Demostración.** En una celda no puede repetirse una etiqueta en
filas distintas porque un vértice tendría esa etiqueta dos veces.
Tampoco dentro de una fila, pues al cambiar una de las dos letras por
la otra quedarían dos vértices para una sola base.
Así cada celda usa etiquetas distintas y tiene dimensión a lo sumo $m-3$.
Cada celda de dimensión $m-3$ usa todas las etiquetas y da una coloración
por las tres filas. Todas sus transversales son bases.
Las coloraciones obtenidas son distintas porque sus vértices quedan
determinados por sus bases y los vértices determinan la celda.

Para $S$ de cuatro puntos y de rango tres, tome el grafo cuyos vértices
son las bases contenidas en $S$ y cuyas aristas son las del complejo
de soporte $S$. Dos vértices adyacentes coinciden en los colores de
sus dos etiquetas compartidas.
El grafo es un bosque. En efecto, si hubiera un ciclo simple,
cada punto de $S$ quedaría omitido en a lo sumo un vértice del ciclo.
Los vértices que lo contienen forman un conjunto conexo a lo largo
del ciclo, luego le dan un color constante.
Cada pareja de $S$ aparece en algún vértice del ciclo, pues se omite
un punto distinto en cada vértice y hay al menos tres vértices.
Se tendrían cuatro colores distintos, imposible.
Si hay $k$ bases en $S$, el número de aristas es a lo sumo
$k-1=T(S)$. En rango menor tanto el número de aristas como $T(S)$
valen cero. El punto 2 obliga a que cada uno de esos bosques de
rango pleno sea un árbol.

Suponga que hay un ciclo de cambios de color entre dos coloraciones
obtenidas de celdas de dimensión $m-3$.
Un ciclo de longitud tres daría dos órdenes de la misma base,
imposible. Ante un ciclo de longitud dos entre $i,j$, si hay un punto
que conserva el tercer color $k$, se llega a la misma contradicción.
Sin ese punto, hay una flecha que entra en $k$ y otra que sale de él.
Si usan colores distintos entre $i,j$, se completa un ciclo de longitud
tres con una de las flechas originales.
De otro modo, las cuatro flechas forman dos ciclos de longitud dos
con un color común, digamos $i$.

Restrinja a los cuatro puntos que dan esas flechas.
Cada coloración repite $i$ y usa una vez los otros dos colores.
Los puntos repetidos en una son los dos no repetidos en la otra.
Por las caras de las dos celdas se obtienen dos aristas disjuntas
que cubren los cuatro posibles vértices del grafo sobre esos puntos.
Ninguna de las cuatro etiquetas conserva su color. Una arista entre los dos pares exigiría
colores iguales en las dos etiquetas compartidas.
Esto contradice la conexión ya demostrada.

Las coloraciones de las celdas de dimensión $m-3$ son por tanto admisibles.
Por [ICOLX2](INDEPENDENCIA_DE_COLORACIONES.md) no superan $T(E)$
y por el punto 3 alcanzan ese cardinal.
TTRGX1 da la universalidad. $\square$

En particular, en un plano proyectivo finito completo este procedimiento
es imposible por [Triángulos en planos](TRIANGULOS_EN_PLANOS.md).
Esto no impide buscar complejos con etiquetas abstractas y solamente
los recuentos por dimensión.

**Extensión mediante ORDBX1.**
En cualquier rango $r$, si se invoca [Orden de las bases](ORDEN_DE_LAS_BASES.md),
bastan los puntos 1 y 2 de EUCBX3, tomando $r$ filas, bases de $r$ puntos
y soportes de aristas de $r+1$ puntos.
En efecto, las aristas de soporte $S$ dan de nuevo un bosque.
En un ciclo de longitud al menos tres cada etiqueta de $S$ tendría
un color fijo y cada pareja estaría en algún vértice del ciclo,
imposible con $r+1$ etiquetas y $r$ colores.
Para $k$ bases en $S$ de rango pleno se mantiene $T(S)=k-1$.
Por tanto el umbral de aristas obliga a que todos esos bosques sean conexos.
Las aristas verifican coincidencia de colores en las etiquetas compartidas,
luego están en los grafos locales de ORDBX1 y estos también son conexos.
El teorema citado da el tipo universal.
La prueba directa de EUCBX3 con el tercer supuesto no usa ORDBX1.

## 4. Controles

El [programa](euler_en_cubos.py) verifica la clasificación de los
256 subconjuntos de vértices del cubo tridimensional.
En el [registro](euler_en_cubos.log), 120 fallan en un cuadrado y
otros ocho en el cubo entero. Los 128 restantes cumplen la condición.

Para EUCBX1 recorre todas las posibilidades en los siguientes tamaños,
agrupando las permutaciones de la primera fila.
Se filtran las secciones individuales y las parejas que cumplen Euler
en todas las listas. En los sistemas supervivientes se controlan las listas
que permiten tres o más letras de la primera fila.

| Tamaños | Sistemas posibles | Supervivientes | Listas adicionales por representantes |
|---|---:|---:|---:|
| $3,2,2$ | 4096 | 956 | 2052 |
| $4,2,2$ | 65 536 | 6428 | 25 605 |
| $3,3,2$ | 262 144 | 14 200 | 60 060 |
| $3,2,2,2$ | 16 777 216 | 157 634 | 785 160 |

En $3,3,2$, comprobar todas las listas en cada pareja equivale
al ensayo binario por el control anterior de $3,2,2$ tras permutar filas.
Lo mismo vale para las secciones individuales con la dimensión unitaria.

Para EUCBX3 se ensayan las $6^k$ orientaciones de $k$ bases en cuatro
puntos, para $k=2,3,4$, fijado el conjunto de puntos omitidos.
Se verifica que el grafo sin duplicados de letras es un bosque.
Con duplicados solo podrían faltar más aristas.
Además se recorren las parejas de coloraciones incompatibles para
cuatro, cinco y seis puntos y se comprueba la existencia del testigo
de tres o cuatro puntos de la prueba.
Los controles no intervienen en las demostraciones.

~~~sh
python3 -B euler_en_cubos.py | diff - euler_en_cubos.log
~~~
