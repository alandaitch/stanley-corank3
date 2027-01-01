# Centros que pueden tener rango tres

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Un paso sin hipótesis de colinealidad en el núcleo

Sea $T$ un conjunto de $r\ge2$ puntos de un matroide simple $N$ de rango tres. Sus pesos enteros positivos son propios. Sea $D$ su masa y $B$ su peso máximo. Los otros $k\ge1$ puntos forman $Q$ y tienen peso entero positivo común $w$.

**Hipótesis geométrica.** Ninguna recta que toque $Q$ contiene dos puntos de $T$. Para las rectas contenidas en un solo conjunto no hay cota. Tampoco se limita la cantidad de puntos de $Q$ en una recta mixta.

En $T$ de rango tres suponemos que para cada orden de sus puntos existe un ideal puro de la serie del dual de la expansión de $T$ cuya proyección en $x,y$ cabe en la escalera de ese orden de los pesos. Puede ser un ideal distinto por orden. Si $T$ tiene rango dos, usamos el vacío. Recordamos que para una lista de masa $D$ la escalera es la unión de los rectángulos
$$
 x<l,\quad y<D-l
$$
sobre las sumas parciales propias $l$. Las coordenadas son exponentes enteros no negativos.

**Teorema.** En estas condiciones vale Stanley si $k$ es suficientemente grande en función solo de $r$. También vale en cualquier tamaño en que se obtenga la pila de §2 para los datos exteriores. Si $w\ge B$, el ideal resultante satisface la misma hipótesis sobre la proyección para todos los órdenes simultáneamente.

En particular, para cada $r$ fijo se admiten **dos pesos de cualquier tamaño relativo**, uno en $T$ y otro en $Q$, siempre bajo la hipótesis geométrica y con $k$ suficientemente grande. Se admite incluso un peso distinto adicional en un punto de $T$ por §3.

## 2. Cambiar las rectas internas

Reemplazamos todas las rectas internas de $T$ por una sola con todos sus puntos. Dejamos las demás como estaban. Cada par sigue estando en exactamente una recta, por la hipótesis geométrica. La nueva geometría es simple de rango tres porque hay dos puntos de $T$ y uno en $Q$. Denotamos por $N_0$ este matroide.

Usamos una pila para $N_0$ de las de [RECTA_TRANSVERSAL, §1](RECTA_TRANSVERSAL.md). Tiene $k$ pisos de espesor $w$ en el eje $z$. El piso $s$ es la escalera de una lista de masa $D+(k-s)w$. Hay una parte por centro con su peso y un incremento no negativo. El resto son partes de masa múltiplo de $w$. Las escaleras son anidadas. La serie es la del dual de la expansión de $N_0$. Para $k$ suficientemente grande existe esta pila por [CENTROS_FIJOS, §2](CENTROS_FIJOS.md), con $d=0$. En tamaños finitos se puede usar, por ejemplo, la tabla de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md) o la de [TABLA_GENERAL](TABLA_GENERAL.md), con los datos de $N_0$.

El último piso tiene masa $D$. Las partes de centro son por tanto individuales y no queda ninguna otra parte. Tomamos el ideal $G_T$ del orden que resulta en ese piso. Encima de la pila, desde $z=kw$, colocamos $G_T$ trasladado $kw$ en $z$. La inclusión de la proyección verifica el cierre al cruzar la unión. Los maximales de la pila y los de la pieza trasladada tienen grado $D+kw-3$. Esto da pureza.

La serie del dual cambia en exactamente
$$
 u^{kw} H_T(u),
$$
con $H_T$ la serie del dual de la expansión de $T$, o cero en rango dos. En efecto, los soportes que tocan $Q$ generan en $N$ exactamente cuando generan en $N_0$. Si tienen al menos dos puntos de $T$ generan en ambos. Los demás usan las mismas incidencias. Los soportes contenidos en $T$ nunca generan en $N_0$. En $N$ generan precisamente cuando generan en la restricción. La [fórmula por conjuntos generadores](../h-salto/ASINTOTICO.md) da el factor de la masa omitida $kw$. Es exactamente la contribución de la pieza agregada.

Si $w\ge B$, la proyección de la unión en $x,y$ es su primer piso. Sus exponentes cumplen
$$
 x+y\le D+kw-w-2 .
$$
Para cualquier orden de los pesos de la unión, el primer extremo que supera $x$ mide a lo sumo $x+w$. Por la desigualdad es propio y deja altura suficiente para $y$. Esto prueba la última afirmación. $\square$

## 3. Bases y repetición

Para obtener todas las inclusiones en $T$ basta un solo ideal con
$$
 x+y\le D-B-1 .
$$
Es el invariante (I) de [REDUCCION_PESOS](REDUCCION_PESOS.md), con ejes permutados. La misma cuenta del primer extremo lo verifica. Con un solo peso $b$ en $T$ sirve el ideal de [D′](../../continuacion-2026-11-27/informe.md) dilatado por $b$. En efecto los exponentes unitarios suman a lo sumo $r-3$, por lo que la proyección suma a lo sumo $(r-1)b-2$.

**Una excepción en la base.** Sea $a$ el peso de un punto $p$ de $T$ y $b$ el peso de los demás. Aquí usamos [CIERRE_H](CIERRE_H.md), con asistencia de cómputo. Hace falta una propiedad de la construcción. Si $T-p$ tiene rango tres, [PARED_H, §1](PARED_H.md) y [su revisión](REVISION_PARED_H.md) extraen de las distintas ramas del cierre los datos de un pegado con una pared. Se aplica [ASINTOTICO, §2](../h-salto/ASINTOTICO.md). Se usa una franja de longitud $a$ en un eje con sección dilatada en los otros dos por bloques de lado $b$. Después hay un ideal trasladado $a$ en el primer eje, dilatado en los tres por bloques de lado $b$. En el casi lápiz con $T-p$ colineal solo hace falta la franja.

Así todo maximal está a altura al menos $a-1$ en el primer eje y al menos $b-1$ en los otros dos. Esto vale también para las celdas de la franja, pues cada una puede avanzar hasta el extremo de su bloque. Al proyectar perpendicularmente a un eje de longitud de bloque $\max(a,b)$, la suma de los dos exponentes restantes es a lo sumo $D-\max(a,b)-2$ por pureza. Se obtiene la inclusión pedida.

**Dos excepciones en la base.** El argumento se extiende a dos puntos de pesos $a,c$ y un resto de peso $b$ cuando se obtiene el pegado de [CUBO](../h-salto/CUBO.md) por dos paredes con el resto dilatado por $b$. Cada exponente de un maximal es al menos $a-1,c-1,b-1$ en el eje respectivo. En los dos ejes especiales se puede avanzar hasta el fin de la franja propia o ya se superó. En el otro eje todas las piezas se dilatan por $b$, incluida la arista. Esto vale también con el resto colineal y ambos especiales fuera de su recta. Si alguno de ellos está en esa recta se aplica el caso siguiente. Por eso sirven las construcciones de [CUATRO_BORDES](CUATRO_BORDES.md) y [DOS_ASINTOTICO](DOS_ASINTOTICO.md) cuando se cumplen sus respectivas hipótesis.

**Otros ejemplos.** Si $T$ tiene a lo sumo una recta de tamaño mayor que dos, se admiten pesos arbitrarios en $T$. Para un orden prescrito se borran de a uno los puntos exteriores a esa recta, hasta dejarla sola. Si todas son de tamaño dos se elige una pareja como recta final. Cada contracción da los pesos individuales de los restantes. Se usa el orden inducido y el espesor del punto borrado. Cada corte de una lista abreviada se apoya en el corte anterior igual o desplazado en el peso eliminado. Esto incluye el paso desde la lista prescrita al primer piso. La pila realiza la serie por borrado y contracción y todas las inclusiones requeridas.

**Iteración.** Partimos de una base como las anteriores. Se pueden añadir sucesivamente clases de peso común, cada una de peso al menos el máximo anterior, salvo la última que admite cualquier peso. En cada paso se exige la hipótesis geométrica respecto de la unión anterior y una pila para la geometría modificada de ese paso. En particular, basta que cada clase sea suficientemente grande en función del número total de puntos anteriores. No se fija el número de clases.

## 4. Qué sigue faltando

Una vez fijada la pila, bastaría la inclusión en el orden que aparece en su último piso. Saber que existe alguna realización pura de la base no asegura esa inclusión. Tampoco se puede reemplazar $T$ por una recta cuando un punto de $Q$ pertenece a la recta de dos puntos de $T$. El par de estos dos puntos quedaría entonces en dos rectas, y cambiaría la cuenta de los soportes generadores que tocan $Q$.

[Revisión independiente](REVISION_EXTENSION_CENTROS.md).
