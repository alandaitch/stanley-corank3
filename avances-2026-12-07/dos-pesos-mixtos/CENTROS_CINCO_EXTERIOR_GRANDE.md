# Centros de peso cinco con exterior de peso al menos cinco

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y casos iniciales

Sea $N$ un matroide de rango tres sin lazos. Trabajamos con
su simplificación y las multiplicidades como pesos.
Fijemos una recta $A$ de centros. Los demás puntos son los
$e$ exteriores, con pesos $b_i$, suma $K$ y máximo $b$.

**Teorema candidato CCEG1.** Si todos los $b_i$ son al menos
cinco y hay suficientes centros de peso cinco, el vector $h$
de independientes de $N^*$ es una O-sucesión pura.
La cantidad suficiente depende solo de $K$.
No se limita el peso de los demás centros ni la cantidad de caídas.

Por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
y [Tiras con centros de peso cinco](TIRAS_CON_CENTROS_DE_PESO_CINCO.md),
TCPC2, podemos suponer $e\ge6$ y $b\ge8$.
Por [Excepciones](EXCEPCIONES_EN_UNA_RECTA.md), EXUR1, suponemos
al menos tres pesos no múltiplos de cinco. Así
$$
                         K\ge35,\qquad K-b\ge25 .
$$

Usaremos [Cilindros de ancho corto](CILINDROS_DE_ANCHO_CORTO.md),
CACR, y [Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX, con $c=5$. Ponemos $[t]=1+z+\cdots+z^{t-1}$,
$R_t=[5][t]$, $R=\sum_i R_{b_i}$, $B=b+3$ y
$$
 E_{5,D}=\{q\in\mathbb R^{D+1}: q_j=(j+1)q_0\quad(0\le j<5)\}.
$$
Una marcación de celdas tiene separación cinco si los triángulos
de predecesoras de las marcas a distancia menor que cinco son
internos y disjuntos. Las edades miden las distancias mínimas
a una marca subiendo o avanzando hacia la derecha. Para edad
máxima $D$ la separación equivale a pertenecer el histograma
a $E_{5,D}$. Incluimos por ceros los histogramas cuando
crece la cota. Escribimos $|q|$ para la suma de coeficientes.

## 2. El caso de pesos $x,x,x,x,2x,3x$

Si $x>5$ no es múltiplo de cinco, esta lista admite una prueba
directa. Usamos el tablero de
[Dos bloques de columnas](DOS_BLOQUES_DE_COLUMNAS.md), DBCO,
con reserva de centros simples de peso cinco.
Cada lista de base $d$ por centro no simple o recta libre
divide los exteriores en grupos. Una recta libre forma su
propio grupo y los demás índices son grupos unitarios.
Un exterior pide un rectángulo de su ancho con altura $d$ más
la suma de pesos de los exteriores posteriores de su grupo.
Se puede permutar la asignación de alturas dentro del bloque
de columnas de ancho $x$.

Colocamos primero las dos columnas grandes y luego las cuatro
de ancho $x$. Llamamos $F$ a la única lista en que los dos
grandes están juntos, y la procesamos al final.
El orden usual de los grandes será $2x,3x$.
Si en una lista distinta de $F$ el de peso $2x$ tiene a los
cuatro pequeños en su grupo, usamos el orden $3x,2x$.
Llamemos $P,Q$ a los grandes en el orden elegido.

En una lista distinta de $F$ sean $i,j$ los números de pequeños
en los grupos respectivos de $P,Q$. Las primeras alturas por
encima de la base $d$ son $ix,jx$.
En el orden usual se tiene $i-j\le3$.
En el inverso $i\le1$ en todas las listas, pues cada pareja de
pequeños ya está con el grande de peso $2x$ en la lista indicada.
Así al cruzar entre grandes el descenso en incrementos nunca
supera el ancho de $Q$. La igualdad solo puede darse con
$i=3,j=0$ en el orden usual, en a lo sumo una lista.
La procesamos primero si existe.
También pedimos procesar primero una lista con $j=4$ si existe.
Estas exigencias no entran en conflicto, pues dos grupos
distintos con al menos tres de los cuatro pequeños repetirían
alguna pareja.

En el bloque final ponemos primero los incrementos de los
$j$ pequeños de $Q$ en orden decreciente,
$(j-1)x,\ldots,0$, y los demás en orden no decreciente.
Antes de la lista, igualamos los residuos módulo cinco de
las primeras $j$ alturas alcanzadas de ese bloque con el de $Q$,
por [Intercambiar alturas](INTERCAMBIAR_ALTURAS.md), IAL, §3.
Puede compensarse la suma en una de las demás columnas del
bloque si $j<4$. Si $j=4$ ya había igualdad por ser la primera
lista. Las columnas grandes solo usan rectángulos ordinarios
de altura cinco durante estos ajustes.

Antes de $F$, si hay $h$ pequeños junto con $P,Q$ en su grupo,
cada grande ha recibido en total $(4-h)x$ de incrementos además
de las bases de lista. Por tanto sus alturas alcanzadas son
congruentes. En $F$ elegimos los primeros $h$ pequeños y ajustamos
sus residuos de la misma manera, ahora a la clase común.
Si $h=4$ solo hay una lista y no hay ajuste.
Los primeros incrementos, escribiendo $b_Q$ para el peso de $Q$,
son $b_Q+hx,hx,(h-1)x,\ldots,0$. Los demás se ordenan como antes.

Elevamos las alturas antes de cada lista con rectángulos
ordinarios a bases no crecientes con caídas sucesivas menores
que cinco. Si el incremento baja exactamente el ancho derecho,
las bases se han hecho iguales por la coincidencia de residuos.
En toda otra caída de incremento queda un margen de al menos
$x>5$. Así no bajan las sumas de coordenadas de las esquinas.
Los contactos son los de DBCO, §3. Los intercambios en el
bloque final están protegidos a su izquierda pues las marcas
distan al menos $x$ pasos horizontales del borde de $Q$.

Por la cuenta de parejas cada grande ya tiene el residuo final
correcto y el bloque de pequeños la suma correcta. IAL completa
el ajuste y DBCO, §4, da la reserva suficiente y el cierre.
En la cota de altura de las operaciones se puede usar $3x$
en lugar del mayor ancho de DBCO. Esto termina este caso.

## 3. Conseguir valor no negativo en el cuadrado

Sea $w$ un funcional no positivo en las sustituciones de
RMEX, §2, con $w(R)=0$. Usamos separación cinco y edad
máxima $B$, preservando más de $B$ capas ordinarias en los
extremos. La regla de inserción de RMEX vale ya por el relleno
de [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), TOCX,
§2, con edad máxima nueve. En particular podemos insertar
tramos de ancho $K$ con histograma $nQ+O(1)$ y concluir
$w(Q)\le0$ haciendo crecer $n$. Se admite cualquier orden
de los pesos dentro de un tramo completo.
Un bloque en ancho múltiplo de cinco tiene la separación
indicada y edad a lo sumo cuatro en la fila superior,
además de la cota de edad que se especifique.
Se apila sin acortamientos.

Pongamos $\mu=\max_i w(R_{b_i})/(5b_i)\ge0$.
Para una parte de índices cuya suma de pesos sea $5M$,
reemplazamos su contribución en el extremo derecho por bandas
de ancho $5M$ con intervalos de ancho cinco, altura $t$
y marcas en las esquinas superiores derechas.
Sirve cualquier $5\le t\le b$. También podemos usar cualquier
bloque en ese ancho de edad máxima $B$. La izquierda conserva
los productos restantes porque desde su borde usa a lo sumo
cuatro pasos verticales frente a cinco horizontales.
Por inserción, como en CACR, §4, al comparar con las bandas
de altura de un peso que alcanza $\mu$, los pesos elegidos
tienen todos precio por celda $\mu$.
Todo bloque de ese ancho tiene precio por celda a lo sumo $\mu$.

Sea $W_t=w(R_t)-5t\mu$. Tomemos $5M$ la mayor suma parcial
divisible por cinco, permitiendo cualquier subconjunto.
Si hay algún peso múltiplo de cinco, todos los pesos de este
tipo están en el subconjunto máximo y hay al menos dos índices
en él. En efecto, si solo hay un múltiplo, entre los cinco o más
restantes hay una parte no vacía de suma múltiplo de cinco,
por dos sumas parciales congruentes.
Aplicamos [Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
PLAR, §2, con altura máxima $d$ igual al mayor peso elegido,
pues $5M>d$ y $W_d=0$. Resulta
$$
                        W_{5i}=iW_5\qquad(5i\le d).
$$
Luego $W_5=0$ por el múltiplo elegido.

Si no hay múltiplos de cinco, cada peso participa en alguna
parte de suma divisible por cinco. En efecto, los subconjuntos
de cualesquiera cuatro de los demás dan los cinco residuos.
Al agregar cada uno la cantidad de residuos crece mientras
no se tengan todos, porque la traslación por cualquier residuo
no nulo genera el grupo. Por tanto $5M>b$, todos los pesos
tienen precio $\mu$, $\mu=0$ y la igualdad anterior vale
hasta $d=b$. Falta probar $W_5=0$ también en esta situación,
fuera de los casos ya resueltos directamente.

### Listas para el período

Sirve una lista de pesos disponibles $p_1,\ldots,p_n$ con
repeticiones permitidas, $n\ge2$, y una segunda lista
$q_1,\ldots,q_n$ de múltiplos de cinco entre cinco y $b$
tales que
$$
 \sum p_i=5+\sum q_i<5M,\qquad
          0\le\sum_{i=1}^j(p_i-q_i)\le5\quad (1\le j\le n).        \tag{1}
$$
En el intervalo extremo derecho de ancho cinco usamos marcas
en el borde derecho con saltos cíclicos $q_i$ desde cero,
leyendo las filas de arriba abajo. El intervalo contiguo de
la izquierda tiene edades de borde
$$
               (5,\ldots,p_1-1),\quad
               (0,\ldots,p_i-1)\quad (2\le i\le n)
$$
como lista cíclica, marcando los ceros.
Su comienzo usa la marca de la derecha. Cada otra marca
derecha cae en una edad a lo sumo cinco por (1).
En efecto tras el salto $q_j$ con $j<n$ está entre cero
y cinco posiciones después del inicio de la parte $j+1$.

Para el siguiente intervalo de la izquierda trasladamos el
comienzo al primer cero, acortamos allí la parte de longitud
$p_2$ suprimiendo sus cinco edades iniciales y usamos el
resto de las partes en orden cíclico, acabando en la parte
completa de longitud $p_1$. Así cada comienzo de parte
anterior salvo el primer cero coincide con una edad cinco
de la lista nueva, pues la correspondiente parte completa
empieza cinco posiciones antes. Repetimos hacia la izquierda.
La recurrencia de PLAR, §2, se cumple en todos los reinicios
y entre ellos. Los saltos entre marcas propias son al menos
cinco y la edad de borde es menor que $b$.
Con la entrada y salida de PLAR, §2, el valor por período
es no positivo, lo que da
$$
       0\ge \sum_i W_{q_i}+(M-1)\left(\sum_i W_{p_i}-W_5\right)
         =\left(\frac{\sum_i p_i}{5}-M\right)W_5 .
$$
Por (1) y $W_5\le0$ se concluye $W_5=0$.

### Elección aritmética

Suponemos tres valores de pesos distintos, pues el caso
de uno o dos ya se sigue de IAL o DBCO1.
Tomamos seis índices con al menos tres valores distintos.
Sea $p$ su mínimo. Las reglas siguientes dan (1)
cuando la suma de los pesos usados es estrictamente menor
que $5M$.

* Dos pesos de residuos opuestos sirven redondeando ambos
  hacia abajo al múltiplo de cinco.
* Si hay un múltiplo de cinco entre $p$ y $b$,
  sirven cinco copias de $p$. Se eligen los redondeos hacia
  arriba o abajo de modo que las diferencias parciales sean
  los residuos de $jp$ entre cero y cuatro para $1\le j<5$
  y cinco al final.
* Para pesos $x,y$ de residuos $r,2r$ respectivamente con
  $1\le r\le4$ sirven $x,y,y$ si hay un múltiplo de cinco entre
  su mínimo y $b$. Si la suma de los residuos es cinco se
  redondean todos hacia abajo. Si es diez se pone en segundo
  lugar un mínimo y solo este se redondea hacia arriba.
  El primer y segundo residuo suman al menos cinco, de modo
  que las diferencias parciales son las requeridas.

Si $5M>5p$ usamos la segunda regla o, si no hay ese múltiplo,
la primera. En efecto en este último caso hay tres residuos
distintos, luego dos opuestos, y su suma de pesos es a lo sumo
$2(p+3)<5p$.
Podemos suponer $5M\le5p$ y que hay un múltiplo entre $p$ y $b$
salvo que ya se aplique la primera regla. Para justificar esta
última reducción, entre los seis índices siempre hay una parte
de al menos cuatro con suma divisible por cinco, como muestra
el recuento siguiente. Por tanto $5M\ge4p>2(p+3)$.

Entre seis residuos no nulos, o bien hay una parte de al menos
cinco con suma cero módulo cinco, o hay cuatro de suma cero
con un par de opuestos, o la lista es una de las siguientes
salvo multiplicar por un residuo no nulo y reordenar.
$$
     (1,1,1,1,2,2),\qquad(1,1,1,2,2,2),\qquad(1,1,1,1,2,3).
$$
El control recorre las 84 listas no decrecientes.
El primer caso daría $5M>5p$ porque una parte de cinco no
puede tener todos los pesos iguales. El segundo da la primera
regla. En los restantes tenemos cuatro de residuos $r,r,r,2r$.

Llamemos $x,y$ a los menores pesos de las clases respectivas
$r,2r$ en esos seis índices. Si $y<2x$, entonces
$x+2y<3x+y\le5M$. Se aplica la tercera regla si hay un
múltiplo entre $\min(x,y)$ y $b$.
Si no lo hay y $p<\min(x,y)$, el peso $p$ debe ser el de
clase $3r$ en la última lista. En ese caso $p+y<3x+y$ y
sirve la primera regla. Si $p=\min(x,y)$ ya habíamos tratado
la falta de múltiplo.

Finalmente $y\ge2x$ da $5M\ge3x+y\ge5x\ge5p$.
Solo puede haber igualdades. Todos los pesos de las dos
clases son entonces $x,2x$, pues podemos elegir cualquier
terna de la primera clase y cualquiera de la segunda.
Por los tres valores distintos queda la última lista y el
peso $z$ de clase $3r$. Se cumple $2x+z\le5M=5x$.
Si es estricta sirve la primera regla, y si no $z=3x$.

Así los seis pesos son los del §2. Si hay otros índices,
uno más de peso $x$ daría suma $10x$ en los siete.
Si hay otro índice de peso distinto de $x$, sustituimos por
él una de las cuatro copias de $x$ en los seis y repetimos
la argumentación. Hay todavía tres pesos distintos y ninguno
aparece cuatro veces, así que ya no queda el caso del §2.
Fuera de las soluciones directas hemos probado en todos
los casos
$$
                              w(R_5)\ge0 .                         \tag{2}
$$

## 4. Certificado para las edades hasta ocho

Usamos el [certificado](piezas_centros_cinco_exterior_grande.txt)
y el [control](control_centros_cinco_exterior_grande.py).
Las líneas C describen cilindros de ancho $U$ y período vertical
$h$. Tras la letra se dan el representante $k$ de $K$ módulo
cinco entre 35 y 39, el período $h$, dos enteros $t,d$ y
una lista de abscisas separadas por comas para el cierre
superior. Siguen las máscaras hexadecimales de las columnas
de derecha a izquierda en el período, con el bit de valor uno
para la fila de residuo cero, desde abajo.
Agregamos cuatro columnas vacías a la izquierda para obtener
el ancho $U$. Se tiene $U\le k$ y $U\equiv k\bmod5$.

Se cuentan las edades por período buscando las marcas con
abscisa suficiente y tomando el ascenso como residuo entre
cero y $h-1$. Se comprueban la separación cinco y la cota ocho.
Para el cierre finito ponemos cuatro filas vacías abajo,
$nh+d$ filas del cilindro empezando en el residuo $t$ y
cinco filas más, marcando solo en la última de estas las
abscisas dadas. Se comprueban para $n=4$ la separación y
la cota once. Como $h\ge11$, esto basta para todo $n\ge4$.
Las últimas ocho filas antes del cierre y las añadidas arriba
se repiten en coordenadas relativas. Más abajo las celdas del
cilindro tienen su cuenta periódica por la cota ocho.
Las cuatro filas iniciales solo requieren las filas próximas.

A la izquierda se completa hasta $K$ con cuadrados de lado
cinco. Si la altura no es múltiplo de cinco usamos en cada
ancho cinco alturas cinco y seis, con una cantidad acotada de
seises. Las edades de los cuadrados no se acortan por la
separación horizontal de cinco desde el borde. El costo
de los seises es acotado. Así por inserción, para $q$ el
histograma de un período en el cilindro,
$$
                    w(q)+\frac{(K-U)h}{25}w(R_5)\le0 .
$$

En cada una de las cinco listas del certificado tomamos los
vectores de suma cero $25q-UhR_5$, en las cuatro coordenadas
libres $0,5,6,7$ de $E_{5,8}$.
Su cono es todo el espacio, por los determinantes del control.
Por (2) cada vector tiene valor no positivo. Por tanto $w$
es múltiplo de la suma de coeficientes en ese espacio.
La última desigualdad y (2) muestran que el múltiplo es cero.

Como en CACR, §6, en cualquier ancho de cinco a nueve podemos
poner un relleno de separación cinco y edad máxima ocho,
eligiendo alturas múltiplos comunes. Para ancho cinco se
usan cuadrados, y para ancho $5+r$, $1\le r\le4$, rectángulos
de altura $10-r$ con marcas $(5,5)$ y en la esquina superior
derecha. Esto permite a la derecha usar el ancho $5M'$ múltiplo
de cinco mayor posible dejando al menos cinco a la izquierda,
que se rellena con valor cero aun en caso de acortamientos.
Tenemos $5M'\ge K-9>b$. Por inserción para este ancho derecho
$w$ es no positivo en todos los bloques de cota $B$ y en
particular en todos los $R_t$ con $5\le t\le b$. Por $w(R)=0$
se tiene $w(R_b)=0$.

## 5. De las edades ocho a las arbitrarias

Por PLAR, §2, se tiene también $w(R_t)=0$ para $t$ múltiplo
de cinco hasta $b$. Ponemos $t=\min(b,10)$.
Las líneas B del certificado empiezan con la letra y $t$.
Luego se dan las máscaras hexadecimales por filas de abajo
arriba en ancho quince, con el bit de valor uno a la izquierda.
La cantidad de filas es múltiplo de cinco.
Agregamos arriba una banda ordinaria de altura cinco con
marcas en las abscisas cinco, diez y quince de su fila superior.
Se comprueba que son bloques con edad máxima $t+3$ y fila
inferior de edades $8,7,6,5,4$ repetidas tres veces.

Para cada bloque de altura total $H$ y de histograma $q$
calculamos el cambio $q-(3H/5)R_5$. Su valor es no positivo
pues se completa el ancho $5M'$ por la izquierda con cuadrados
ordinarios. Agregando ambos signos de $5R_t-tR_5$ se obtiene
el cono completo en las coordenadas libres $0,5,\ldots,t+2$
de suma cero en $E_{5,t+3}$, por el control. Todas las filas
agregadas tienen valor cero. Se deduce que $w$ se anula en
$E_{5,t+3}$.

Si $b>10$ aplicamos PLAR, §6, con $a=5$ y $t_0=10$.
Precisamos el relleno para los recortes, pues la altura
inicial se ha reducido. En cada grupo $t$ es múltiplo de cinco
y las edades que se usan cumplen
$$
           J_0=t+3,\qquad t+5\le s\le t+8,\qquad H=s+2 .
$$
La pieza en las últimas quince columnas usa las marcas
$(5,6),(10,6),(15,5),(15,H)$ y encima una banda ordinaria de
altura seis. En el ancho nueve de su izquierda, entre las
filas siete y $H$, hay que llenar una altura $s-4$.
En coordenadas locales desde uno usamos las siguientes opciones.

* Para $s=15$ marcamos $(7,7)$ y la esquina superior derecha.
  El cuadrado de lado siete da edad a lo sumo doce y las dos
  franjas restantes llegan a la esquina con la misma cota.
* Para $16\le s\le18$ usamos dos alturas de seis o siete para
  sumar $s-4$. En cada una marcamos $(5,5)$ y la esquina
  superior derecha, con edad a lo sumo nueve.
* Para $s\ge20$ marcamos $(8,8)$ y la esquina superior derecha.
  El cuadrado de lado ocho da edad a lo sumo catorce y las
  dos franjas dan a lo sumo $s-5\le J_0$.

En cada caso las marcas de un mismo rectángulo están separadas
por al menos cinco pasos y los triángulos son internos.
En particular la edad de todo el relleno es a lo sumo $J_0$.
El ancho restante de múltiplo de cinco se completa con alturas
cinco y seis, pues $H+6\ge23$.
Con esas precisiones el argumento de PLAR, §6, se aplica
literalmente. El rectángulo recortado tiene ancho seis,
altura $s-3$ y se le quita la celda inferior izquierda.
El descenso por las sumas segundas anula los coeficientes
hasta el final del grupo. Se obtiene $w|_{E_{5,B}}=0$.

## 6. Generación entera

Por RMEX, §7, lo anterior da el cono real de todos los cambios
de suma cero en $E_{5,B}$. En las líneas B para $t=8$ los
cambios de los propios bloques, sin los dos signos agregados,
tienen índice uno en el retículo hasta once. Para comprobarlo
se toma el máximo común divisor de sus determinantes máximos.
Para las comprobaciones de cono de ambos tipos de línea se
verifica el rango completo y que los determinantes que completan
una elección de una fila menos que la dimensión o son todos
nulos o toman ambos signos. Es el criterio de
[Tiras hasta seis caídas](TIRAS_HASTA_SEIS_CAIDAS.md), §2.

Como en CACR, §6, los cambios de bloques de ancho quince están
en el grupo generado por las sustituciones. Comparamos cada
bloque en el extremo derecho con cuadrados ordinarios de la
misma altura, poniendo una columna ordinaria de ancho cinco a
su izquierda y completando el resto por relleno de TOCX, §2,
tras prolongar hacia arriba la altura común por cuadrados.
La columna inmediata a la izquierda no cambia y la fila
inferior coincide en las dos opciones. La fila superior se
protege con cuadrados por encima. No cambia nada más en la pila.
Para cada $12\le j\le B$ comparamos en el extremo derecho de
ancho cinco una banda de altura $j-3$ con cuadrados ordinarios,
completando con una de altura cinco abajo y alturas cinco y
seis arriba hasta una altura común múltiplo de cinco.
La protección izquierda es la misma. El cambio vale uno en
$j$ y cero por encima. Esto da todo el grupo por eliminación.

La conclusión para el monoide sigue de RMEX, §7, y TOCX3 da
la de CCEG1. $\square$

## 7. Reproducción

Para la prueba se comprueban las 84 listas de residuos, los
25 cilindros con sus cierres de cuatro períodos, los 25 bloques
y los determinantes especificados. Los cilindros tienen en
conjunto 14 353 celdas por período y sus cierres de cuatro
períodos tienen 65 728 celdas. Los bloques cuentan 13 050 celdas.
Las búsquedas se hicieron por columnas en los cilindros y por
retornos de filas en los bloques. No hace falta reproducirlas.

Como controles auxiliares se verifican también el cierre con
cinco períodos, 76 recortes del §5 y la recurrencia del §3
para 504 listas de tres pesos. El código usa la biblioteca
estándar de Python y enteros para todas las verificaciones.
Se reproduce el [registro](centros_cinco_exterior_grande.log)
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_centros_cinco_exterior_grande.py | diff - centros_cinco_exterior_grande.log
~~~
