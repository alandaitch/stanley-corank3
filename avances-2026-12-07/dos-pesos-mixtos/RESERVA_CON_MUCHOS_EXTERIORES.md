# Reserva con muchos exteriores de pesos arbitrarios

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. Tomamos los puntos
de la simplificación con sus multiplicidades como pesos.
Dada una recta $A$, llamamos centros a sus puntos. Sean
$b_1,\ldots,b_e$ los pesos de los exteriores, $b$ su máximo
y $K$ su suma.

**Teorema candidato RMEX1.** Para cada entero $c\ge1$ existe
$E(c)$ tal que si $e\ge E(c)$ y hay suficientes centros de
peso $c$, el vector $h$ del complejo de independencia de $N^*$
es una O-sucesión pura. La cantidad de centros suficiente depende
solo de $K,c$. El umbral $E(c)$ es independiente de los pesos
exteriores, incluso del máximo. Los demás centros pueden tener
pesos arbitrarios. No hay cota sobre la cantidad de caídas.

La novedad es separar los dos umbrales. No se obtiene una cota
de centros independiente de $K$. Tampoco se resuelve el caso
de pocos exteriores.

El caso $c=1$ está en [Pulsos](PULSOS_EN_LA_TIRA.md), PET1.
Si $c\ge b$ aplicamos [Tapas](TAPAS_ENTRE_GRUPOS.md), TEG1.
En adelante $2\le c<b$, $e\ge6$,
$$
               a=\min(c,\min b_i),\qquad B=c+b-2 .
$$
Usamos [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md),
TOCX3. Este lema es a mano. Una capa ordinaria tiene ancho $K$,
partes de anchos $b_i$ en algún orden fijo y alto $c$, con las
esquinas superiores derechas marcadas. Su histograma es
$$
             R=\sum_i [c][b_i],\qquad [s]=1+\dots+z^{s-1}.
$$
La edad mide la distancia mínima a una marca avanzando arriba
o a la derecha. Escribimos $E_{s,t}$ para el espacio de
histogramas reales hasta la edad $t$ con $q_j=(j+1)q_0$ para
$j<s$. Lo incluimos por ceros en las coordenadas posteriores.
Llamamos separación $s$ a la condición de que los triángulos
de predecesoras a distancia menor que $s$ sean internos y
disjuntos. En un rectángulo de edad máxima $t$ equivale a
pertenecer a $E_{s,t}$. Usaremos
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB.

Por TOCX3 basta realizar cualquier cambio entero fijo de suma
cero en $E_{a,B}$ dentro de una pila suficientemente alta de
capas ordinarias, con edad a lo sumo $B$, dejando tantas capas
intactas como se quiera en ambos extremos.

## 2. El funcional que hay que anular

Consideremos sustituciones de pilas de capas por marcaciones
con separación $a$ y la misma cota $B$, que conserven más de
$B$ capas ordinarias en cada extremo. Al concatenarlas se suman
los cambios de histograma. En efecto, la llegada a otra pieza
solo podría afectar las últimas $B$ filas, donde la marcación
es ordinaria con los mismos cortes que en la pieza siguiente.

Sea $w$ un funcional no positivo en todos esos cambios.
Restando un múltiplo del área podemos suponer que $w(R)=0$.
Mostraremos que $w$ se anula en $E_{a,B}$.
En toda la prueba se usan límites con $K,c$ y los pesos fijados.

### Regla de inserción

Se pueden insertar tramos de altura arbitrariamente grande con
separación $a$ y edad a lo sumo $B$ entre las dos pilas de
extremo. Para completar a un múltiplo de $c$ se agrega arriba
un relleno de altura acotada con separación $a$ y edad a lo sumo
$2a-2$. Para $a\ge2$ usamos DMB1, posible si $K$ es suficientemente
grande según $a$. Para $a=1$ se marca todo.
La unión conserva los triángulos y la cota, aunque se acorten
algunas edades. Solo se afectan las últimas $B$ filas en cada
contacto horizontal. Por tanto, si el histograma del tramo es
$nQ+O(1)$ para $n$ arbitrariamente grande, entonces $w(Q)\le0$.
También basta que su valor sea $n w(Q)+O(1)$.
Los contactos verticales entre columnas del mismo tramo se deben
verificar aparte.

Recordamos dos consecuencias.

* Si un rectángulo tan alto como se quiera se forma apilando
  un mismo bloque de [Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
  PLAR, con separación $s\ge a$, sus copias conservan sus cuentas.
  Esto usa la edad a lo sumo $s-1$ en su fila superior.
* Supongamos que $w$ se anula en $E_{s,2s-2}$ para algún
  $a\le s\le c$. Podemos entonces poner a la derecha un rectángulo
  de altura creciente, dejando a su izquierda un ancho al menos
  $N(s)$ de DMB1. Si en ese rectángulo ninguna marca está en las
  primeras $s-1$ columnas, el relleno izquierdo con separación $s$
  y edad máxima $2s-2$ sigue teniendo valor cero. En efecto sus
  propias edades pueden acortarse, pero ninguna marca de la derecha
  aporta una edad menor que $s$ en el relleno. Para $s=1$ usamos
  $N(1)=1$. La porción derecha nunca consulta la izquierda.

## 3. Obtener una primera anulación

Para $e$ suficientemente grande según $c$ podemos elegir un orden
tal que haya algún $u$ entre $a$ y $c$ para el cual
$$
                    w|_{E_{u,c+u-2}}=0 .                           \tag{1}
$$
El orden se elige con los pesos antes de conocer el funcional.

### Muchos pesos desde $c$

Tomemos entre los pesos al menos $c$ una cantidad suficientemente
grande, múltiplo de $c$, de un mismo residuo módulo $c$.
Esto se puede hacer si hay suficientes de esos pesos, por haber
solo $c$ residuos. La suma de los elegidos es $Mc$. Con $l,d$
el mínimo y máximo elegidos, su cantidad se puede pedir bastante
grande para que
$$
                     M\ge C(c)l,\qquad M\ge\lfloor d/c\rfloor+1 ,
$$
pues cada peso aporta al menos $l$ y además de $d$ hay otro
peso de al menos $c$. Aquí $C$ es la constante de PLAR1.

Colocamos los elegidos a la derecha del tablero. En ellos usamos
intervalos de ancho $c$, con bandas de alturas $b_i$ para los
índices elegidos. Por cada $M$ capas de la pila original ponemos
una banda por elegido. Se usa la altura $Mc$ y se tienen exactamente
los mismos histogramas. A la izquierda se mantienen los rectángulos
originales. Su borde derecho llega a una marca en a lo sumo $c-1$
pasos verticales, mientras que usar una marca de la derecha
requiere al menos $c$ pasos desde el borde.

Sea $Q$ cualquier bloque de PLAR en el ancho derecho, con separación
$c$ y edad máxima $c+d-2$. Podemos sustituir las bandas de un
índice elegido por copias de $Q$ en alturas múltiples comunes,
dejando las demás bandas intactas, pues se apilan con suma exacta
de cuentas y el contacto con la izquierda se conserva.
Si $Q$ tiene altura $H$ y el índice peso $t$, la regla de inserción
aplicada a estas sustituciones repetidas implica
$$
                    \frac{w(Q)}H\le \frac{M w([c][t])}t .
$$
En esta fórmula identificamos una pieza con su histograma.
El máximo de la izquierda se alcanza con la banda ordinaria de
altura $t$ y por tanto es el mismo para todos los elegidos.
Restamos localmente un múltiplo del área para anularlo.
PLAR1 con $a$ de ese lema igual a $c$ anula el funcional local
en $E_{c,c+d-2}$.

Falta comprobar que el múltiplo local del área es cero.
Lo haremos en el §4 para ambas alternativas.

### Muchos pesos menores que $c$

En la otra alternativa hay suficientes copias de un mismo
$u<c$, pues solo hay $c-1$ posibilidades. Ponemos un grupo de
ellas en el extremo izquierdo, seguido de un índice de peso $b$.
Sea $P$ el lado común de las piezas de
[Interior de rectángulos](INTERIOR_DE_RECTANGULOS_FINITOS.md),
ICRF1, para $u,c$ si $u\ge2$. Elegimos $P/u$ copias.
Repetimos verticalmente uno cualquiera de los cuadrados en
ese ancho. No se altera su histograma por el marco regular
y el primer ancho contiguo $b>c$. En detalle, el marco derecho
consiste en cuadrados de lado $u$ cuyo extremo derecho llega
a una marca en a lo sumo $u-1$ pasos. El borde exterior de la
primera columna vecina está a $b$ pasos del borde del cuadrado.
Tomamos la altura múltiplo de $P$ y de $c$.
La izquierda reemplaza a las capas de esas copias de $u$.
Por la regla de inserción la valoración por celda en cada pieza
es a lo sumo la de $[u][c]$. Como esta distribución es interior
por ICRF1, el funcional en $E_{u,c+u-2}$ es múltiplo del área.

Si $u=1$ elegimos $c+1$ copias. Usamos PET2 con las dos alturas
iguales a $c$ y pulsos repetidos de ambos signos para
$1\le j\le c-1$. La izquierda tiene edad máxima $c-1$ y la
primera columna adyacente protege como antes. Se puede comenzar
con la fila marcada o la banda que prescribe PET2 y completar
a múltiplo de $c$ con filas marcadas por encima. Esto agrega
un costo acotado. Resulta $w(z^j-1)=0$, la misma conclusión.

## 4. De la valoración por celda al valor cero

En ambos casos del §3 sea $\mu$ el valor por celda sobre
$E_{u,c+u-2}$, con $u=c$ en la primera alternativa.
En esa primera alternativa vale el mismo precio por celda
para todos los productos elegidos, incluso por encima de
$c+u-2$. En la segunda vale para todos los índices de peso $u$.
Esos índices que ya tienen precio $\mu$ suman masa $S$ tan
grande como se quiera según $c$. En la primera alternativa
se piden suficientes desde la elección inicial.
El relleno DMB1 en ancho $K$ y separación $u$ implica
$\mu\le0$ por inserción.

Tomemos $L$ con
$$
                N(u)\le L<N(u)+c,\qquad c\mid K-L.
$$
Para cada exterior de peso $t$ llenamos $K-L$ columnas a la
derecha con intervalos de ancho $c$ y rectángulos de altura $t$
marcando las esquinas superiores derechas. A la izquierda se
usa el relleno de separación $u$. Incluso si $t<u$ las marcas
derechas distan al menos $c$ del borde izquierdo exterior.
El relleno conserva su valoración por celda por la misma razón
del §2. Las marcas de la derecha tienen separación al menos $a$.
Así para cada $t$,
$$
           (K-L)\frac{w([c][t])}{ct}+L\mu\le0.                    \tag{2}
$$
Sumando con los pesos y usando la igualdad de precio para los
índices de masa $S$ resulta
$$
             0=w(R)/c\le \mu S-\mu\frac{L(K-S)}{K-L}
                              =\mu\frac{K(S-L)}{K-L}.
$$
Basta pedir $S>N(u)+c$. Se tiene $\mu=0$, lo que da (1).
Por (2) y $w(R)=0$ resulta además
$$
                         w([c][b_i])=0\quad\text{para todo }i .     \tag{3}
$$

## 5. Subir la separación a $c$

Queremos anular $w$ en $E_{c,B}$. Si $u=c$ ya sabemos que
$w([c]^2)=0$. Supongamos ahora $u<c$. Para $b$ suficientemente
grande según $c$ demostraremos
$$
                              w([u][b])=0.                         \tag{4}
$$
Todo rectángulo de ancho $p\ge u$, altura $h\ge u$ y
$p+h-2\le B$, con $p\le K-N(u)$, satisface $w([p][h])\le0$.
En efecto lo repetimos en el extremo derecho uno sobre otro
con las marcas de esquina, y aplicamos (1) y el §2 a la izquierda.
En particular $w([u][b])\le0$.

### Cuando $2u\le c$

Usamos la identidad
$$
              [c][b]=[u][b]+[c-u][b+u]-[c-u][u].
$$
Los dos primeros productos a la derecha tienen valor no positivo
y el último valor cero por (1). Por (3) esto da (4).

### Cuando $u<c<2u$

Escribamos $d=c-u$, $p=2c-u$ y $H=b+u$.
Daremos una pieza cuya parte por encima de la edad $c+u-2$
es la de
$$
                     2[c][b]-[u][b].                              \tag{5}
$$
Su separación es $u$. Colocada a la derecha con el relleno
del §2 a la izquierda implica que (5) tiene valor no positivo,
por (1). Así (3) da nuevamente (4).

En un ancho $2u+c$ tomemos coordenadas desde uno. La región
alta es el rectángulo
$$
                  [2u-d+1,2u+c]\times[u+1,H],
$$
de ancho $p$ y altura $b$, con un recorte inferior izquierdo
de $d$ por $d$. Las cuatro marcas básicas son
$$
            (u,u),\quad(2u,c),\quad(2u+c,u),\quad(2u+c,H).
$$
Se completa a la izquierda de la región alta en el ancho
$2u-d$ desde la fila $c+1$ hasta $H$. Se usa el relleno de
TOCX3, §2, con separación $u$ y edad máxima $2u-1$.
Su altura $b-d$ es suficiente para $b$ grande según $c$.
Por encima de $H$ ponemos rectángulos de anchos $u,u,c$ y
alturas $c,c,u$, respectivamente, con las marcas de esquina.
Sobre cada uno de ellos usamos relleno de TOCX3 hasta una
altura total común suficientemente grande.

Las primeras marcas tienen triángulos internos disjuntos.
La de abscisa $2u$ alcanza solo desde abscisa $u+1$ en su
triángulo y la diferencia horizontal con la tercera es $c$.
Cada uno de los demás triángulos queda dentro de su pieza.
En la base hasta la altura $u$ se usan las tres primeras
marcas en los anchos respectivos $u,u,c$, con edad a lo sumo
$c+u-2$. Entre las alturas $u+1$ y $c$ y hasta la abscisa $2u$
se usa la segunda marca y basta la misma cota.
Las otras partes de relleno también la satisfacen.
En la región alta sin el recorte las distancias son exactamente
las que da la cuarta marca. En efecto las dos marcas de encima
que se pueden alcanzar tienen suma de coordenadas al menos
$2u+c+H$, y las del relleno posterior también. En las dos
columnas de ancho $u$ sus nuevas marcas suben al menos $u$
filas y en el ancho $c$ la primera nueva marca tiene abscisa
al menos $3u$ y altura al menos $H+2u$.
La cota sigue valiendo al apilar verticalmente copias si se
ha elegido suficiente altura sobre $H$. En las partes de bajo
valor de edad pueden darse acortamientos sin afectar (1).

El histograma de la región alta sin el recorte es
$[p][b]-z^{p+b-2d}[d]^2$.
Al multiplicarlo por $(1-z)^2$ da
$$
                   1-z^p-z^b-z^{u+b}+2z^{c+b}.
$$
La diferencia con el numerador de (5) es
$-z^p+2z^c-z^u=-z^u(1-z^d)^2$.
Luego los histogramas difieren por $-z^u[d]^2$ de grado
$p-2\le c+u-2$. Esto prueba la afirmación. El histograma de
cada pila completa en ese ancho tiene separación $u$, al igual
que el histograma formal obtenido sumando (5) por cada pieza.
Por eso la diferencia, apoyada hasta $c+u-2$, se anula en $w$.

### De (4) al cuadrado de lado $c$

Para $2\le u<c$ aplicamos PLAR1 en el ancho $uM$ mayor posible
con resto izquierdo al menos $N(u)$. Para toda pieza auxiliar
de PLAR con separación $u$ y edad a lo sumo $b+u-2$ se cumple la
no positividad por (1), apilando copias y rellenando la izquierda.
Tomamos alturas $c,b$, de valor cero por (1) y (4).
Las desigualdades
$$
                  M\ge C(u)c,\qquad M\ge\lfloor b/u\rfloor+1
$$
se cumplen para $e$ suficientemente grande según $c$, pues
$K-b\ge e-1$. Se anula entonces $w$ hasta $b+u-2$ en el espacio
de separación $u$. Para $u=1$ se obtiene lo mismo usando PET2
en el ancho $K$ con alturas $b,b$. Por (4) y las repeticiones
de ambos signos se anulan $w(z^j-1)$ para $1\le j\le b-1$
y $w([b])$. Se usa $K\ge b+1$.

Basta pedir $b\ge2c$ además de la cota para el recorte.
Con ello se anula $w$ en $E_{c,2c-2}$.
También teníamos esa anulación si $u=c$.
Aplicamos otra vez PLAR1, ahora con separación $c$, alturas
$c,b$ y el mayor ancho múltiplo de $c$ que deje espacio al
menos $N(c)$ a la izquierda. El relleno en esa izquierda tiene
valor cero. Las cotas de ancho se cumplen por la misma razón.
Resulta la anulación en $E_{c,B}$.

### Los máximos acotados

Si $b$ no llegó al umbral anterior, hay finitos pares $c,b$
para cada $c$ fijo. Podemos pedir $K$ suficientemente grande
según ese par. Aplicamos ICRF1 con parámetros $c,b$.
En el ancho $K$ podemos repetir los cuadrados de lado $P$
horizontalmente dejando un ancho entre $N(c)$ y $N(c)+P-1$
que se llena con DMB1. Los cuadrados tienen marco regular de
espesor mayor que $2B$. Al repetir verticalmente los cuadrados
no sufren acortamientos, por el marco y la separación del relleno.
Solo el relleno, de ancho acotado, puede sufrirlos y sigue en
$E_{c,2c-2}$.

Por la regla de inserción la valoración de cada cuadrado es a
lo sumo $O_{c,b}(1/K)$ si se normaliza a uno la norma de $w$
sobre $E_{c,B}$. Esto se sigue dividiendo por el número de copias
porque el aporte del relleno por altura $P$ es acotado.
Si la restricción no fuera cero para $K$ arbitrariamente grandes,
una subsucesión normalizada daría un funcional no nulo y no
positivo sobre la lista finita de ICRF1, nulo en $[c][b]$
por (3). Esto contradice la interioridad.
Queda así probada la anulación en $E_{c,B}$ en todos los casos.

## 6. Volver a la separación mínima

Si $a<c$ se tiene $w([a][c])=0$ por (3). Para $a\ge2$ repetimos
la argumentación de los máximos acotados con $a,c$ en lugar
de $c,b$, lo que solo exige una cota para $K$ en función de $c$.
Resulta la anulación en $E_{a,c+a-2}$. Para $a=1$ basta PET2
en ancho $K$ con alturas $c,c$. Como $c+a-2\ge c-1$, ambos
espacios $E_{a,c+a-2}$ y $E_{c,B}$ juntos generan $E_{a,B}$.
Se ha probado la anulación requerida.

## 7. Generación entera

La anulación de todos los funcionales del §2 implica que el cono
de los cambios es todo el espacio real en $E_{a,B}$ de suma cero.
En efecto, todo funcional en ese espacio se prolonga al espacio
ambiente y admite la normalización del §2. En la esfera dual
de norma uno cada dirección da valor positivo en algún cambio.
Por compacidad bastan finitos cambios. Por separación su cono
es todo el espacio.

El grupo generado por las sustituciones contiene las diferencias
de dos marcaciones en un mismo espacio auxiliar si ambas se
pueden insertar como en el §2 con las mismas protecciones.
Para $a\ge2$ usamos primero
[Cambios en cuadrados](CAMBIOS_EN_CUADRADOS_FINITOS.md) hasta
$2a-1$. Se pueden insertar sus cuadrados de lado fijo en una
franja de ancho $K$, rellenando el resto con DMB1. Se pide el
lado suficientemente grande y $K$ suficientemente grande para
dejar un ancho de relleno al menos $N(a)$. Los marcos conservan
las diferencias, aun tras completar la altura como en el §2.
Se genera todo el retículo hasta $2a-1$.

Para cada $2a\le j\le B$ comparamos en el ancho $a$ del extremo
derecho una banda de altura $j-a+2$ más bandas de alturas $a,a+1$
hasta una altura común grande múltiplo de $a$, con un relleno
ordinario de alturas $a$. La izquierda se llena en ambos casos
por DMB1. En el extremo derecho los histogramas son exactos,
porque desde cada fila superior bastan $a-1$ pasos y todas
las partes tienen separación $a$. A la izquierda solo pueden
cambiar edades hasta $2a-2$. Por debajo de la franja insertamos
una protección de ancho completo de altura mayor que $B$ con
separación $a$ y edades hasta $2a-2$ por DMB1, igual en ambas
opciones. Por encima se completa la altura de la misma forma.
Por tanto la diferencia es uno en $j$ y cero por encima.

Para $a=1$ usamos este último argumento para cada $1\le j\le B$
con una banda de altura $j+1$ en ancho uno y las demás celdas
del espacio auxiliar marcadas. Así en todos los casos se genera
el grupo requerido por eliminación descendente.

Completamos la lista finita del cono con los cambios usados para
el grupo. El opuesto de cada generador es una combinación racional
no negativa de estos generadores por factibilidad lineal racional.
Al quitar denominadores y agregar copias del propio generador
se obtiene su opuesto en el monoide. Todo cambio entero de suma
cero en $E_{a,B}$ se obtiene por concatenación. Se pueden agregar
tantas capas ordinarias como se quiera en los extremos.
TOCX3 da la conclusión.

Todos los requisitos sobre $e$ fueron cotas inferiores en función
de $c$. Las de ancho usaron $K\ge e$ y $K-b\ge e-1$, incluso para
$b$ arbitrariamente grande. La altura de pila necesaria puede
depender de la lista exterior. Para $K$ fijo solo hay finitas
listas. Esto prueba RMEX1. $\square$

## 8. Comprobaciones

El [control auxiliar](control_reserva_con_muchos_exteriores.py)
verifica la parte de edades altas y las separaciones en el recorte
del §5, la relación de histogramas usada allí y ejemplos del
paso de generación de edades altas del §7. También comprueba la
estimación del §4 para anchos finitos. Estos cálculos no intervienen
en la prueba. El [registro](reserva_con_muchos_exteriores.log)
se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_reserva_con_muchos_exteriores.py | diff - reserva_con_muchos_exteriores.log
~~~
