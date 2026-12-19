# Tres centros con pesos distintos y lados prescritos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Dos criterios

Sean $U,V,W$ tres centros de pesos enteros positivos arbitrarios $A,B,C$. Pueden ser colineales. Los demás puntos $q_1,\ldots,q_n$ tienen pesos enteros positivos $b_1\le\cdots\le b_n$. En el matroide simple de rango tres, toda recta de al menos tres puntos que toca un $q_i$ es una terna con un centro y dos de esos puntos.

Fijamos el orden $U,V,W$ de los centros. En la fila $i$ anotamos los índices anteriores de los vecinos de $q_i$ por cada centro. Por $U$ llamamos $x_i$ al índice, por $V$ lo llamamos $d_i$ y por $W$ lo llamamos $y_i$. Ponemos cero cuando el vecino correspondiente no existe. Los índices positivos de una fila son distintos. Sea
$$
 S_i=\{1,\ldots,i-1\}\setminus\{d_i\}.
$$
Si $x_i>0$, ese índice debe quedar a la izquierda. Si $y_i>0$, debe quedar a la derecha.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura si se cumple cualquiera de los dos criterios siguientes para algún orden de los centros y de los empates de peso.

1. **Parejas por posición.** En cada $S_i$ ordenado de mayor a menor índice, hacemos parejas de posiciones $1,2$ y $3,4$ y así sucesivamente. Puede quedar una última posición sola. En cada pareja se usan lados opuestos. La posición impar elige el lado inicial de la pareja, también en la pareja incompleta. Pedimos poder satisfacer los lados prescritos y la siguiente regla. Entre las filas $i$ e $i+1$ se conserva el lado de la posición impar $r$ cuando
$$
 d_i<i-r\le d_{i+1}. \tag{1}
$$
2. **Diferencias de recuentos.** Se admite la prueba por desigualdades de §4. Incluye el criterio 1.

Para el primer criterio basta identificar las posiciones impares ligadas por (1) y comprobar que ninguna clase recibe dos lados incompatibles. Las posiciones pares prescriben a la impar de su pareja el lado opuesto al propio. La regla se aplica a posiciones existentes en ambas filas. En (1) esto ya se deduce de las desigualdades.

En particular, basta que para cada posición impar $r$, en cada tramo de filas ligado por (1) haya a lo sumo una fila con prescripciones sobre la pareja de $r$. Una sola fila nunca causa conflicto interno. Por ejemplo, una condición más fuerte es que en cada transición con $d_i<d_{i+1}$ **ninguna de las dos filas tenga prescripciones laterales**. Se permiten sin restricciones los tramos de $d_i$ no creciente entre esos ascensos.

Con centros independientes ya se dispone de [TRES_EMPAREJAMIENTOS](TRES_EMPAREJAMIENTOS.md) sin estos criterios. Con pesos iguales de los centros se dispone de [TRES_CENTROS_ALTERNANCIA](TRES_CENTROS_ALTERNANCIA.md), incluso para centros colineales. El caso de interés aquí es el de centros colineales de pesos propios.

## 2. Condición suficiente por masas

Repartimos $S_i$ en dos listas $L_i,R_i$ respetando los lados prescritos. Basta que las sumas de pesos de las dos listas no disminuyan de una fila a la siguiente. En efecto, ponemos $b_0=0$ y usamos las partes
$$
 A,\quad L_i,\quad B+b_{d_i},\quad R_i,\quad C .
$$
Cada índice de una lista representa su letra individual. Si $x_i>0$ colocamos su letra primera en $L_i$ y la fusionamos con $A$. Si $y_i>0$ colocamos su letra última en $R_i$ y la fusionamos con $C$. Son las masas reales de la contracción de $q_i$. No se permutan los pesos de los centros.

Para pasar de la fila $i$ a la $i+1$, la ventana mide $b_i$. Desde la izquierda el primer corte nuevo junto a $L_{i+1}$ está a lo sumo en $A+b_i$, los saltos siguientes no superan $b_i$ y el último corte está en $A+\operatorname{masa}(L_{i+1})$. Alcanza todos los anteriores de esa lista. Desde la derecha se usa $C$ y la lista derecha. Es la ventana de [TRES_CENTROS_ALTERNANCIA, §4](TRES_CENTROS_ALTERNANCIA.md), con cada extremo fijo en su peso propio.

En rango dos la pieza inicial de los centros es vacía. Si son independientes sirve la caja de lados $A,B,C$, proyectada en el rectángulo de lados $A,C$ de la primera escalera. La pila de losas de espesores $b_i$ da cierre por divisores por la ventana. Da la serie por borrado y contracción y las esquinas de grado igual a la masa final menos tres. Esto justifica la condición suficiente.

## 3. Por qué funcionan las parejas

Para un umbral $t\ge1$ contamos en cada lista los índices no menores que $t$. Si ambos recuentos no disminuyen al pasar de $i$ a $i+1$, para todo $t$, tampoco disminuyen las masas. Se obtiene cada masa sumando los recuentos con coeficientes $b_t-b_{t-1}\ge0$.

Sea $s_i(t)=\#\{j\in S_i:j\ge t\}$. Para $1\le t\le i$ se tiene
$$
 s_{i+1}(t)-s_i(t)=1+\mathbf1_{d_i\ge t}-\mathbf1_{d_{i+1}\ge t}\in\{0,1,2\}. \tag{2}
$$
Para $t>i$ los dos recuentos totales son cero. Las parejas aseguran que, en las primeras $s$ posiciones de una fila, cada lado tiene entre $\lfloor s/2\rfloor$ y $\lceil s/2\rceil$ índices. Si crece $s$, ninguno de los dos recuentos puede bajar porque $\lfloor(s+1)/2\rfloor=\lceil s/2\rceil$.

Si no crece y es par, tampoco cambia ningún lado en cantidad. Si no crece y es impar, por (2) tenemos $d_i<t\le d_{i+1}$ y $r=s_i(t)=i-t$. El excedente de uno pertenece al lado de la posición $r$. Justamente (1) conserva ese lado. Esto prueba el primer criterio.

## 4. Sin agrupar en parejas

Usamos variables $c_{i,t}$ para $1\le i\le n$ y $1\le t\le n+1$. Pedimos las siguientes desigualdades.

- $c_{i,n+1}=0$.
- $0\le c_{i,t}-c_{i,t+1}\le\mathbf1_{t\in S_i}$ para $1\le t\le n$. La diferencia se fija en uno si $t=x_i>0$ y en cero si $t=y_i>0$.
- $0\le c_{i+1,t}-c_{i,t}\le s_{i+1}(t)-s_i(t)$ para $i<n$ y todo $t$.

El segundo criterio es que exista una solución real. Entonces hay una entera. Basta redondear todas las variables hacia abajo porque las cotas de las diferencias son enteras. Se coloca a la izquierda cada índice de $S_i$ con diferencia horizontal uno y a la derecha cada uno con diferencia cero. Al sumar las diferencias, $c_{i,t}$ es el recuento del lado izquierdo desde $t$ y $s_i(t)-c_{i,t}$ el del derecho. Las desigualdades verticales son precisamente la monotonía de ambos. El §2 y la primera observación de §3 prueban el teorema. $\square$

La prueba por diferencias se puede hacer por caminos mínimos. Para cada cota $u-v\le a$ ponemos un arco de $v$ a $u$ de longitud $a$. Usamos un vértice común para el valor cero. Sumamos una fuente con arcos de longitud cero a todos los vértices. Un ciclo de longitud negativa excluye una solución por suma de las cotas. Si no lo hay, las distancias desde la fuente, trasladadas para anular el valor común, satisfacen todas las cotas.

Para un reparto de índices fijo estas condiciones de monotonía de recuentos equivalen a pedir la monotonía de las masas **para todos los pesos exteriores no decrecientes a la vez**. Si un recuento baja para un umbral $t$, basta tomar $b_j=1$ para $j<t$ y un mismo valor suficientemente alto para $j\ge t$. Puede existir otro reparto adecuado para pesos concretos.

## 5. Una obstrucción en los tres órdenes de centro medio

Tomemos los centros en una recta y tres bloques sucesivos de tres exteriores $u,p,q$ cada uno. Usamos pesos exteriores potencias de dos estrictamente crecientes. En cada bloque elegimos como $V$ un centro distinto de los de los otros bloques. Llamamos $U,W$ a los restantes. Las únicas ternas de ese bloque son
$$
 \{u,p,U\},\qquad \{u,q,W\},\qquad \{p,q,V\}.
$$
No hay pares repetidos. Completamos las rectas restantes por pares. Podemos tomar pesos de centros todos distintos.

Para cualquier orden fijo de los tres centros usamos el bloque que tiene en el medio al $V$ de ese orden. Al pasar de la fila de $p$ a la de $q$ se incorpora $p$ pero se lo distingue de inmediato. No se libera ningún distinguido previo. Por lo tanto el conjunto disponible en las dos listas es idéntico. Si las masas de ambos lados no bajan, son idénticas en las dos filas. Por unicidad de sumas de potencias de dos, las listas tienen los mismos índices por lado. Sin embargo $u$ debe estar de lados opuestos en las dos filas. El argumento no cambia al invertir los extremos.

Así ni siquiera la condición de §2 es universal para centros de pesos distintos en orden fijo. La obstrucción solo concierne a esta disposición de las contracciones.

[Revisión independiente](REVISION_TRES_CENTROS_ORDENADOS.md).
