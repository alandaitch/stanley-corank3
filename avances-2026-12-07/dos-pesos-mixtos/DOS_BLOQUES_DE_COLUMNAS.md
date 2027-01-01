# Dos bloques de columnas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. Trabajamos en
su simplificación con las multiplicidades como pesos.
Llamamos centros a los puntos de una recta $A$ y exteriores
a los demás.

**Teorema candidato DBCO1, a mano.**
Fijemos enteros $1\le c<x<y$ tales que
$\gcd(c,x)=\gcd(c,y)=1$. Si todos los exteriores tienen
pesos $x$ o $y$ y hay suficientes centros de peso $c$,
el vector $h$ de independientes de $N^*$ es una O-sucesión
pura. La cantidad suficiente depende solo de $c,x,y$ y
de la cantidad $e$ de exteriores.

Si un peso exterior falta o aparece solo una vez basta
[Un peso exterior distinto](UN_PESO_EXTERIOR_DISTINTO.md),
UPED1. Sean $m,n\ge2$ las cantidades de pesos $x,y$.

## 2. Dos redistribuciones

Usamos el tablero y las listas de UPED, §2, ordenando las
columnas con las $m$ de ancho $x$ primero y las $n$ de
ancho $y$ después. Cada columna tiene su propia altura alcanzada.
Un rectángulo ordinario tiene el ancho de su columna y altura
$c$, con marca en la esquina superior derecha. La edad se mide
en pasos arriba o a la derecha hasta una marca más cercana.

En cada uno de los dos bloques de columnas se pueden ajustar
los residuos de las alturas módulo $c$ con la única condición
de preservar su suma módulo $c$. El otro bloque conserva su
lista de residuos, salvo que al acabar un ajuste del primero
puede requerirse uno adicional del segundo. Todos los cambios
dan exactamente la contribución de rectángulos ordinarios,
con cantidades por bloque dadas por el área que se utiliza.
Como en [Intercambiar alturas](INTERCAMBIAR_ALTURAS.md), IAL, §§2 y 3,
separamos operaciones o listas sucesivas por al menos $3y$
filas ordinarias en todas las columnas. Si $c=1$ no hacen falta
intercambios.

Para el segundo bloque la afirmación es directamente IAL, §3,
con $b=y$ y coprimalidad. El contacto con las columnas de
ancho $x$ de su izquierda no altera la cuenta, pues a lo largo
de esa operación dichas columnas son ordinarias. Desde su borde
derecho basta subir a lo sumo $c-1$ y las marcas intervinientes
están al menos a $y$ pasos horizontales desde el borde.

Para el primer bloque usamos IAL, §3, con $b=x$. Solo se
debe adaptar la operación en su último par de columnas,
pues las demás ya respetan la condición de la tercera columna
del mismo ancho. En las operaciones interiores, avanzar una
columna más allá de la tercera ordinaria cuesta al menos $x$
pasos horizontales, igual que en
[Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md), IFC, §3.

Antes de operar sobre ese último par, ajustamos por el segundo
bloque el residuo de la primera columna de ancho $y$ para que
coincida con el de la última columna de ancho $x$.
Se puede compensar en otra columna de ancho $y$ pues $n\ge2$.
Tomemos como ordenada cero local la base derecha del par,
como en IFC, §3, o en IAL, §2, según la operación.
La primera marca posterior a esa base en la columna de ancho
$y$ está exactamente en la fila $c$.
Si el borde derecho del par tiene abscisa $X$, esa marca
tiene suma de coordenadas $X+y+c$. Las siguientes alcanzables
por las celdas del par tienen suma al menos esa. En efecto
en la columna posterior se avanza al menos $y$ más en abscisa
y la altura es positiva. Las operaciones posteriores están
todavía más arriba.
Las marcas del par tienen suma a lo sumo $X+x+c$ tanto en
IFC como en IAL. Queda protegido el contacto. Se realizan
así las operaciones de IAL sin modificar los residuos
prescritos de las columnas de ancho $x$ por los ajustes
auxiliares del segundo bloque. Al final se pueden llevar
los residuos del segundo bloque a cualquier lista permitida.
La cantidad de intercambios se acota en función de $e,c,x,y$
por las cotas de IAL.

## 3. Orden de una lista

Mantenemos la reserva de $R$ centros simples de peso $c$
y un centro simple adicional como pivote. Los otros centros
simples se colocan al principio como en UPED.
Para cada lista de base $d$ de UPED, §2, las rectas de la
lista dividen los exteriores en grupos, completando por
unitarios cuando procede. En un grupo con $i$ pesos $x$ y
$j$ pesos $y$, usamos el orden con los $x$ primero.
Los incrementos de altura por encima de $d$ son
$$
  (i-1)x+jy,\ (i-2)x+jy,\ldots,jy
  \quad\text{y}\quad
  (j-1)y,\ (j-2)y,\ldots,0 ,
$$
omitiendo los tramos vacíos. Cada columna pide el producto
de los intervalos de su ancho y de su altura en esta lista.
Dentro de cada bloque se pueden asignar libremente los
incrementos a sus columnas, pues todas tienen el mismo ancho.

Si hay una lista con todos los pesos $x$ juntos en un grupo,
empezamos por esa lista. Hay a lo sumo una porque $m\ge2$
y cada pareja se encuentra en una sola lista. Las demás se
procesan en cualquier orden.

En la lista actual elegimos un grupo con $i>0$ que maximice
$(i-1)x+jy$ entre dichos grupos. Ponemos sus $i$ incrementos
de ancho $x$ al final del primer bloque en el orden decreciente
indicado. Todos los incrementos anteriores de ese bloque se
ordenan en forma no decreciente.
Sea $J$ la cantidad máxima de pesos $y$ en un grupo.
Tomamos en el segundo bloque los $J$ incrementos de un grupo
de ese tamaño en orden decreciente al principio del bloque,
y los demás en orden no decreciente.

Queremos que las bases anteriores a la lista sean no crecientes
de izquierda a derecha, con diferencias sucesivas menores que $c$.
Exigimos además bases iguales en cada uno de los dos tramos
decrecientes. Si $j=J$ exigimos también la igualdad de las bases
de ambos tramos entre sí. Esto es posible con los ajustes del §2.

* En el primer bloque si $i<m$ se puede prescribir cualquier
  residuo común, compensando la suma en una columna anterior.
  Si $i=m$ estamos en la primera lista y sirve el residuo
  común inicial.
* En el segundo bloque si $J<n$ se puede igualmente prescribir
  cualquier residuo común. Si $J=n$ todas las listas previas
  tenían para el segundo bloque solo incrementos cero por
  encima de su base $d$. Por tanto la suma de residuos de ese
  bloque es congruente con $n$ veces la suma de alturas simples
  iniciales y bases de listas ya usadas. Sirve ese residuo común.
* Si se necesita un mismo residuo en los dos tramos y este
  está fijado en ambos, se tienen $i=m$, $j=J=n$.
  En ese caso los residuos iniciales son todos iguales.

Elegimos por lo tanto unos residuos permitidos en ambos bloques
y los realizamos por el §2. Con rectángulos ordinarios elevamos
las bases eligiendo primero la de la derecha suficientemente
alta, y hacia la izquierda la primera que alcance la anterior.
Esto da las igualdades y diferencias requeridas.

En cada columna ponemos el rectángulo de altura $d$ más
el incremento prescrito, marcando su esquina superior derecha.
Se omiten las alturas cero.
Las sumas de coordenadas de las esquinas no decrecen al
avanzar a la derecha, contando las alturas cero como esquinas
formales. En efecto en los tramos decrecientes se baja
exactamente el ancho de la columna siguiente. En las demás
transiciones dentro de un bloque el incremento no disminuye
y la base baja menos de $c$. Al pasar de un bloque al otro
el incremento pasa de $jy$ a $(J-1)y$. Si $j=J$ la caída
es $y$ y las bases son iguales. Si $j<J$ no hay caída de
incremento. Así vale la afirmación en todos los pasos.
El argumento de contactos de IFC, §4, se aplica con estos
anchos. Las celdas de un rectángulo no llegan a marcas
ordinarias anteriores de columnas posteriores por las bases
no crecientes, y las marcas posteriores a la lista superan
en suma a la esquina de su columna. Las celdas ordinarias
que alcanzan la lista tampoco ganan pues cruzar a la esquina
de la siguiente columna cuesta al menos $x>c$ pasos desde su borde.

## 4. Terminación

Sea $D$ la masa de los centros distintos del pivote.
Las alturas finales son $D+(m-k)x+ny$ en la columna $k$ del
primer bloque y $D+(n-k)y$ en la columna $k$ del segundo,
numerando cada bloque desde uno.
En las listas la suma de incrementos por encima de las
bases es
$$
                \binom m2 x+mny,\qquad \binom n2 y
$$
por bloque respectivo, pues cada pareja se cuenta una vez.
Por lo tanto los ajustes del §2, que preservan las sumas
módulo $c$ por bloque, permiten alcanzar los residuos finales.
Completamos con rectángulos ordinarios hasta esas alturas.

Como en IAL, §4, la mayor altura usada antes de completar
es a lo sumo $D-Rc+C(e,c,x,y)$. Las capas simples iniciales
y las bases de las listas ya suman $D-Rc$, hay a lo sumo
$\binom e2$ listas y el número de intercambios por lista
y en el ajuste final está acotado por el §2.
Cada elección de base derecha por encima de la mayor cima
anterior cuesta menos de $3y+c$ filas y cada operación añade
a lo sumo $y+c$. En una lista, además de $d$, bastan
$(e-1)(c-1)$ filas por las diferencias de bases y $(e-1)y$
por los incrementos. Elegimos $Rc\ge C(e,c,x,y)+3y+c$.

Descontando de las alturas finales las capas simples iniciales
y las listas, la suma de alturas restante en cada bloque es
$mRc$ y $nRc$ respectivamente. Así se han usado exactamente
$mR$ productos ordinarios de ancho $x$ y $nR$ de ancho $y$.
Por el criterio de UPED, §2, se obtiene el histograma pedido.
Bastan $R+1+\binom e2$ centros de peso $c$. Esto prueba DBCO1.
$\square$

## 5. Control auxiliar

El [programa](control_dos_bloques_de_columnas.py) adapta el de
IAL. Calcula los objetivos por grupos en orden inverso a la
asignación de incrementos y los histogramas por sucesoras.
En 48 tableros con 233 listas se usaron 6 904 intercambios
de etiquetas y 4 757 diagonales. Se pidió 1 378 veces el
ajuste auxiliar de la primera columna del segundo bloque.
En 161 listas se exigió igualdad de bases en la frontera de
los bloques. Se comprobaron 29 842 104 celdas sin diferencias.
Se reproduce el [registro](dos_bloques_de_columnas.log) con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_dos_bloques_de_columnas.py | diff - dos_bloques_de_columnas.log
~~~
