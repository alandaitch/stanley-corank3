# Colores con puntos borrados en un plano proyectivo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Una cota para las tres partes de una caja

Sea $\Pi$ un plano proyectivo finito de orden $q\ge2$. Tiene
$q^2+q+1$ puntos y cada recta tiene $q+1$ puntos. Se usa solo la
incidencia. Borre algunos puntos y pinte todos los que quedan con
tres colores, usando cada color al menos una vez. Pida que ninguna
recta contenga los tres colores.

**Teorema candidato a mano.** Si se borraron a lo sumo $2q-3$ puntos,
se cumple al menos una de las condiciones siguientes.

1. Algún color tiene un solo punto.
2. Hay dos colores cuya unión está contenida en una recta.

En ambos casos la coloración se extiende al plano completo. En el
primero, las rectas por el punto único tienen fuera de él a lo sumo
un color cada una. Termine de colorear cada una con ese color, o con
uno de los otros dos si estaba vacía fuera del punto. En el segundo,
use los dos colores indicados sobre la recta y el tercero fuera de ella.

Para todo $q\ge3$ para el que existe el plano, con $2q-2$ borrados
ya puede fallar la extensión. Por tanto la cota es exacta.

[Hales y Straus, *Projective Colorings*, pp. 31–32](https://www.astro.sk/~msaniga/pub/ftp/projcol.pdf)
describen los dos tipos para el plano completo y estudian los planos
sobre cuerpos mediante valoraciones, en su teorema 1. Aquí se da un
argumento de recuento que incluye el plano completo y permite las
supresiones. No se presupone una representación sobre un cuerpo.

En [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), abreviado OS,
las tres partes de un nodo interno no pueden cortar las tres una misma
recta. Por tanto la conclusión se aplica a todas las cajas cuya etiqueta
omite a lo sumo $2q-3$ puntos. El §5 da consecuencias para sus hijos.

## 2. Un triángulo y dos haces

Suponga que no se da ninguna de las dos condiciones del teorema.
Sean $A,B,C$ las clases de colores, de tamaños $a\ge b\ge c\ge2$.
Escriba
$$
                    a+b+c\ge n_0=q^2-q+4 .                         \tag{1}
$$
Hay tres rectas no concurrentes que contienen cada una un punto de
$B$ y uno de $C$.
Use la familia de todas las rectas determinadas por
parejas de $B\times C$. Tiene al menos dos rectas porque $B\cup C$
no es colineal. Si todas pasaran por $p$, tome un punto $x\in B$
distinto de $p$. Toda la clase $C$ estaría en $px$. Como algún punto
de $C$ difiere de $p$, también toda la clase $B$ estaría allí.
Es imposible. Luego a dos rectas se agrega otra que evita su
intersección. La unión de las tres contiene $3q$ puntos, ninguno de
$A$. Por tanto
$$
                       a\le(q-1)^2.                                 \tag{2}
$$
Para $q=2$ ya hay contradicción. En adelante $q\ge3$. Ponga
$$
                  x=q-\sqrt a,\qquad y=q-\sqrt{a-q+1}.
$$
Aquí $a\ge n_0/3>q-1$.

Fije una recta $L$ por dos puntos distintos de $C$. Por cada uno de
ellos, aparte de $L$, hay $q$ rectas. Sean $i,j$ las cantidades de
ellas que encuentran a $B$ fuera de $L$ en los dos haces respectivos.
El recuento de intersecciones da
$$
 |B\setminus L|\le ij,\qquad |A\setminus L|\le(q-i)(q-j).            \tag{3}
$$
Cada punto exterior se obtiene de una única pareja de rectas, y una
recta por un punto de $C$ que contenga un punto de $B$ excluye a $A$.
Como $\sqrt{ij}+\sqrt{(q-i)(q-j)}\le q$ por Cauchy y Schwarz,
se deducen las dos alternativas siguientes.

- Si $L$ contiene un punto de $B$, no contiene ninguno de $A$ y
  $|B\setminus L|\le x^2$.
- Si $L$ no contiene ninguno de $B$, hay a lo sumo $q-1$ puntos de
  $A$ en $L$ y $b\le y^2$.

## 3. Exclusión de ambas alternativas

Suponga primero que toda recta por dos puntos de $C$ contiene un punto
de $B$. Si $C$ está en una recta $L$, hay a lo sumo $q+1$ puntos de
$B\cup C$ en ella y a lo sumo $x^2$ fuera. Así
$$
 q^2-q+4\le(q-x)^2+q+1+x^2,\qquad 2x(q-x)\le2q-3.
$$
Pero $1\le x<q/2$. La primera cota es (2) y la segunda se sigue de
$a\ge n_0/3>q^2/4$. En ese intervalo $2x(q-x)\ge2q-2$.

Si $C$ no es colineal, tome un triángulo de puntos de $C$. Cada lado
contiene al menos $b-x^2$ puntos de $B$ y no se repiten en lados
distintos porque los vértices son de $C$. Resulta $2b\le3x^2$, de
donde
$$
 q^2-q+4\le(q-x)^2+3x^2,\qquad 2x(q-2x)\le q-4.
$$
Se tiene $1\le x\le4q/9$, pues $n_0/3\ge25q^2/81$ por
$2q^2-27q+108>0$. Por concavidad el lado izquierdo de la segunda
desigualdad es al menos el mínimo de $2q-4$ y $8q^2/81$. Ambos
superan $q-4$.

Queda una recta $L$ por dos puntos de $C$ sin puntos de $B$. Entonces
$b\le y^2$ da
$$
 q^2-q+4\le(q-y)^2+q-1+2y^2,\qquad y(2q-3y)\le 2q-5.                \tag{4}
$$
Por (2) se tiene $y\ge q-\sqrt{(q-1)(q-2)}>3/2$. Para $q\ge8$ vale
$y\le5q/9$ porque $11q^2-108q+189\ge0$ y $a\ge n_0/3$.
Para $q=7$ vale la misma cota por $a\ge16$.
En ese intervalo, por concavidad $y(2q-3y)$ es al menos el mínimo
de $3q-27/4$ y $5q^2/27$. Ambos superan $2q-5$ cuando $q\ge7$.

Para $3\le q\le6$ basta usar (3) sin raíces. Se precisa
$$
 \lceil n_0/3\rceil\le a\le(q-1)^2,\quad
 ij\ge\lceil(n_0-a)/2\rceil,\quad (q-i)(q-j)\ge a-q+1.              \tag{5}
$$
Fijado $i\le j$, el máximo para $a+2ij$ bajo la última cota se
obtiene con $a=(q-i)(q-j)+q-1$, o con $(q-1)^2$ si es menor.
La tabla da las parejas que permiten (5). Se puede reproducir
recorriendo $1\le i\le j<q$, usando $a\ge\max(\lceil n_0/3\rceil,n_0-2ij)$.

| $q$ | $n_0$ | mínimo de $a$ | $(i,j)$ | $a$ posible |
|---:|---:|---:|:---:|:---:|
| 3 | 10 | 4 | ninguna | |
| 4 | 16 | 6 | ninguna | |
| 5 | 24 | 8 | $(3,3)$ | 8 |
| 6 | 34 | 12 | ninguna | |

En el caso de orden cinco todos los colores tienen ocho puntos. La
recta $L$ contiene al menos cuatro de $A$ por (3) y dos de $C$, luego
exactamente esas cantidades. Al intercambiar $A$ y $C$ se puede usar
la misma recta, que sigue sin puntos de $B$. Ahora debería tener al
menos cuatro puntos de $C$, contradicción. Esto prueba la cota.
$\square$

## 4. El primer número de borrados que permite una excepción

Tome un triángulo de vértices $u,v,w$ y $q\ge3$. Coloree de $C$ los
puntos $u,v$, de $B$ los otros $q-1$ puntos de la recta $uv$ y el
punto $w$, y de $A$ los puntos exteriores a la unión de los tres lados.
Borre los $2q-2$ puntos interiores de los otros dos lados, es decir,
todos sus puntos salvo los vértices. Cada recta que encuentra a $B$
y a $C$ es un lado, luego evita $A$. Ningún color es unitario.
La clase $B$ ya tiene rango tres y $A\cup C$ no está en una recta.
Una extensión completa tampoco tendría ninguna de las dos formas,
lo que contradice lo probado para cero borrados.

## 5. Aplicación a los árboles de corrango tres

Sea $q\ge3$. Considere las etiquetas y el reparto de OS, §§3 y 4,
para el plano completo $\Pi$. Se aplican en particular a toda
M-partición con pesos que cumplen la condición (4) de OS. Llamemos
déficit de un nodo al número de puntos del plano que no están en su
etiqueta $S$. Las partes son los tres colores de la etiqueta.

**Hijos forzosos.** Si un hijo tiene déficit a lo sumo $q$, es interno.
En efecto, para todo antepasado, de déficit $d<q$, la unión de dos
partes cualesquiera contiene al menos $q+1-d$ puntos. En el primer
tipo del teorema, cada una de las otras dos partes contiene
al menos $q-d$ puntos de una recta por el punto único. En el segundo tipo, los dos colores sobre una
recta reúnen todos sus puntos presentes, pues no puede haber un tercero.
El color exterior contiene al menos $q^2-d$ puntos.

Por tanto un conjunto $D$ obtenido omitiendo a lo sumo $q$ puntos
del plano, contenido en tal antepasado, no puede evitar dos de sus
partes. Tiene rango tres por su tamaño y debe recibirlo algún nodo.
Si evita una parte, solo se puede continuar hacia el hijo que la
excluye. Aplicado a la etiqueta del hijo del enunciado, esto obliga
a recorrer su camino desde la raíz. Un descendiente estricto del hijo
ya no podría contener la etiqueta entera. Esto prueba la afirmación.

**El árbol sobre el exterior de una recta.** Fije ahora cualquier
recta $L$ y ponga $U=\Pi\setminus L$. Conserve solo los nodos internos
que tienen todos los puntos de $U$. Forman un árbol con la misma raíz
porque al ascender las etiquetas crecen. Escriba $U\cup X$ para la
etiqueta de un nodo conservado, con $X\subseteq L$.

Hay un único nodo que recibe a $U$, pues este conjunto tiene rango tres.
Es terminal en el árbol conservado. Denote por $Z$ su parte en $L$,
es decir, su etiqueta es $U\cup Z$. Los otros nodos tienen exactamente
una de estas dos formas.

- Si $U$ ve un solo color, las partes son $U$ y dos partes no vacías
  de $X$ que lo dividen. Hay dos hijos conservados, con esas dos partes
  respectivas sobre $L$.
- Si $U$ ve dos colores, el color restante es un solo punto $p\in X$.
  Las rectas por $p$ distintas de $L$ dividen a $U$ en grupos de un solo
  color por recta. Hay un hijo conservado con parte $X\setminus\{p\}$
  sobre $L$, salvo si $X=\{p\}$, en cuyo caso puede no haberlo.

Para la primera afirmación, $L$ no puede presentar los tres colores.
Cada hijo indicado omite a lo sumo $q$ puntos del plano y es interno
por lo anterior. Para la segunda, si hubiera dos puntos del tercer
color en $X$, las dos familias de rectas por esos puntos, excluida
$L$, serían monocromáticas sobre $U$ recta por recta. Cada recta de
una familia corta en $U$ a cada recta de la otra. Esto obligaría a
usar un solo color en $U$. La afirmación sobre el hijo se deduce otra
vez del déficit cuando queda algún punto de $X$. Un nodo con $X$
vacío tiene que ser el que recibe a $U$.

En particular hay exactamente $q+1-|Z|$ nodos de la segunda forma.
Cada uno quita un punto de la parte sobre $L$, mientras los de la
primera la reparten sin repeticiones. Esto cuenta también la retirada
del último punto cuando no hay hijo conservado.

Para verlo en la primera división, si la raíz reparte una recta
$L$ entre dos colores y deja el exterior en el tercero, tiene dos
hijos conservados. Como máximo uno de ellos puede usar los tres colores
sobre el exterior. Los demás pasos que todavía contienen todo ese
exterior obedecen las reglas anteriores. Estas condiciones no aseguran
la disjunción geométrica de las cajas ni su existencia.

## 6. Clasificación en la igualdad

**Refuerzo a mano.** Para $q\ge3$, toda coloración que no se extiende
con exactamente $2q-2$ borrados tiene la forma del §4, salvo nombres
de los colores. Usamos $n_1=q^2-q+3=a+b+c$. Conservamos el orden de
los colores y las cantidades del §2. Siguen valiendo (2) y (3), pues
tampoco ahora pueden darse los dos tipos del §1.

Suponga que todas las rectas por dos puntos de $C$ contienen algún
punto de $B$ y que $C$ es colineal en $L$. En el primer argumento del
§3 se obtiene ahora $2x(q-x)\le2q-2$. Como $a\ge n_1/3>q^2/4$, se
tiene $1\le x<q/2$. Así $x=1$ y todas las cotas son igualdades. En
particular $L$ se ha llenado de $B$ y $C$, hay un solo punto $w$ de
$B$ en el exterior y $a=(q-1)^2$. Dos puntos de $C$ con $w$ determinan
un triángulo cuyos lados ya dejan sitio justo para $A$ fuera de ellos.
Un tercer punto de $C$ obligaría a evitar además otra recta por $w$,
que tiene $q-1$ puntos fuera de esos lados. Esto es imposible. Se
obtiene precisamente el §4.

En el caso de todas las rectas por dos puntos de $C$ con algún punto
de $B$, pero $C$ no colineal, la cuenta del §3 da
$2x(q-2x)\le q-3$. Para $q\ge9$ aún vale $x\le4q/9$ por
$2q^2-27q+81\ge0$, y el mínimo de $2q-4$ y $8q^2/81$ supera $q-3$.
Si hay una recta por dos puntos de $C$ que evita $B$, (4) se cambia
a $y(2q-3y)\le2q-4$. Para $q\ge9$ se tiene $3/2<y\le5q/9$, ahora
por $11q^2-108q+162\ge0$, y el mínimo de $3q-27/4$ y $5q^2/27$
supera $2q-4$.

Para $3\le q\le8$ queda esta tabla. Se obtiene como la de (5) con
$n_1$ en vez de $n_0$. La segunda columna da el intervalo de $a$.
La tercera da el mínimo, en ese intervalo entero, de
$2\lceil(n_1-a)/2\rceil-3(q-\sqrt a)^2$, redondeado hacia abajo
a una cifra decimal. Su positividad excluye $2b\le3x^2$.
Las dos últimas columnas son para la recta que evita $B$.

| $q$ | $a$ | cota inferior | $(a,b,c)$ | $(i,j)$ |
|---:|:---:|---:|:---:|:---:|
| 3 | 3 a 4 | 1,1 | $(3,3,3)$ | $(2,2)$ |
| 4 | 5 a 9 | 0,6 | $(5,5,5)$ | $(2,3)$ |
| 4 | 5 a 9 | 0,6 | $(7,4,4)$ | $(2,2)$ |
| 5 | 8 a 16 | 1,8 | $(8,8,7)$ | $(3,3)$ |
| 6 | 11 a 25 | 0,3 | $(11,11,11)$ | $(3,4)$ |
| 7 | 15 a 36 | 0,6 | $(15,15,15)$ | $(4,4)$ |
| 8 | 20 a 49 | 2,6 | ninguno | |

En cada fila con pareja $(i,j)$ se tiene $(q-i)(q-j)=a-q+1$.
Así la recta tiene exactamente dos puntos de $C$ y $q-1$ de $A$.

- Si $a=b=c$ y $q>3$, intercambie $A$ y $C$ en esa recta. Debería
  tener $q-1>2$ puntos de $C$, contradicción.
- Si $q=3$ hay tres puntos de cada color. Toda recta por dos de $C$
  contiene dos de otro color por la misma tabla, pues se puede
  intercambiar $A$ y $B$. Los tres puntos de $C$ no son colineales.
  Sus tres lados necesitarían tres parejas disjuntas de los otros
  colores, cada pareja de un solo color. Solo hay lugar para dos.
- Para $(8,8,7)$ en orden cinco, aplique (3) en la misma recta a dos
  puntos de $A$, con los ocho de $B$ fuera. Si $ij\ge8$ y $i,j<5$,
  entonces $(5-i)(5-j)\le4$, pero hay cinco de $C$ fuera.
- Para $(7,4,4)$ en orden cuatro, una recta por dos puntos de $C$
  que encontrara $B$ tendría al menos tres de $B$, pues $x^2<2$.
  Al intercambiar $B,C$ tendría también al menos tres de $C$, imposible.
  Luego cada recta por dos de $C$ tiene tres de $A$, por la tabla.
  Tampoco una recta por dos de $B$ encuentra a $C$. Desde un punto
  de $C$ se requerirían cuatro rectas distintas a los puntos de $B$
  y otras tres a los demás de $C$, pero solo hay cinco.

Esto agota los casos. $\square$

## 7. Controles auxiliares

El [programa](control_colores_con_puntos_borrados.py) reproduce con
enteros las tablas de los §§3 y 6. Para la tercera columna del §6,
multiplica por diez y toma la raíz cuadrada entera de $3600q^2a$
para el único término con raíz.

En el [registro](colores_con_puntos_borrados.log) se recorren también
los planos sobre los cuerpos de dos y tres elementos, con hasta $2q-2$
borrados, sin distinguir permutaciones de los colores. Los cuatro
recuentos por tipos corresponden en orden a ninguna condición del §1,
solo la segunda, solo la primera y ambas. En orden tres con cuatro
borrados quedan 702 excepciones, tantas como triángulos con un lado
escogido. Se prueban además los ejemplos del §4 para todos los
triángulos con lado escogido en los planos de órdenes tres y cinco.
