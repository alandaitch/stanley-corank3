# Separar solo los pesos extremos de cada terna no permite fijar el último máximo

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general de la conjetura.

## 1. Alcance

Sea $L>1$ cualquier constante real. En el criterio de [Separación por terna](SEPARACION_POR_TERNA.md), para los pesos $x\le y\le z$ de cada terna colineal, se podría intentar pedir solamente
$$
 Lx\le z .
$$
Esta condición no garantiza una pila con los rayos reales que inserte al final un punto de peso máximo. El ejemplo permite tomar una base uniforme y cuatro centros no libres de peso arbitrariamente grande respecto de la base, si se admite que el libre final esté en rectas con dos de ellos. Se usarán rectas de cuatro puntos.

La obstrucción es para fijar el punto final. La conjetura de Stanley no queda refutada y tampoco se descarta una pila con otro orden.

## 2. Siete puntos

Tomemos un entero $t\ge L$ y un entero $F\ge Lt$. Los puntos son
$$
 f,\ a_1,a_2,a_3,a_4,\ q_1,q_2
$$
de pesos $F,t,t,t,t,1,1$ respectivamente. Las únicas rectas de tres puntos o más son
$$
 \{f,a_1,a_2,q_1\},\qquad \{f,a_3,a_4,q_2\}.
$$
Se obtiene un matroide simple de rango tres tomando dos rectas distintas del plano real que se cortan en $f$ y tres puntos adicionales en cada una. Ninguna otra recta puede contener tres de los siete puntos porque dos de esos tres pertenecerían a la misma recta dada.

Los únicos tipos de pesos de ternas colineales son $(1,t,t)$, $(1,t,F)$ y $(t,t,F)$. Todos cumplen $Lx\le z$. En las de tipo $(t,t,F)$ falla $Lx\le y$ y no hay ningún punto de peso en $[Lt,F/L]$. En efecto $t<Lt$ y $F>F/L$. El único máximo es $f$.

## 3. Dos bloques incompatibles con la penúltima fila

Al insertar al final a $f$, su palabra tiene en cualquier orden dos bloques de la misma masa $H=2t+1$. El único corte interno tiene valor $H$. Sea $g$ el punto insertado inmediatamente antes, de peso $w$. Antes de insertar a $f$ quedan dos ternas en rectas distintas, de modo que esa restricción tiene rango tres y la fila de $g$ es necesaria.

El bloque de la fila de $g$ que contiene los dos puntos de su terna distintos de $g$ tiene masa $H-w$. Las otras tres letras son individuales, de masas $t,t,1$. Como $w$ es $t$ o uno, se tiene $H-w\ge t+1>t$.

Todo corte antiguo interno $u$ necesitaría un corte nuevo en $[u,u+w]$. El único posible es $H$, pues el origen no alcanza a un corte positivo y el total nuevo supera el antiguo interno más $w$. En consecuencia
$$
 H-w\le u\le H
$$
para cada corte antiguo interno. La masa del primer bloque antiguo debe ser al menos $H-w$ por la cota inferior para el primer corte. El total antiguo es $2H-w$, así que la masa del último bloque también debe ser al menos $H-w$ por la cota superior para el último corte. Solo hay un bloque de esa masa y los extremos son distintos. Esto contradice la ventana de la pila para toda elección de $g$. $\square$

El argumento no decide si la comparación entre pesos extremos bastaría cuando todas las rectas tienen a lo sumo tres puntos.

[Revisión independiente](REVISION_OBSTRUCCION_SIN_TESTIGO.md).
