# Elección de un lado de cada caja y recuperación de una recta

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un resultado sin pesos ni disposición geométrica de las cajas

Sea $E$ el conjunto de $m$ puntos de una matroide simple de rango
tres. Sea $K$ la mayor cardinalidad de sus rectas. Use una familia de
ternas $(A_v,B_v,C_v)$ de partes no vacías disjuntas en cada terna.
Las tres partes de una terna se llaman lados. La terna recibe un
conjunto si está contenido en la unión de sus lados y toca los tres.
Suponga que cada conjunto de rango tres es recibido por una única
terna y los demás por ninguna. No se pide un orden ni un árbol.

Para cada $v$ elija uno de los tres lados $D_v$ como quiera.
Denote por $\mathbf1_D$ el vector indicador de $D$ en $\mathbb Z^E$
y por $e_p$ el del punto $p$. Ponga
$$
               H=\sum_v\mathbb Z\mathbf1_{D_v}.
$$

**Teorema candidato a mano.** Los puntos para los que $e_p\notin H$
están contenidos en una recta. En particular, las columnas elegidas
tienen rango al menos $m-K$ sobre cualquier cuerpo. Además se cumplen
estas afirmaciones.

1. Para una recta $L$, la suma de los elegidos genera exactamente
   $\mathbb Z^{E\setminus L}$, con ceros en $L$, si y solo si se eligió
   un lado disjunto de $L$ en cada terna.
2. Siempre es posible hacer la elección del punto 1, para **cualquier**
   recta. El rango mínimo de una elección sobre cualquier cuerpo es
   $m-K$. Si una elección tiene ese rango en un cuerpo, necesariamente
   evita una recta de tamaño $K$ y da el mismo mínimo en todos los
   cuerpos.
3. El resultado se puede aplicar al restringir a cualquier subconjunto
   de rango tres, cortando los lados con el subconjunto y suprimiendo
   las ternas con algún lado vacío.

Por tanto se puede leer la cardinalidad máxima de una recta como un
mínimo de rangos de matrices. En el extremo tampoco se pierde el
retículo entero. El resultado se refiere a los lados. Para calcular
alturas hay que sumar también las partes ya excluidas en cada eje.

## 2. Sumas en un grupo abeliano

Asigne a cada punto un elemento $g_p$ de un grupo abeliano aditivo $G$,
con o sin torsión. Sea $S$ el soporte de la asignación, o sea el conjunto
de puntos con $g_p\ne0$. Para $D\subseteq E$ escriba $g(D)=\sum_{p\in D}g_p$.
Llame activa a una terna cuyas tres sumas de lado sean no nulas.

**Lema de detección.** Hay alguna terna activa si y solo si $S$ tiene
rango tres. Más precisamente, en ese caso, en la restricción a $S$
ponga
$$
 T_S=1-|S|+\sum_L(|L|-1),\qquad
 z_S=\#\{L:g(L)=0\},\qquad \epsilon_S=[g(S)=0],
$$
incluyendo todas las rectas de la restricción. Si hay $a$ ternas
activas, se cumple
$$
                       4a\ge T_S+z_S-\epsilon_S.                    \tag{1}
$$
Para $G=\mathbb Z/2\mathbb Z$ se tiene igualdad. En particular
el número de ternas que cortan a $S$ en tres cantidades impares
no depende del reparto.

**Prueba.** Una terna activa recibe algún subconjunto de $S$, tomando
un punto del soporte en cada lado. Recíprocamente, si $S$ tiene rango
tres restrinja las ternas a $S$ y quite las que pierden un lado. Esto
sigue dando el reparto de todos los generadores de la restricción y
no afecta a las ternas activas.

En el anillo de grupo use símbolos $X^g$ con $X^0=1$. El reparto da
$$
 \sum_v (X^{g(A_v)}-1)(X^{g(B_v)}-1)(X^{g(C_v)}-1)
     = X^{g(S)}-\sum_L X^{g(L)}
       +\sum_{p\in S}(f_p-1)X^{g_p}-T_S,                             \tag{2}
$$
con $f_p$ la cantidad de rectas por $p$ en la restricción.
En efecto en la izquierda se suman los productos de $X^{g_p}-1$
sobre los conjuntos que generan. Al sumarlos sobre todos los
subconjuntos se obtiene $X^{g(S)}$. Para quitar los que no generan,
reste la suma sobre las rectas, ajuste los puntos por sus multiplicidades
y corrija el vacío.

Tome el opuesto del coeficiente en el neutro. A la derecha se obtiene
$T_S+z_S-\epsilon_S$ porque todos los puntos de $S$ tienen clase no
nula. A la izquierda solo contribuyen las ternas activas. Si sus sumas
son $x,y,z$, la contribución de una es
$$
   1+[x+y=0]+[x+z=0]+[y+z=0]-[x+y+z=0].                            \tag{3}
$$
Está entre cero y cuatro y vale cuatro para el grupo de dos elementos.
Esto prueba (1). Se tiene $T_S\ge |S|-2$ empezando con una base y
agregando un punto por vez. Cada punto aumenta la suma de $|L|-1$
en el número de rectas por él que tocan a los anteriores, que es al
menos dos. Así para $|S|\ge4$ hay una terna activa. Para $|S|=3$,
la terna que recibe la base corta al soporte en tres conjuntos
unitarios y es activa. $\square$

No se necesita que la suma de las clases sea cero. El paso de la base
de tres puntos es importante. Con las tres clases no nulas del grupo
de Klein, una por punto, el lado derecho de (1) vale cero. En
[Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §3, el recuento
de clases por sí solo dejaba esa posibilidad.

**Prueba del teorema.** Tome $G=\mathbb Z^E/H$ y $g_p=e_p+H$.
No hay terna activa por la elección de un lado en cada una. El lema
implica que el soporte es colineal. Esto da la conclusión entera,
incluida la cota sobre cualquier cuerpo al reducir las combinaciones
enteras.

Si los lados elegidos evitan $L$, ningún $e_p$ con $p\in L$ puede
estar en $H$. Como $L$ ya contiene dos puntos y es una recta completa,
el soporte de las clases debe ser exactamente $L$. Esto da el punto 1
y su recíproca es inmediata por la presencia de cada columna en $H$.
Para el punto 2, ninguna terna puede tocar a $L$ en los tres lados.
La elección es por tanto posible. Si se tiene rango $m-K$ en un
cuerpo, el soporte en el cociente **entero** tiene al menos $K$ puntos
por la cota ya probada. Es una recta de tamaño $K$. En el cuerpo los
$m-K$ vectores unitarios exteriores ya forman una base de la imagen.
Como las columnas tienen entradas cero y uno, deben evitar esa recta
también como columnas enteras. El punto 3 es la restricción usada en
la prueba del lema. $\square$

## 3. Qué impone en las alturas de un eje

Suponga que los pesos positivos enteros $a_p$ tienen suma $n$ y que
su única representación como suma de esos pesos, con repeticiones,
usa cada punto una vez. Use una M-partición de un ideal puro con el
vector del dual de la expansión. Los prefijos no tienen por qué ser
ideales. Por [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md),
§§2–4, hay un reparto como en el §1. En cada eje el lado de la caja
$v$ pesa $w(D_v)$, con $w$ la suma de pesos. La coordenada del sitio,
o sea el exponente maximal más uno, es una suma $w(U_v)$ de subconjunto.
Se incluye lo que mide el origen en ese eje.

**Corolario candidato a mano.** En cada eje los indicadores de los $U_v$
generan el mismo subgrupo entero que los de los $D_v$. Hay por tanto
al menos $m-K$ alturas distintas en cada eje. Para cada subconjunto
$S$ de rango tres, los $U_v\cap S$ no vacíos toman al menos
$|S|-K_S$ valores distintos, con $K_S$ la mayor longitud de recta de la
restricción. Si en todo $E$ un eje tiene exactamente $m-K$ alturas,
los $U_v$ de ese eje son los prefijos no vacíos de un orden del
complemento de una recta de tamaño $K$. Las secciones de ese eje son
las del puente con herencia de Descenso por fracciones, §6.

**Prueba.** Por el árbol de Orígenes y subconjuntos, en un eje el
indicador del origen de una caja es suma de indicadores de lados de
ancestros. También es cero o el indicador de la coordenada del sitio
del último ancestro que incrementó ese eje. Por tanto cada indicador
de altura es suma de indicadores de lados y cada indicador de lado es
diferencia de dos de altura, contando cero. Esto prueba la igualdad.
Al restringir a $S$, las mismas diferencias dan todos los indicadores
de lados elegidos de las ternas que sobreviven. Aplique el teorema
en la restricción. La unicidad de representación del total distingue
los valores originales de subconjuntos distintos.

Para la última afirmación, elija un vector de pesos en la misma cámara
abierta de sumas de subconjuntos, evitando además todas las relaciones
cortas de (1) de Descenso por fracciones. La cámara es abierta por
unicidad, y se quitan solo finitos hiperplanos propios, así que se
puede tomar un punto racional y escalarlo a enteros. Se transporta la
misma partición por Orígenes y subconjuntos, §5. No se pierde ninguna
altura. Ahora Descenso por fracciones, §§5–6, da los espesores de los
$m-K$ puntos exteriores, cada uno una vez. Por la distinción de todas
las sumas de subconjuntos, cada $U_v$ es el correspondiente prefijo,
y la identidad de conjuntos se conserva al volver a los pesos dados.

Para precisar también la última frase sobre las secciones, las
comparaciones entre sitios se mantienen al volver a esos pesos. Así
se mantienen las esquinas de cada fila y las edades como sumas de
espesores anteriores. Las igualdades del §6 citado para las masas
de los huecos son identidades de formas en los pesos. En efecto los
espesores y las coordenadas son indicadores y cada hueco es una masa
de prefijo con la recta inicial menos dos coordenadas. Para comparar
con un grupo o una edad basta evitar relaciones de coeficientes de
módulo a lo sumo cuatro, ya excluidas al elegir los nuevos pesos.
Las igualdades se conservan al volver. $\square$

La cota y la caracterización de igualdad de Descenso por fracciones
se aplicaban a sitios reales sin exigir cajas, con una hipótesis
aritmética fuerte. Aquí se exige una M-partición, pero basta la unicidad
de representación del total. El resultado de rango del §1 se aplica
incluso a repartos abstractos que no se han dispuesto como cajas.

## 4. Controles auxiliares

El [programa](control_eleccion_de_un_lado.py) usa cuatro geometrías.
Son el uniforme de cinco puntos, seis puntos con tres ternas largas
que se cortan de dos en dos en puntos distintos, seis puntos con
una recta de cinco y el plano de Fano. En cada una forma un reparto
por eliminación sucesiva y verifica la cobertura de los subconjuntos.

Comprueba (1) y la detección en las 29 776 asignaciones a los grupos
cíclicos de órdenes dos y tres y al grupo de Klein. En las 9558
elecciones de un lado por terna determina el rango y la pertenencia
de los vectores unitarios al subgrupo por eliminación entera.
El [registro](eleccion_de_un_lado.log) se reproduce con Python 3
y las aserciones activas. El control no interviene en la prueba.
