# Frecuencias por intervalos de edades

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Dos criterios de interioridad

Fijemos $a\ge2$, $B\ge2a-2$. Según
[Interior de rectángulos](INTERIOR_DE_RECTANGULOS_FINITOS.md),
ICRF1, trabajamos en
$$
 E_{a,B}=\{v\in\mathbb R^{B+1}:v_j=(j+1)v_0\ (0\le j<a)\}.
$$
Sea $C_{a,B}$ el cono de combinaciones finitas no negativas de
los histogramas de cuadrados admisibles de separación $a$,
edad máxima $B$ y marco regular de un espesor fijo múltiplo
de $a$ mayor que $2B$. El lado es múltiplo de $a$ y puede
variar. Los lados de cualquier lista finita se pueden igualar
por repetición, multiplicando los histogramas por enteros
positivos. Un cuadro de espesor mayor también sirve para uno
menor.

Llamemos rectángulo al polinomio $R=[p][c]$, donde
$[p]=1+z+\cdots+z^{p-1}$, con $a\le p\le c$ y $p+c\le B+2$.
Definimos $D_j(v)=(j+1)v_{j-1}-jv_j$ para $1\le j\le B+1$,
con $v_{B+1}=0$.

**Lema FPI1.**

1. Si una suma no negativa de rectángulos $v$ satisface
   $D_j(v)>0$ para $a\le j\le B+1$, pertenece al interior de
   $C_{a,B}$ en $E_{a,B}$.
2. Para $a\le A\le B$ sea $\pi$ la proyección a los índices
   $A,\ldots,B$. Si en una suma no negativa de rectángulos
   $v$ hay un sumando con coeficiente positivo, $p\le A$
   y $p+c=B+2$, entonces $\pi v$ está en el interior de
   $\pi C_{a,B}$ en todo el espacio de la proyección.

En cada afirmación basta una lista finita de cuadrados para
la interioridad indicada. En particular, una perturbación
pequeña en el espacio correspondiente sigue perteneciendo al
cono de esa lista.

### Prueba

Para cualquier rectángulo de la definición, la clausura del cono
contiene un entorno de $R$ en $E_{p,p+c-2}$, completado con
ceros. En efecto, ICRF1 da ese entorno en el cono de histogramas
con separación $p$, edad máxima $p+c-2$ y marco de paso $p$.
Para cada uno, repitamos el cuadrado con su marco hasta obtener
lados múltiplos de $a$ arbitrariamente grandes. Se mantienen
las edades. Agreguemos ahora por fuera nuestro marco de paso $a$.
Se conserva la admisibilidad con separación $a$ y el cambio es
de orden a lo sumo el lado. Dividiendo por el número de copias
se obtiene la inclusión en la clausura. Se usa aquí la suma
de marcas de las piezas disjuntas con sus triángulos interiores,
como en DMB, §1, de
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md).

Para el primer punto, todo funcional $w$ no positivo en el cono
y nulo en $v$ ha de anularse en cada sumando con coeficiente
positivo. Por los entornos anteriores, para esos sumandos
$$
               \sum_{i=0}^{p-1}(i+1)w_i=0,\qquad
               w_i=0\quad(p\le i\le p+c-2).                       \tag{1}
$$
Por las frecuencias de un rectángulo, $D_j(R)$ es no negativo
y es positivo exactamente para $p\le j\le p+c-1$.
Así los intervalos $[p,p+c-1]$ de los sumandos cubren
$[a,B+1]$ en los enteros.

Empecemos con uno de extremo izquierdo $a$. Si ya se probó
$w_i=0$ desde $a$ hasta $u<B$, tomemos un intervalo que cubra
$u+2$. Su extremo izquierdo $p$ es a lo sumo $u+2$ y su extremo
derecho menos uno es al menos $u+1$. Si $p\le u+1$ se obtiene
$w_{u+1}=0$ directamente. Si $p=u+2$, se usa la primera igualdad
de (1) restándole la del primer intervalo. También da $w_{u+1}=0$.
Por inducción $w$ se anula en todo $E_{a,B}$, como queríamos.

En el segundo punto el entorno del sumando indicado se proyecta
sobre un entorno de su proyección, ya que $E_{p,B}$ se proyecta
sobreyectivamente para $p\le A$. Las otras proyecciones están
en la clausura y la suma conserva la interioridad.

En ambos casos el interior en la clausura se obtiene ya con
una lista finita. Basta tomar un símplex con el punto en su
interior y vértices en la clausura. Se aproximan los vértices
por combinaciones finitas del cono sin perder la interioridad.
La lista usada en los vértices sirve. Esto prueba FPI1.

## 2. Aplicación al tablero de un punto

Trabajamos con la simplificación ponderada de rango tres y
un punto $p$ como en [Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT,
§2. Consideremos una sucesión de tales datos. Las transversales,
rectas que evitan $p$, tienen masa acotada por $k+2$ con $k$
fijo. La masa de un conjunto es la suma de pesos de sus puntos.
Los rayos son las rectas por $p$ quitando $p$. Trabajamos con
los puntos distintos de $p$. Su masa total es $G$ y la menor
cantidad de ellos fuera de un rayo es $e\to\infty$. Cada peso
de trabajo es a lo sumo $k+1$ y cada punto está en al menos
$e/(k+2)$ transversales, por las parejas con puntos de otros
rayos. En particular la cantidad de puntos de trabajo es de
orden $G$.

Para cada transversal $L$ de pesos $a_1,\ldots,a_l$ y masa $w$
tomemos, en cualquier orden,
$$
 T_L=\sum_{i<l}[a_i][a_{i+1}+\cdots+a_l],\qquad V=\sum_L T_L .
$$
Usaremos la fórmula
$$
       (T_L)_j=(w-j-1)_+-\sum_{x\in L}(a_x-j-1)_+,                 \tag{2}
$$
donde $a_x$ es el peso de $x$. En particular los coeficientes
son positivos exactamente de cero hasta $w-2$. Las cantidades
en una transversal están acotadas en función de $k$.

Supongamos que hay solo $O(1)$ puntos de trabajo de peso menor
que $a\ge2$ y que el número $F_a$ de incidencias de puntos
de peso $a$ con transversales satisface $F_a/G\to\infty$.
Pasando a subsucesiones existe un primer índice $d$ con
$V_d=O(G)$ y $V_j/G\to\infty$ para $j<d$, por el soporte
inicial y la cantidad finita de tipos de sumandos.
Se tiene $2a-1\le d\le k+1$. En efecto, salvo $O(G)$
transversales que tocan pesos menores, las que se cuentan en
$F_a$ tienen masa al menos $2a$. Cada transversal se cuenta
un número acotado de veces.

**Lema FPI2.** Tomando subsucesiones si hace falta se tienen
los siguientes resultados.

1. Con $D=d-1$, hay una suma fija $U$ de rectángulos de lados
   al menos $a$ y grado a lo sumo $D$, interior a $C_{a,D}$ en
   $E_{a,D}$, y enteros $\lambda$ con $\lambda/G\to\infty$,
   tales que
   $$
              V_{\le D}=\lambda U+\sum_R n_R R+O(G),               \tag{3}
   $$
   con $n_R$ enteros no negativos y los mismos límites de lados
   y grado para los tipos $R$.
2. Sean $d\le A\le B\le k$, $t=V_A\to\infty$, $V_{B+1}=o(t)$
   y $V_B/t$ con límite positivo. Si $V_{A,\ldots,B}/t$ tiende a
   $v$, entonces $v$ es interior a $\pi C_{a,B}$ en todo el
   espacio de esas coordenadas.
3. Si $d\le A\le k$ y $V_A=O(1)$, la cola desde $A$ es convexa
   desde cierto término. Es una suma acotada de sucesiones
   $(w-j-1)_+$ para $j\ge A$.

### Prueba para los índices iniciales

El argumento de [Incidencias con dobles](INCIDENCIAS_CON_DOBLES.md),
§2, da $D_j(V)/G\to\infty$ para $a\le j\le d$.
Para $j=d$ basta la definición. Para $a\le j<d$ supongamos
$D_j(V)=O(G)$ en alguna subsucesión. Separemos los puntos de
peso a lo sumo $j$ de los demás. Una transversal que mezcla las
dos clases aporta positivamente a $D_j$, pues tomando primero
un punto ligero, el primer rectángulo tiene lado menor a lo
sumo $j$ y grado al menos $j$. Lo mismo vale para cualquier
transversal que contenga un punto ligero y aporte en el índice
$j$. En estos argumentos la prueba de los signos de $D_j$
vale también para rectángulos de lados menores que $a$.

Solo $O(G)$ transversales serían mixtas. Por $F_a/G\to\infty$
habría más que orden lineal de parejas de la primera clase en
rayos distintos. Por $V_j/G\to\infty$ ocurriría lo mismo en
la segunda clase. Sin embargo habría solo $O(G)$ parejas entre
clases en rayos distintos. Por promedio algún punto de la clase
más numerosa tiene $O(1)$ puntos de la otra clase fuera de su
rayo. La otra clase tendría solo $O(G)$ parejas en rayos
distintos, una contradicción.

Eliminemos de $V$ las transversales que tocan pesos menores
que $a$ y las que aportan a $V_d$. Son $O(G)$. Entre los
tipos restantes de rectángulos, fijado un orden por transversal,
podemos suponer por subsucesiones que cada cantidad es $O(G)$
o que su cociente por $G$ tiende a infinito. Los tipos de la
segunda clase cubren con sus intervalos de positividad de $D_j$
todos los enteros de $a$ a $d$. Tomemos $U$ con una copia de
cada uno de esos tipos y $\lambda$ igual al menor de sus
recuentos. Vale (3) y FPI1 da la interioridad afirmada.

### Prueba para las cuentas posteriores

En la segunda afirmación $t=O(G)$ por el soporte y la cota
de los tipos. Despreciemos primero las transversales de masa
mayor que $B+2$. Son a lo sumo $V_{B+1}=o(t)$.

Sea $X$ el conjunto de puntos de trabajo de peso al menos $A+1$.
Cada transversal que toca $X$ aporta al menos una unidad en
$V_A$, pues su masa es al menos $A+2$. Las incidencias de $X$
son $O(t)$ y $|X|=o(t)$, por la cota inferior en función de $e$.
Salvo posiblemente en un rayo que contenga más de la mitad de
los puntos, cada punto aporta un número de incidencias al menos
proporcional a $G$. Por tanto, salvo $O(1)$ puntos, todos los
de $X$ están en un solo rayo. Si no hay tal rayo son $O(1)$.
De ahí que haya $o(t)$ parejas de $X$ en rayos distintos.

Podemos por tanto despreciar las transversales con al menos
dos puntos en $X$. Si hay uno solo de peso $h$ y el resto
tiene masa menor que $a$, la transversal se determina por ese
punto y uno de los $O(1)$ menores. Son también $o(t)$.
Toda transversal despreciada aporta cantidades acotadas, de
modo que nada de esto cambia el límite.

Quedan dos formas de la proyección de (2) sobre $A,\ldots,B$.
Pongamos $J_w(j)=(w-j-1)_+$ y omitamos las transversales con
$w<A+2$. Por (2) para parejas, en estos índices
$$
             [u][w-u]\quad\text{aporta}\quad J_w-J_{w-u}
             \qquad (u\le A+1).
$$

* Si no hay punto en $X$, se pide $J_w$. Restemos $a$ de $w$
  usando $[a][w-a]$ y continuemos con la masa reducida hasta
  que sea a lo sumo $A+1$, momento en que ya no aporta. Como
  $A\ge2a-1$, en cada paso ambos lados son al menos $a$.
* Si hay uno de peso $h$, se pide $J_w-J_h$. Dividamos $w-h$
  en partes de tamaños de $a$ a $2a-1$, posible por $w-h\ge a$.
  Cada parte $u$ cumple $u\le A$. Restémoslas una por una,
  usando en cada paso el rectángulo de lados $u$ y la masa que
  queda. Esta masa es al menos $h\ge A+1$. La suma telescópica
  da la diferencia indicada.

Así queda en el límite una combinación no negativa de proyecciones
de rectángulos de lados al menos $a$, lado menor a lo sumo $A$
y grado a lo sumo $B$. En efecto solo $O(t)$ transversales
aportan, cada una da una cantidad acotada de rectángulos y
podemos tomar límites en las cantidades divididas por $t$.
Por la hipótesis en el índice $B$ hay un tipo con coeficiente
positivo que alcanza ese índice. El segundo punto de FPI1
concluye la prueba.

Para la tercera afirmación, $V_A$ acotado obliga a que $X$ sea
vacío desde cierto término, por la cota inferior de incidencias.
Por (2) basta sumar los $J_w$ con $w\ge A+2$, que son convexos
y están en cantidad acotada.

## 3. Control

[Programa](control_frecuencias_por_intervalos.py) y
[registro](frecuencias_por_intervalos.log). Se verifican
la propagación de las igualdades de soporte y las identidades
de las proyecciones para parámetros pequeños. Los argumentos
de ambas pruebas son a mano.
