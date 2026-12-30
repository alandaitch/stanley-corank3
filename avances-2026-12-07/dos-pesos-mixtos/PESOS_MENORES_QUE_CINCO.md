# Pesos exteriores menores que cinco con centros de peso cinco

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En la simplificación de un matroide $N$ de rango tres sin lazos
los pesos son las multiplicidades. Los puntos de una recta $A$
se llaman centros. Sean $b_i$ los pesos de los $e$ exteriores,
$a$ su mínimo, $b$ su máximo y $K$ la suma.

**Teorema candidato PMQC1.** Si $a\le4$, basta que haya suficientes
centros de peso cinco en función de $K$ para que el vector $h$
del complejo de independencia de $N^*$ sea una O-sucesión pura.
Se permiten otros centros de pesos arbitrarios y no hay cota
sobre las caídas.

Para $e\le5$ basta [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Para $b\le7$ usamos [Tiras con centros de peso cinco](TIRAS_CON_CENTROS_DE_PESO_CINCO.md),
TCPC2. Como en [Mínimos de uno a tres](MINIMOS_DE_UNO_A_TRES.md),
MUTR, §1, ahora con cinco en lugar de cuatro, podemos pedir que
al menos tres pesos superen cinco y que al menos tres no sean
divisibles por cinco. Se usan SEG1 y EXUR1 de las referencias
de MUTR. En adelante
$$
         e\ge6,\quad b\ge8,\quad K-b\ge12+3a,\quad K\ge23.
$$

Usamos MUTR, §1, con $c=5$, $B=b+3$, $R_t=[5][t]$,
$R=\sum_iR_{b_i}$ y $[s]=1+\dots+z^{s-1}$.
La edad de una celda es la menor distancia subiendo o avanzando
a la derecha hasta una marca. El histograma $q$ cuenta las celdas
por edad. Escribimos
$$
             E_{s,D}=\{q\in\mathbb R^{D+1}:q_j=(j+1)q_0,\ 0\le j<s\}.
$$
Para una pieza de edad máxima a lo sumo $D$, pertenecer a este
espacio equivale a la separación $s$. Cada marca debe tener su
triángulo de predecesoras a distancia menor que $s$ interno y
disjunto de los demás. Incluimos los espacios por ceros en las
edades superiores.

Sea $w$ un funcional real nulo en $R$ y no positivo en los cambios
de las pilas ordinarias con separación $a$ y edad a lo sumo $B$
de [Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX, §2. Se conservan más de $B$ capas ordinarias en ambos
extremos. Las capas ordinarias tienen altura cinco con anchos
$b_i$ y marcas en las esquinas superiores derechas.
Se aplica la regla de inserción de MUTR, §1. Se puede insertar
un número arbitrario de copias de un período vertical entre las
pilas ordinarias y dividir por el número de copias. Los costos
de los dos extremos son acotados. También se pueden usar varios
tramos de alturas crecientes y órdenes distintos, con un número
acotado de contactos horizontales. Usamos igualmente el relleno
de MUTR, §1, de separación $s$ y edad máxima $2s-2$ en cualquier
ancho al menos $s$, para alturas múltiplos de un entero fijo.
Para completar a una altura múltiplo de cinco al final vale el
relleno de TOCX3, §2, con edad máxima $2a-1$.

## 2. Dos colecciones de piezas

Se usan el [certificado](piezas_pesos_menores_que_cinco.txt)
y el [control entero](control_pesos_menores_que_cinco.py).
Escribimos primero el parámetro $t$ y un indicador $g$.
Las líneas de cada pareja $(t,g)$ se usan juntas.

### Sin columna contigua, $g=0$

Hay tres grupos, $t=2,3,4$. La palabra 55 indica dos anchos
cinco y la altura ordinaria es $t$. Siguen máscaras de filas
en hexadecimal, con bit de valor uno a la izquierda y filas de
abajo arriba. El alto es múltiplo de $t$. Se compara el histograma
con bandas ordinarias del mismo alto. Dada inmediatamente encima
la fila inferior ordinaria, con edades $t+3,t+2,\ldots,t-1$
dos veces, se recupera la misma fila abajo. No hay marcas en las
primeras $t-1$ filas de abajo pues la edad inferior es al menos
$t-1$ en cada posición. La separación es $t$ y la cota $t+3$.
La comprobación es la de MUTR, §2. Al insertar el período se usan
bandas ordinarias del mismo tipo para preparar la fila superior
externa.

Los cambios generan el grupo de todos los vectores enteros de
área cero en $E_{t,t+3}$. Su cono es todo el espacio real de esos
cambios. Para $t=1$ obtenemos lo mismo en ancho diez mediante
PET2 de [Pulsos](PULSOS_EN_LA_TIRA.md), con alturas cinco y
cinco, como en MUTR, §2.

### Con columna contigua, $6\le g\le8$

Aquí $1\le t\le4$. La altura ordinaria es cinco. En cada línea
se compara con una columna de ancho $t$ y una o dos de ancho
cinco. La columna contigua a la derecha tiene ancho $g$ y marcas
ordinarias cada cinco filas. El caso $g=8$ sirve para cualquier
ancho mayor. Desde el borde se necesitan al menos ocho pasos para
usar una marca de esa columna, y todas las edades verificadas
están acotadas por ocho. Trabajamos sin columnas a la izquierda.

Si después de $t,g$ aparece una palabra de cifras, son los anchos
de la comparación en orden de izquierda a derecha. Luego vienen
las máscaras con el convenio anterior. El retorno se calcula
como antes con las edades ordinarias de esos anchos y la columna
contigua a la derecha. En el borde externo de la derecha, en la
fila de índice $j$ desde abajo y desde cero, la primera celda de
la columna contigua tiene edad $g+3-(j\bmod5)$.

Con la letra C se usa un cilindro de separación uno.
El entero siguiente $h$ es su altura y las demás entradas son
máscaras de columnas en decimal, de derecha a izquierda y con
el bit de valor uno abajo. Se repiten cinco períodos para tener
también un período de la columna contigua. Según el ancho sea
seis u once, se compara con una columna de ancho uno y una o
dos de ancho cinco. En cada columna se usan las distancias
directas a la derecha y las marcas propias, propagándolas hacia
abajo en dos vueltas al cilindro. Una vuelta completa basta
para consultar todos los orígenes de un camino vertical mínimo.
Al repetir el patrón se puede cerrar arriba con filas marcadas,
pues $t=1$. Solo se alteran a lo sumo ocho filas del patrón.

En todos los retornos la fila de arriba, al tener edad mínima
al menos $t-1$, no aporta edades menores que $t$ en el período.
Por eso los empates calculados implican triángulos internos y
disjuntos. Tampoco los aporta la vecina a la derecha.
Para cada $t,g$ de esta segunda colección, los cambios generan
como cono todo el espacio de área cero en $E_{t,8}$.
No usaremos generación del retículo en esta colección.

### Comprobación exacta

Para cambios en $E_{t,D}$ de suma cero bastan las coordenadas
$0,t,\ldots,D-1$. Las omitidas se recuperan con coeficientes
enteros. El programa comprueba rango completo y que, al completar
una lista de dimensión menos uno con otro cambio, los determinantes
son todos cero o toman ambos signos. Verifica también máximo común
divisor uno de los menores máximos para $g=0$. Es el criterio de
MUTR, §2. Hay 106 piezas con 28 365 celdas contando los cinco
períodos en las líneas C.

## 3. Dos opciones de arranque

Como en MUTR elegimos seis pesos incluyendo un mínimo y al menos
tres de cada uno de los tipos del §1. Para este paso se reemplaza
cada peso mayor que cinco por su representante entre seis y diez
módulo cinco. El control recorre las 2 594 listas de seis pesos
reducidos con esas condiciones. En 2 478 hay una sublista de
suma $W\ge10$ divisible por cinco que contiene algún $t\le4$.
En las otras 116 hay al menos dos pesos divisibles por cinco.
Basta que las condiciones persistan al volver a los pesos reales,
lo que vale porque solo aumentan en múltiplos de cinco.

### Primera opción

Usamos la primera colección del §2 en el ancho $W$ de la sublista,
con todos los índices elegidos a la derecha. Es el argumento
de MUTR, §3, con anchos cinco en vez de cuatro.
Por cada $M=W/5$ capas de altura cinco, en ese ancho se ponen
bandas en intervalos de ancho cinco, una banda de altura $s$ por
índice elegido de peso $s$. En alturas múltiplos comunes juntamos
todas las bandas de cada índice. El contacto de la izquierda
está protegido por el primer ancho cinco, pues desde el borde
contiguo de las capas no elegidas bastan cuatro pasos verticales.

Las sustituciones de la primera colección se hacen en el tramo
de altura ordinaria $t$, en sus últimas diez columnas.
Si $W\ge15$ la columna de ancho cinco que las precede está
protegida por los $t$ pasos mínimos de salida hacia las marcas
sustituidas y esa columna protege el resto. Si $W=10$ tomamos
ese tramo en el extremo izquierdo y lo seguimos por un peso de
al menos $t+3$. Se puede hacer porque para $t\le3$ queda un peso
de al menos seis afuera y para $t=4$ queda el máximo de al menos
ocho afuera. Con esto las edades en el período no se acortan.

Por la regla de inserción, el cono del §2 fuerza que $w$ sea
múltiplo del área en $E_{t,t+3}$. Como en MUTR, §3, comparando
los tramos ordinarios de cada altura con los de las otras alturas
del grupo, todos los productos elegidos tienen el mismo valor
por celda. Para esa comparación se usan las bandas en el extremo
derecho. El valor por celda es el del múltiplo anterior.

### Segunda opción

Elegimos dos pesos $5d,5f$ divisibles por cinco.
En su ancho $5M$ con $M=d+f$, colocándolos a la derecha,
la valoración por celda de $R_{5d},R_{5f}$ es la misma por
intercambio de bandas ordinarias. Sea $\nu$ ese valor.
Afirmamos que $w(R_5)=25\nu$.

En efecto, en ese ancho todo bloque de separación cinco, edad
máxima $5\max(d,f)+3$ y edad a lo sumo cuatro en su fila superior
puede usarse en lugar de las bandas elegidas por apilamiento y
altura común. Esto da valor no positivo para el funcional $w$
menos $\nu$ veces el área. Dicho funcional se anula en las dos
bandas y por [Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
PLAR, §2, se anula en $[5]^2$, pues $M\ge\max(d,f)+1$.
La identidad (1) de PLAR es trivial si $d=f=1$.

Por tanto en la cuenta de $w$ podemos reemplazar las dos columnas
elegidas por $M$ columnas de ancho cinco con la misma altura
ordinaria cinco. Conservamos el valor total cero. Para estos
tramos tomamos $t=a$, un índice de peso $a$ y una o dos de las
columnas de ancho cinco. Los colocamos a la izquierda seguidos
de un peso de al menos seis de los índices no elegidos.
Este existe por los tres grandes. El resto va detrás en el orden
que se quiera. Aplicamos la segunda colección del §2, truncando
el ancho contiguo en ocho para elegir el certificado. Cada
línea puede usar su propio orden. El valor de cada cambio es
no positivo por inserción. Por el cono se obtiene que $w$ es
múltiplo del área en $E_{a,8}$. Como $R_5$ pertenece a ese
espacio, el valor por celda correspondiente es $\nu$, compartido
por los dos índices elegidos y el mínimo.

### Anulación

En ambos casos la masa de los índices con el mismo valor por
celda es al menos diez. Aplicamos RMEX, §4, con $u=t$ y el
ancho de relleno $L$ entre $t$ y $t+4$ dejando $K-L$ múltiplo
de cinco. Basta el relleno del §1 y $L\le8<10$.
El valor por celda es cero y $w(R_{b_i})=0$ para todo $i$.
Si $a<t$ volvemos a la primera colección del §2 con el mínimo
$a$ en lugar de $t$, usando a la derecha ancho diez con una
columna protectora de ancho cinco y altura $a$ a su izquierda.
El resto izquierdo de ancho $K-15$ tiene relleno de separación
$t$ y edad máxima $2t-2$. Conserva valor cero y sus empates,
pues las marcas nuevas distan al menos cinco pasos de su borde.
Es MUTR, §4, usando $a$ pasos para proteger la columna inmediata.
Por tanto en todos los casos
$$
                 w|_{E_{a,a+3}}=0,\qquad w(R_b)=0 .                \tag{1}
$$

## 4. Edades altas

Podemos usar bloques a la derecha con separación $a$, edad a
lo sumo $B$ y edad en la fila superior a lo sumo $a-1$ dejando
al menos ancho $a$ para relleno a la izquierda. Su valor es no
positivo por apilamiento, el relleno del §1 y (1).
Sirven también rectángulos con marca de esquina, apilados en su
propio ancho y con las mismas cotas salvo la de la fila superior.

### $a=1,2$

Usamos como en MUTR, §4,
$$
              R_b=[a][b+5-a]+[5-a][b]-[5-a][a].
$$
El producto restado tiene valor cero por (1), y los dos sumados
tienen valor no positivo. Se anula $[a][b+5-a]$.
Con $a=1$ basta PET2 en todo el ancho con dos alturas $b+4$
pues $K\ge b+5$. Para $a=2$ usamos la argumentación de
[Reservas por configuraciones](RESERVAS_POR_CONFIGURACIONES.md),
RPC2, §2, con dos alturas $4,b+3$ y el mayor ancho par que deja
al menos dos columnas para el relleno. Es al menos $b+5$ y los
valores de $[2][4]$ y $[2][b+3]$ son cero por (1) y la identidad.
Se obtiene la anulación de $w$ en $E_{a,B}$.

### Dos recortes para $a=3,4$

Primero conseguiremos en ambos casos
$$
                            w([a][b])=0.                            \tag{2}
$$
Como en RMEX, §5, pondremos en el extremo derecho una pieza
de separación $a$ con el mismo histograma sobre la edad $a+3$
que el polinomio $2R_b-[a][b]$. Escribamos $d=5-a$ y $H=b+a$.

* Para $a=3$ tomamos ancho once. Las marcas son
  $(3,3),(6,5),(11,3),(11,H)$ en coordenadas desde uno.
  En ancho cuatro, filas seis a $H$, se usan alturas tres y
  cuatro de suma $b-2$, posible desde seis.
  Por encima de $H$ agregamos quince filas con anchos tres,
  tres y cinco. En los dos primeros se ponen alturas cinco,
  en el último alturas tres. Cada rectángulo añadido tiene
  marca en la esquina superior derecha.
* Para $a=4$ tomamos ancho catorce. Las marcas son
  $(5,4),(9,5),(14,4),(14,H)$. En las ocho primeras columnas
  por encima de la fila cinco hasta $H+36$ se usan dos anchos
  cuatro y alturas cuatro y cinco, comenzando con cuatro.
  Esto es posible pues después de la primera banda quedan
  $H+27$ filas. Se marca la esquina superior derecha en cada
  rectángulo. En las últimas seis columnas encima de $H$
  se ponen seis piezas de seis por seis con marcas locales
  $(4,4),(6,6)$.

En los dos casos los triángulos de las cuatro marcas son internos
y disjuntos por las separaciones horizontales y verticales.
Los añadidos tienen sus triángulos en sus propios rectángulos.
En las $a$ filas de abajo se alcanza alguna de las tres primeras
marcas en a lo sumo $a+3$ pasos. Para $a=3$ las filas cuatro y
cinco hasta la abscisa seis alcanzan la segunda marca en a lo
sumo seis pasos. Para $a=4$ la fila cinco hasta la abscisa nueve
alcanza la segunda marca en a lo sumo siete, salvo $(1,5)$ que
usa $(4,9)$. Los rectángulos añadidos también tienen edades
a lo sumo $a+3$.

Queda el rectángulo de ancho $p=10-a$ en el extremo derecho
desde la fila $a+1$ hasta $H$, salvo un cuadrado de lado $d$
en su esquina inferior izquierda. Allí, fuera del recorte,
se usa la marca de altura $H$. Para $a=3$ la primera marca
alcanzable por encima en abscisa seis tiene suma $H+11$.
Para $a=4$ todas las marcas alcanzables por encima tienen suma
al menos $H+14$. No afecta apilar copias, aunque algunas edades
bajas se acorten. El histograma de la región alta es
$$
       [p][b]-z^{p+b-2d}[d]^2=2R_b-[a][b]-z^a[d]^2 .
$$
El último término tiene grado $p-2\le a+3$.
Por los empates y (1), la pila tiene el valor de $2R_b-[a][b]$
por copia. Este valor es no positivo y $w(R_b)=0$.
El rectángulo de ancho $a$ y altura $b$ da la otra desigualdad
para (2).

### Anulación final

Tomamos el mayor ancho $aM$ que deja al menos $a$ para el
relleno izquierdo. Con $a=4$ se tiene
$M\ge\max(3,\lfloor b/4\rfloor+1)$. El lema CACR2 de
[Cilindros de ancho corto](CILINDROS_DE_ANCHO_CORTO.md) se aplica
por (1) y (2), pues $[4]^2$ ya tiene valor cero.
Da la anulación en $E_{4,b+2}$. La edad $b+3$ queda resuelta
por el último coeficiente uno de $R_b$.

Para $a=3$ se tiene $M\ge\max(5,\lfloor b/3\rfloor+1)$.
Por [Pulsos de ternas](PULSOS_DE_TERNAS.md), PTNA, §§2–6,
con alturas $3,b$, valen las hipótesis por (1) y (2).
El funcional se anula en $E_{3,b+1}$. Faltan dos edades.
Escribamos $x=w_{b+2}$ e $y=w_{b+3}$.
El producto $R_b$ impone $2x+y=0$ y el rectángulo de ancho
tres y altura $b+1$ da $x\le0$. La pieza larga de PTNA, §5,
para $J=b+3\ge11$ tiene últimas cuentas tres y dos.
Su valor es no positivo, con relleno izquierdo como antes,
así que $3x+2y\le0$. Esto da $x=y=0$.
Queda demostrada la anulación en $E_{a,B}$ en todos los casos.

## 5. Retículo y conclusión

Con $a=1$ se usan las diferencias de RMEX, §7.
Con $2\le a\le4$ se procede como en MUTR, §5.
Insertamos períodos de la primera colección del §2 en el ancho
diez del extremo izquierdo con parámetro $a$, entre sus bandas
ordinarias, a más de $B$ filas de los extremos.
A la derecha hay una columna contigua de ancho siete y altura
$a$ repetida, luego relleno en $K-17\ge6$ columnas.
Las alturas totales pueden tomarse múltiplos comunes.
En el ancho diez la edad es a lo sumo $a+3\le7$, y no se acorta
por la columna contigua. Esta tiene edad a lo sumo $a+5\le9$.
Los retornos de la fila inferior mantienen iguales las cuentas
de abajo. Así se generan los cambios enteros hasta $a+3$.
Para cada $a+4\le j\le B$ se usa en el ancho $a$ derecho una
altura $j-a+2$ más alturas $a,a+1$ hasta un alto suficientemente
grande múltiplo de $a$, frente al relleno de alturas $a$.
Se protege arriba y abajo y se completa a la izquierda con
edad máxima $2a-2$ como en MUTR, §5. Queda diferencia uno en
$j$ y cero por encima. Se puede completar a una altura total
múltiplo de cinco.

La eliminación descendente genera todo el retículo y se pasa al
monoide por RMEX, §7. El lema TOCX3 de
[Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md)
da el resultado. $\square$

## 6. Reproducción

Los períodos se buscaron por retornos de filas, y los cilindros
por optimización de las columnas en altura fija. El certificado
basta para reproducir la prueba. Además de las verificaciones de
los §§2 y 3 se comprueban como control auxiliar las piezas del
§4 para $8\le b\le200$ con dos copias apiladas.
El [registro](pesos_menores_que_cinco.log) se reproduce con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_pesos_menores_que_cinco.py | diff - pesos_menores_que_cinco.log
~~~
