# Bloques de pesos consecutivos

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos extensiones

En la simplificación de un matroide $N$ de rango tres sin lazos
los pesos son las multiplicidades. Fijamos una recta $A$.
Sus puntos son los centros. Los $e$ demás puntos son los
exteriores. Para un entero $c\ge1$ llamamos suficiente a una
cantidad que puede depender de $c$ y de la lista de pesos
exteriores. No limitamos los demás pesos de los centros.

**Teorema candidato BPCX1, a mano.** Sean $c<x<y$,
$g=\gcd(x,c)$, $h=\gcd(y,c)$. Supongamos
$$
                          g\mid y,\qquad y-x\ge h-g.
$$
Si todos los pesos exteriores están en $\{x,y\}$ y hay suficientes
centros de peso $c$, el vector $h$ de independientes de $N^*$
es una O-sucesión pura. En particular sirve que los dos máximos
comunes divisores sean iguales.

**Teorema candidato BPCX2, a mano.** Sea $X_1>\cdots>X_k>c$
la lista de los pesos exteriores distintos, $k\ge2$. Supongamos
que cada uno aparece al menos dos veces y que para cierto $g$
se cumple
$$
 \gcd(X_i,c)=g\quad(1\le i\le k),\qquad
 X_i-X_{i+1}=g\quad(1\le i<k).
$$
Si ninguna recta contiene tres exteriores y hay suficientes
centros de peso $c$, se tiene la misma conclusión.

En BPCX2 se admiten varias parejas exteriores en rectas distintas
que pasan por un mismo centro. El número de pesos distintos no
tiene cota absoluta. Por ejemplo con $c$ primo se pueden tomar
$c+1,\ldots,2c-1$ para $c\ge3$.

## 2. Ajustes por bloque

Seguimos [Dos bloques](DOS_BLOQUES_DE_COLUMNAS.md), DBCO, §§2–4.
Usamos el tablero de un centro simple como pivote y una
reserva de centros simples de peso $c$. Para BPCX1 tomamos los
bloques de columnas en orden $x,y$ y para BPCX2 en orden
$X_1,\ldots,X_k$. Cada bloque agrupa un mismo ancho.
En BPCX1 basta considerar dos bloques con al menos dos columnas
por bloque, por [Un peso exterior distinto](UN_PESO_EXTERIOR_DISTINTO.md).
Sea $b$ el mayor ancho.

Llamemos $D_0$ a la altura inicial de las capas de centros simples
fuera de la reserva, más las bases de las listas procesadas hasta
el momento. En cada bloque de ancho $p$ todas las alturas
alcanzadas serán congruentes con $D_0$ módulo $\gcd(c,p)$.
En efecto eso ocurre al principio. Los incrementos de las listas
por encima de sus bases serán sumas de anchos del mismo bloque
o de bloques posteriores, todos divisibles por $\gcd(c,p)$.

Se pueden prescribir los residuos de las alturas módulo $c$
en cada bloque con dos condiciones. Han de seguir en esa clase
módulo $\gcd(c,p)$ y conservar la suma de residuos módulo $c$
en el bloque. Para el último bloque esto es
[Intercambiar alturas](INTERCAMBIAR_ALTURAS.md), IAL, §3.
Los productos consumidos son ordinarios del bloque, un producto
$[p][c]$ por cada $c$ unidades de altura total usadas, con
$[j]=1+z+\cdots+z^{j-1}$. Como en DBCO dejamos al menos $3b$
filas ordinarias en todas las columnas entre operaciones o listas.

Procedemos por inducción desde la derecha. Sea $p$ el ancho del
bloque actual y $q$ el del siguiente. Usamos el procedimiento
de IAL en el bloque actual. Para una operación que no sea del
último par de ese bloque, la tercera columna de protección sigue
dentro del bloque. Desde el borde derecho del par, para alcanzar
una marca aún más a la derecha hacen falta más de $p+c$ pasos
horizontales. Por la izquierda las columnas ordinarias de
cualquier bloque anterior tienen edad a lo sumo $c-1$ en su
borde derecho y deben recorrer al menos $p$ pasos horizontales
para llegar a una marca de la operación.

Para el último par, tomemos como origen el borde derecho del
par y la base de la columna derecha de la operación.
En este sistema la suma de coordenadas de cada marca
es a lo sumo
$$
                             p+c-g.
$$
En efecto en [Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md),
IFC, §3, el máximo está acotado por $p+v$ o $c$, y en IAL, §2,
por $p+s$. Tanto $v$ como $s$ son múltiplos de $g$
entre cero y $c-1$.

Antes de cada operación en este par, por la hipótesis de
inducción ajustamos la primera columna de ancho $q$. Su primera
marca por encima del origen tendrá altura $t$, con $1\le t\le c$.
En BPCX2 hacemos coincidir su residuo con el de la base derecha,
de modo que $t=c$. En BPCX1 hacemos que esa columna tenga
residuo $D_0$ módulo $h$ y elegimos $t$ lo mayor posible.
Entonces $t\ge c-h+g$, pues $g\mid h$ y la altura de la base
derecha es congruente con $D_0$ módulo $g$. Se compensa siempre
en la segunda columna de ancho $q$.

En ambos casos $q+t\ge p+c-g$. Las marcas posteriores en esa
columna tienen suma mayor, y las otras columnas a la derecha
comienzan con otra de ancho $q>c$. Así no se acorta ninguna
edad de la operación. Después de ajustar el bloque actual se
pueden volver a ajustar los siguientes por inducción.
Todas las cotas de cantidad de operaciones siguen siendo finitas
en función de los datos fijados.

## 3. Listas para BPCX1

Usamos exactamente los incrementos y el orden de DBCO, §3.
En las dos secuencias decrecientes pedimos el residuo común
$D_0$ módulo $c$. Si la secuencia no ocupa todo su bloque
compensamos en cualquier columna restante del mismo bloque,
conservando la clase del §2. Si lo ocupa entero ya sirve
$D_0$, por los dos primeros casos de DBCO, §3.
Las bases necesarias se alcanzan ahora por el ajuste del §2.
Esto prueba las condiciones de contacto de DBCO.

## 4. Listas para BPCX2

Cada lista de base $d$ es una partición en parejas y unitarios
por la condición sobre las rectas. Los órdenes de las listas
son libres. A cada pareja le damos como primer punto el de
bloque anterior, con elección libre en un empate. Como en
DBCO el primer punto recibe como incremento, por encima de
$d$, el ancho del segundo. Los demás incrementos son cero.

Dentro de cada bloque de ancho $p$ ponemos primero los
incrementos $p,0$ de cada pareja del propio bloque, en ese
orden, una pareja tras otra. Los demás incrementos se ordenan
de menor a mayor después de todas esas parejas.
Así los descensos internos son solo de $p$ a cero.
Al pasar al bloque siguiente de ancho $q$ se baja a lo sumo
$q$, pues el último incremento del bloque actual es a lo
sumo $q$. En efecto es cero o el ancho de un bloque posterior.

Para cada descenso estricto de incremento se exige igualdad
de los residuos de altura anteriores a la lista.
Los fijamos de izquierda a derecha por bloques.

* Si hay parejas internas, el primer incremento es $p$, así
  que no hay restricción al entrar en el bloque.
  Pedimos residuos iguales en las dos columnas de cada pareja.
  Si sobra al menos una columna le dejamos compensar la suma
  de residuos y pedimos $D_0$ en todas las otras. Si no sobra
  ninguna, compensamos en una pareja. Esto se puede hacer pues
  $c/g$ es impar, ya que dos anchos consecutivos divididos por
  $g$ son ambos coprimos con $c/g$. Así el doble de una variación
  múltiplo de $g$ alcanza cualquier múltiplo de $g$ módulo $c$.
* Si no hay parejas internas, al entrar en el bloque se puede
  haber fijado el primer residuo por el descenso en la frontera.
  Está en la clase permitida. Se puede compensar en otra columna,
  que existe por la multiplicidad supuesta.
* En cada caso usamos el último residuo obtenido en el bloque
  para imponer el primero del siguiente si allí se precisa
  la igualdad.

Realizamos todos los ajustes por el §2. Luego como en DBCO
subimos con rectángulos ordinarios a bases no crecientes con
caídas menores que $c$. En las caídas de incremento
las bases son iguales. En todo otro paso la caída
de la base es menor que el ancho de llegada.
Así, tras la lista, las sumas de coordenadas de las esquinas son no
decrecientes y los contactos se verifican como en DBCO, §3.

## 5. Cierre de las dos pruebas

Con $D$ la masa de centros distintos del pivote, la columna
de índice $i$ y ancho $b_i$ debe terminar a altura
$D+\sum_{j>i} b_j$. El término que sigue a $D$ es múltiplo
de $\gcd(b_i,c)$. La suma de esos términos en cada bloque
coincide con la suma de todos los incrementos recibidos en
ese bloque, pues cada pareja se cuenta una sola vez.
Por tanto los residuos finales son admisibles en el §2.

Ajustamos y completamos con rectángulos ordinarios como en
DBCO, §4. La cota de altura antes de completar es $D-Rc+C$
para una reserva de $R$ centros y una constante $C$ dependiente
solo de $c$ y de los pesos exteriores. En efecto hay a lo sumo
$\binom e2$ listas y el número de operaciones está acotado
por el §2. Cada operación y cada lista aparte de su base
tienen alturas acotadas en función de esos datos.
La cuenta de parejas por bloque asegura que la contribución
ordinaria es la pedida en cada uno. Así se obtienen BPCX1 y
BPCX2. $\square$

## 6. Control auxiliar

El [programa](control_bloques_de_pesos_consecutivos.py) adapta
el control de DBCO y vuelve a calcular los histogramas por
recurrencia en las celdas. En 25 tableros con 139 listas se
usaron 2 525 diagonales y 2 553 intercambios de etiquetas.
De 1 239 ajustes de la columna protectora, 89 usaron $t<c$.
Hubo 54 igualdades de frontera exigidas en BPCX2 y 15 bloques
en los que se usó la división por dos de su §4.
Se comprobaron 10 978 564 celdas sin diferencias. El
[registro](bloques_de_pesos_consecutivos.log) se reproduce con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_bloques_de_pesos_consecutivos.py | diff - bloques_de_pesos_consecutivos.log
~~~
