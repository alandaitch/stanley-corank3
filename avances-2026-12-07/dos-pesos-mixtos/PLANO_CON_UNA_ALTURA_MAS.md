# Plano con una altura más que el mínimo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El problema de las rectas elegidas

Sea un plano proyectivo finito de orden $q\ge4$, con una recta $L$
distinguida. Sus $r=q^2$ puntos exteriores forman el plano afín.
Cada punto de $L$ da una dirección. Sean
$$
      \emptyset=S_0,\ S_1,\ldots,S_{r+1}=E\setminus L
$$
subconjuntos del plano afín de masas estrictamente crecientes con
pesos positivos. Denote por $d_i=\mathbf1_{S_i}-\mathbf1_{S_{i-1}}$
y $D$ la matriz de esas $r+1$ columnas. Pida que las columnas generen
$\mathbb Z^r$.

En cada capa $i$ elija una recta afín de cada dirección. Exija
para toda recta afín $A$ que
$$
                \sum_{i:\ A\text{ elegida en }i} d_i=\mathbf1_A.    \tag{1}
$$
Por [Puntos omitidos por un eje](PUNTOS_OMITIDOS_POR_UN_EJE.md),
§§1 y 4, estos datos son necesarios para una M-partición en las
condiciones de esa nota, cuando un eje omite una recta entera y
tiene una altura más que el mínimo. La idea de usar la inversa por
la derecha del §2 y comparar sus filas módulo $q$ se debe a la
instancia que revisó Puntos omitidos.

**Teorema candidato a mano.** Si se cumple (1), por lo menos una de
las alternativas siguientes se cumple.

1. En cada capa todas las rectas elegidas pasan por un mismo punto
   afín, que llamaremos su centro. Todos los puntos son centros una vez salvo uno, que lo es
   dos veces. Si $x$ lo es una vez, $d_i=e_x$ en su capa. Las dos
   columnas del centro repetido suman su vector unitario.
2. Hay dos rectas paralelas fijas $A,B$. Por capa se usa un haz
   completo de rectas por un punto afín, con una sola modificación
   permitida. Si el centro pertenece a $A$ se puede reemplazar $A$
   por $B$, y si pertenece a $B$ se puede reemplazar $B$ por $A$.
3. Hay dos puntos $x,y$ distintos. En exactamente dos capas se usan
   los dos haces por $x,y$ mezclados. En cada dirección se reparten
   las dos rectas de esos haces entre ambas capas, usando la misma
   en la dirección de $xy$. Las dos columnas de $D$ son iguales,
   digamos a $e_x$. Las demás capas usan haces completos, uno por
   cada punto distinto de $x$. La columna del haz de $y$ es
   $e_y-e_x$ y las demás son las unitarias de sus centros.
   En este caso se puede volver al caso 1 cambiando las elecciones
   de las dos capas y conservando (1).

El último cambio solo se afirma para (1). El §4 muestra por qué
también se necesitan los caminos del §3 de Puntos omitidos. La
clasificación vale sin hipótesis de representación del plano sobre
un cuerpo.

## 2. Una inversa y una restricción de congruencia

Sea $U$ la matriz de incidencia de puntos y rectas afines, con los
puntos por filas. Sea $Q$ la matriz de capas y rectas elegidas, con
las capas por filas. Si $J$ denota la matriz de unos de las
dimensiones necesarias, se tiene
$$
   DQ=U,\quad UU^\top=qI+J,\quad D\mathbf1=\mathbf1,\qquad
              T=(QU^\top-J)/q,\qquad DT=I .
$$
Sea $m_i(x)$ la cantidad de rectas elegidas en la capa $i$ que
contienen a $x$. La fila $t_i$ de $T$ tiene entradas $(m_i(x)-1)/q$.
Su suma es uno y su norma euclídea es uno, pues
$\sum m_i=q(q+1)$ y $\sum m_i(m_i-1)=q(q+1)$.
Para dos filas $i,j$ con $h$ elecciones comunes,
$$
                     t_i\cdot t_j=(h-1)/q.                         \tag{2}
$$
Esto se obtiene contando las intersecciones entre rectas de ambas
filas. Además $TU=Q$ porque en una recta se cuentan $q$ intersecciones
con las demás direcciones y $q$ más si fue elegida.

Una fila concurrente da $t_i=e_x$. En una no concurrente hay al
menos $q-1$ huecos, puntos con $m_i(x)=0$. Para verlo, en el plano
dual las $q+1$ rectas elegidas dan $q+1$ puntos no colineales.
Partiendo de tres no colineales, cada nuevo punto aumenta la suma
de longitud menos uno de las rectas determinadas en al menos dos.
Las intersecciones de las rectas elegidas son todas afines, así que
$$
             \sum_{m_i(x)\ge2}(m_i(x)-1)\ge 3+2(q-2)=2q-1 .
$$
Restando $q$ se obtiene la cantidad de huecos.

**Congruencia.** Dos filas no concurrentes de $qT$ son iguales u
opuestas módulo $q$. En efecto, las columnas de $qT$ pertenecen al
núcleo de $D$ módulo $q$. Este núcleo es generado por la reducción
de un único vector entero primitivo, salvo signo en la elección
del generador entero. En efecto si $Dz=qv$ con $z,v$ enteros,
elija $w$ entero con $Dw=v$ por la hipótesis sobre las columnas.
Entonces $z-qw$ está en el núcleo entero de rango uno.

En una fila no concurrente aparece un $-1$. Así su coordenada en
el generador es una unidad módulo $q$, y las dos filas son
proporcionales por una unidad. Sea $a$ el residuo positivo del
opuesto de esa unidad y $b$ el del opuesto de su inversa. Si la
unidad no es $\pm1$, se tiene $2\le a,b\le q-2$. En cada hueco
de la primera fila la segunda toma el valor $a$, pues sus entradas
van de $-1$ a $q-1$. Y además tiene sus propios huecos. Por la norma,
$$
               q^2\ge(q-1)(a^2+1),\qquad q^2\ge(q-1)(b^2+1).
$$
Se sigue por integridad que $a^2,b^2\le q$. Imposible, ya que
$ab>1$ y $ab\equiv1\bmod q$.

## 3. Clasificación

Si todas las filas son concurrentes, $DT=I$ obliga a usar todos
los centros y da el caso 1.

Para dos no concurrentes congruentes, la diferencia $t_i-t_j$ es
entera, de suma cero y norma al cuadrado a lo sumo $2+2/q$ por (2).
Si no es cero, es $e_x-e_y$. La diferencia uno en $x$ obliga a
$m_i(x)=q$ y $m_j(x)=0$. Análogamente $m_j(y)=q$.

Si hay alguna fila con $q$ rectas concurrentes en $x$ y la otra
fuera de $x$, sean $A$ la recta faltante del haz y $B$ su sustituta.
La fila es
$$
                   e_x+(\mathbf1_B-\mathbf1_A)/q .
$$
Toda fila no concurrente congruente con ella tiene la misma forma
con centro en $A$. En efecto al restar la fracción queda un vector
entero de suma uno. Es no negativo porque en $B$ las entradas de
$qT$ son congruentes con uno y en las demás posiciones no puede
quedar un entero negativo. El centro tiene que estar en $A$ porque
ninguna entrada de la fila llega a uno. Para la congruencia opuesta
se intercambian $A$ y $B$. Por $TU=Q$ esto da exactamente el caso 2.

Suponga ahora que ninguna no concurrente tiene $q$ rectas concurrentes.
Quedan a lo sumo dos filas no concurrentes distintas, una por signo.
Si hay dos, su suma es entera no negativa, de suma dos. La norma de
la suma es estrictamente menor que dos, pues las filas de norma uno
son distintas. Por tanto la suma es $e_x+e_y$ para dos puntos
distintos. Por $TU=Q$ se están mezclando los dos haces.

Como $T$ tiene rango $r$, solo puede repetirse una fila y una sola vez.
Hay a lo sumo tres filas no concurrentes contando repeticiones.
La suma de sus columnas $d_i$ con los respectivos signos de la
congruencia es cero módulo $q$, por $D(qT)=qI$ y la presencia de
un $-1$ en la fila de referencia. Como $q\ge4$, es cero sobre los
enteros. Se necesitan ambos signos porque $w\cdot d_i>0$ en cada
paso, usando el vector de pesos $w$.

Las dos clases tienen por tanto la misma suma de columnas $d_i$,
digamos $v$. Su aporte conjunto a $DT$ es $v(e_x+e_y)^\top$,
de rango uno. Quedan al menos $r-1$ filas concurrentes para alcanzar
el rango requerido, luego hay exactamente dos no concurrentes.
Los centros restantes son distintos y debe faltar uno entre $x,y$,
digamos $x$, pues cualquier otro punto que faltara daría una columna
nula en $DT$. La columna de $x$ obliga a $v=e_x$ y las demás
dan las fórmulas del caso 3. Esto prueba la clasificación. $\square$

## 4. Una familia que satisface (1) y no admite los caminos

Para todo orden par $q=2h\ge4$ en que exista el plano se dan
ejemplos del caso 2 en los que las elecciones son forzosas por
(1) y no pueden ser las de una M-partición con esas alturas.
Es una familia infinita tomando los planos sobre cuerpos de orden
potencia de dos. No se excluyen otros conjuntos de alturas.

Elija dos rectas afines paralelas $A,B$ y un punto $z$ fuera de ambas.
Parta $A$ en $A_0,A_1,\{c\}$ con tamaños $h,h-1,1$ y $B$ en
$B_0,B_1$ de tamaño $h$ cada una. En la lista siguiente, un paso
regular por $x$ usa la columna
$$
 d(x)=
 \begin{cases}
 e_x+e_z & x\in A,\\
 e_x-e_z & x\in B,\\
 e_x & x\notin A\cup B.
 \end{cases}
$$
Use este orden de columnas.

1. Alterne un punto de $A_0$ y uno de $B_1$, hasta agotarlos.
2. Ponga dos pasos para $c$, en el orden
$$
         b=\mathbf1_{B_0}-\mathbf1_{A_0},\qquad
                          e_c+e_z-b .
$$
3. Alterne un punto de $B_0$ y uno de $A_1$, terminando por el
   último de $B_0$.
4. Ponga los puntos exteriores a $A\cup B$ en cualquier orden.

Las sumas parciales son indicadores. En la primera parte $z$ entra y
sale por parejas. El primer paso de $c$ sustituye $A_0$ por $B_0$.
El segundo vuelve al conjunto anterior añadiendo $c,z$. En la tercera
parte $z$ sale y entra alternadamente, terminando fuera. La última
parte completa el plano afín. Basta $w(B_0)>w(A_0)$ con diferencia
menor que $a_c+a_z$, y $a_z$ menor que todos los pesos de $B$.
Son desigualdades estrictas compatibles, por ejemplo con pesos dos en
$A$, uno en $z$ y $2+1/h$ en $B$. Se pueden perturbar y escalar para
obtener representación única por [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md),
§5. Las columnas generan el retículo entero porque está $e_z$, la
suma de los dos pasos de $c$ es $d(c)$ y los pasos regulares así
completados dan una base entera.

Elija haces por los centros indicados. Sustituya $A$ por $B$ en los
pasos de $A_0$ y el primero de $c$, y sustituya $B$ por $A$ en los
pasos de $B_0$. En toda dirección distinta de la de $A$, cada recta
encuentra una vez a $A$ y una a $B$, por lo que se cancelan las
correcciones en $e_z$. En la dirección especial las sustituciones
quitan a la suma sobre $A$ y agregan a la de $B$ el vector
$$
        \sum_{x\in A_0}d(x)+b-\sum_{y\in B_0}d(y)=q e_z .
$$
Esto da (1). La misma igualdad, trasladando $q e_z$ a la izquierda,
es una relación primitiva entre las columnas. Como el núcleo tiene
rango uno y esta relación tiene una entrada de módulo $q$, no admite
diferencias no nulas de dos indicadores. Por tanto (1) determina todas
las elecciones.

**Fallo de los caminos.** Elija $x\in A_0,y\in B_0$ de modo que la
recta $R=xy$ evite a $z$. Existe porque $h\ge2$. Sea $p$ su dirección
en $L$. Por (1) los índices del camino de $R$ son el de $x$, el de
$y$ y los de los demás puntos de $R$ en el último paso de la lista.

Cada flecha agrupa índices consecutivos asignados a $R$. La de $x$
no puede incluir a $y$ porque tras $x$ hay una capa de $B_1$.
El camino empieza en $(E\setminus\{p\})\setminus R$, que contiene
a $z$. Como todos los vértices son subconjuntos, la flecha de $y$
debe ir antes que la de $x$, pues la primera quita a $z$ y la segunda
lo agrega. Ninguna otra afecta a $z$. Antes de la flecha de $y$ no
puede estar presente $x$ porque aún no se agregó.

Pero el tramo de $y$ empieza exactamente en su índice. En efecto,
el índice anterior es del segundo paso de $c$ o de $A_1$. Por el §3
de Puntos omitidos el vértice de salida de la flecha contiene la
suma parcial anterior, como conjunto. Esta ya incluye a $x$ desde
el segundo paso de $c$. Contradicción. $\square$

## 5. Reducción por caminos en todo orden a partir de cuarenta

**Corolario candidato a mano.** Con las condiciones iniciales de
M-partición, $q\ge40$ y $r+1$ alturas en un eje que omite $L$,
las columnas de $D$ son los $r$ vectores unitarios del plano afín,
con uno de ellos partido en dos sumandos que no necesitan ser
positivos coordenada a coordenada. El punto partido se reconoce por
la suma de esas dos columnas.

Si solo se pide (1), se pueden usar los
centros en **todas** las direcciones, pues las dos columnas suman el
vector que falta. No se afirma que estas elecciones modificadas
admitan caminos. La reducción de este apartado usa una propuesta
de la instancia revisora de Puntos omitidos.

En el caso 3 del §1 las dos columnas $e_x$ y la de $e_y-e_x$ permiten
elegir una de las primeras y la última como partición de $e_y$. En
el caso 1 no hay nada que probar. Suponga que rige el caso 2, con
las paralelas $A,B$. Denote por $\sigma_i$ el valor uno para el
cambio de $A$ a $B$, menos uno para el inverso y cero si no se hizo
ningún cambio. Ponga
$$
                      v=\frac1q\sum_i \sigma_i d_i .
$$
Por la expresión de $T$ en el §3 y por $DT=I$, se cumple
$$
        \sum_{i:\ \text{centro }x}d_i=
        \begin{cases}
           e_x+v & x\in A,\\
           e_x-v & x\in B,\\
           e_x   & x\notin A\cup B .
        \end{cases}                                                 \tag{3}
$$
En particular $v$ es entero. Si es cero se obtiene lo pedido.

**Alternancia.** Suponga $v\ne0$. Cambie los nombres de las dos
rectas si hace falta para tener $v_z>0$ en algún punto $z$.
Por (3) falta a lo sumo un centro. Hay a lo sumo dos centros
repetidos, con a lo sumo cuatro capas entre ellos. Aparte esas
capas y también la de $z$ si es un centro que no se repite.
Quedan a lo sumo seis tramos separados por las capas apartadas.
En ellos llame regulares a las capas con centro en $A\cup B$.
Hay al menos $2q-4$ regulares en total, descontando un centro
ausente, dos repetidos y $z$. Por tanto algún tramo contiene
al menos doce regulares.

En este tramo las capas no regulares tienen columnas unitarias
fuera de $A\cup B$ y de $z$. En la coordenada $z$ las regulares
dan alternativamente $+1,-1$ en algún orden inicial. En efecto
$v_z$ es entero positivo y las sumas parciales son indicadores.
Así se alternan centros de $A$ y de $B$. Elija una regular de $A$
en la segunda o tercera posición de la lista de regulares.
Sea $x$ su centro. Las regulares vecinas son de $B$, de modo que
$v_x=0$. En efecto, $1+v_x$ y $-v_x$ pertenecen a $\{-1,0,1\}$.
Si $v_x=-1$, las dos vecinas agregarían ambas una unidad sin
quitar ninguna entre ellas.

Elija luego un centro regular $y$ de $B$ con al menos una regular
entre las capas de $x,y$, de modo que $xy$ evite a $z$ y a todos
los centros repetidos. Hay al menos cuatro posibilidades para $y$
antes de exigir las exclusiones, en las posiciones a distancia
$3,5,7,9$ de la de $x$. Cada punto prohibido descarta a lo sumo
una posibilidad, pues $x\notin B$.

**Imposibilidad del camino.** La dirección de $R=xy$ no es la de
$A$. En el camino de $R$ las únicas columnas que afectan a $z$
son las de $x,y$, con signos $+1,-1$. En efecto, el rayo no contiene
a $z$ ni a centros repetidos y en esta dirección las elecciones son
las de los centros. Las dos columnas están en flechas distintas
porque una regular intermedia no pertenece al camino. Como en el
§4, la flecha de $y$ debe preceder a la de $x$ y su origen no puede
contener a $x$. En efecto, de las columnas del camino solo la de $x$
afecta a esa coordenada porque $v_x=0$.

En el orden de las capas, el tramo de la flecha de $y$ empieza
después de la capa de $x$. Entre esa capa y la de $y$ ninguna
columna cambia la coordenada $x$. Por tanto la suma parcial anterior
al tramo de $y$ contiene a $x$. Debe estar en el origen de esa flecha,
contradicción. $\square$

## 6. Control auxiliar

El [programa](control_plano_con_una_altura_mas.py) recorre en orden
cuatro las 1024 elecciones de una recta por dirección. Entre las 1008
no concurrentes se comprueban las normas, los huecos y todas las
parejas de filas congruentes o de congruencia opuesta.

En los órdenes cuatro, ocho y dieciséis se implementa el §4. Se
verifican los indicadores parciales y las masas estrictamente
crecientes, las ecuaciones de todas las rectas y la relación entera
con coeficiente $q$. Se obtienen respectivamente 3, 14 y 60 rectas
con el obstáculo explícito de ese apartado. Se controla además la
cota de longitud del §5 para órdenes de 40 a 10 000. El
[registro](plano_con_una_altura_mas.log) se reproduce con Python 3
y aserciones activas. Las comprobaciones no intervienen en las pruebas.
