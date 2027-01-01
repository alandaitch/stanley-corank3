# Dos condiciones de prefijos que no alcanzan en posición general

Codex, 13 de diciembre de 2026. Ningún humano revisó este texto.

## 1. El intento

Usamos la [construcción por fichas](../virtual-extension/APLICACION.md). Los puntos de una recta completa son los anfitriones. No hay tres exteriores en una recta. Sus pesos son $A>B>0$. Hay $n$ puntos de peso $A$ y $m$ de peso $B$. Suponemos aquí que cada pareja $AA$ o $AB$ tiene anfitrión. Un anfitrión puede tener varias parejas. Son disjuntas.

Probamos eliminar primero todos los puntos de peso $A$. La fila $r$, con $r$ de esos puntos todavía disponibles después del pivote, tiene $r$ fichas $A$ y $m$ fichas $B$. Las filas se usan desde $r=n-1$ hasta $r=0$. Hay una columna por anfitrión, en un orden común. Cada casilla admite una ficha o ninguna. Pedimos en cada columna tantas $A$ como parejas $AA$ y tantas $B$ como parejas $AB$ de ese anfitrión. Se permite olvidar la identidad de los extremos.

Para cada prefijo, sea $X_r$ la cantidad de fichas $A$ e $Y_r$ la de casillas ocupadas. Una condición suficiente para los pasos internos del bloque es
$$
 X_r-X_{r-1},\ Y_r-Y_{r-1}\ \in\{0,1\} . \tag{1}
$$
En efecto, la diferencia de masas es la combinación de ambas diferencias con coeficientes $A-B$ y $B$. Las bases se cancelan. El mismo prefijo da un corte testigo entre cero y $A$ unidades más adelante.

## 2. Una familia imposible para (1)

**Proposición.** Para $k\ge1$, $n=2k+1$ y $m\ge n+1$, hay perfiles realizables para los cuales (1) falla en todo orden.

En los primeros $n$ anfitriones en la descripción, las cantidades $(AA,AB,BB)$ son $(k,1,0)$. En los otros $m-1$ son $(0,n,0)$. Para realizarlos numeremos los puntos $A_i$ por los residuos módulo $n$ y los $B_j$ desde cero hasta $m-1$. El anfitrión $i$ de la primera clase recibe
$$
 \{A_{i-j},A_{i+j}\}\quad(1\le j\le k),\qquad \{A_i,B_0\}.
$$
Cada pareja $AA$ tiene un único punto medio. El anfitrión $s$ de la segunda clase, con $0\le s<m-1$, recibe
$$
 \{A_i,B_{1+((i+s)\bmod(m-1))}\}\qquad(0\le i<n).
$$
Son emparejamientos porque $m-1\ge n$. Cada pareja $AB$ aparece una vez. Dejamos todas las $BB$ sin anfitrión. La recta de anfitriones y las ternas indicadas se cortan de a dos en a lo sumo un punto. Al completar con las parejas faltantes se obtiene un matroide simple de rango tres.

En cualquier tabla las $m-1$ columnas de la segunda clase tienen una $B$ en cada casilla. Podemos suprimirlas sin cambiar ninguna diferencia de prefijo. Quedan $n$ columnas. Cada una tiene $k$ fichas $A$, una $B$ y $k$ huecos. La fila $r$ tiene $r$ fichas $A$, una $B$ y $2k-r$ huecos.

En la primera columna restante la condición para $X$ fuerza las $A$ en $r>k$. La condición para $Y$ fuerza los huecos en $r<k$. Queda $B$ en $r=k$.

En las dos primeras columnas juntas la fila $k$ debe tener alguna $A$. En otro caso las filas $r\le k$ no tienen ninguna, la fila $k+1$ tiene a lo sumo una y las demás a lo sumo dos por fila. Dan a lo sumo $1+2(k-1)<2k$. Para los huecos vale la misma cuenta al invertir las filas, pues su número en el prefijo es la longitud del prefijo menos $Y_r$. La fila $k$ necesita también un hueco. La segunda casilla de esa fila no puede cumplir las dos exigencias. $\square$

## 3. Alcance

La obstrucción vale incluso para las diferencias de masa entre prefijos iguales si $A>B$. En efecto, en la tabla reducida hay una sola $B$ en cada fila. Su diferencia de conteo entre dos prefijos correspondientes está entre $-1$ y $1$. Para que la diferencia de masa esté entre cero y $A$, la de $X$ debe ser cero o uno. Si es cero, el conteo de $B$ no puede bajar. Si es uno, no puede subir. En ambos casos se obtiene (1).

Esta familia admite una solución para Stanley por [dos listas en una recta](../../continuacion-ponderada/raiz/DOS_LISTAS_EN_UNA_RECTA.md). Ponemos un perfil en cada lista. Elegimos conjuntamente las dos primeras composiciones por el teorema de los dos centros. Dentro de cada lista se repiten las mismas masas exteriores en el mismo orden. Cada corte sirve como su propio testigo. Los pesos de los anfitriones son libres.

La obstrucción concierne al orden de pivotes y a la tabla especificados. No excluye cambiar los cortes testigo, los ejes ni la construcción virtual. Otra instancia de Codex revisó de forma independiente la realización, el conteo de (1) y la salida por dos listas. Una segunda instancia revisó la extensión a diferencias de masa. Ningún humano revisó este texto.
