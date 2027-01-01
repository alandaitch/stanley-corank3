# Revisión de las dos columnas no binarias

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** Revisé [COLUMNAS_RAYOS, §5](COLUMNAS_RAYOS.md) por lectura. Las dos afirmaciones son correctas. El control no usa cómputo. Verifiqué también el enlace con el lema binario y la cota de la §4.

## 1. Particiones y entradas

Cada rayo aporta una copia de cada entero desde cero hasta su tamaño menos uno. Los ceros corresponden a los grupos, pues cada grupo de tamaño $a$ aporta $a-1$ entradas positivas. Para una recta enteramente en $Q$ agregamos un grupo unitario por punto exterior a la recta dentro de $Q$. Este paso solo explicita los ceros que ya tenía la columna.

Sea $x=x_{rj}$ en el orden no decreciente, con la primera fila de índice cero. Las cantidades de entradas estrictamente menores y mayores que $x$ son respectivamente
$$
 \sum_F\min(|F|,x), \qquad \sum_F(|F|-1-x)^+.
$$
Tienen cotas superiores $r$ y $n-1-r$, aun en los empates. Para $0\le x<s_j$ se tiene $\min(|F|,x)\ge |F|x/s_j$. Por tanto
$$
 \sum_j x_{rj}\le (r/n)\sum_j s_j.
$$
Aquí y en adelante se suman solo las columnas no binarias. Para suma de tamaños de hasta $n+1$ el lado derecho es a lo sumo $r+r/n<r+1$. La suma entera es a lo sumo $r$. Esto incluye $r=0$ y $r=n-1$.

## 2. La condición de las cargas

El aporte de $F$ a $2C_j-nx$ es $|F|(|F|-1-x)$. Si es negativo se puede descartar para acotar por arriba. Si es positivo basta reemplazar $|F|$ en el primer factor por $s_j$. Con el conteo de entradas mayores queda $2C_j-nx\le s_j(n-1-r)$. Restar la suma de estas desigualdades de $n(n-1-r)$ da
$$
 2\sum_i d_i-nd_r\ge(n-1-r)(n-\sum_j s_j).
$$
Así, para $\sum_j s_j\le n$, se obtiene $\sum_i d_i\ge nD/2$ con $D=\max_i d_i$. La estimación no necesita que $d_r$ crezca con $r$. El argumento de la §4 necesita solo la cota con $D$ y la no negatividad.

En detalle, basta $\sum_i d_i\ge D\lfloor n/2\rfloor$. Cada columna binaria tiene unos en cantidad a lo sumo $\lfloor n/2\rfloor$ por disjunción de sus pares. Para $1\le h\le D$,
$$
 \sum_i\min(h,d_i)\ge \frac hD\sum_i d_i\ge h\lfloor n/2\rfloor.
$$
Para $h>D$ alcanza la igualdad entre las sumas de márgenes. Si $D=0$ esa igualdad fuerza que todas las cargas sean cero. Con lista binaria vacía no hay cortes de flujo por verificar. Los saltos disjuntos dentro de cada lado permiten aplicar la §3 entre los dos estados de la §4.

## 3. Dos columnas en el borde

Dos grupos de columnas distintas comparten a lo sumo un punto. Un par común determinaría una misma recta de $N$, que no puede figurar en dos columnas. Esto cubre también las columnas de base cero. Para dos columnas podemos usar listas de una columna cada una, aun si comparten posiciones de salto.

Sean $s\le t$ sus mayores tamaños. Se tiene $s+t\le n+1$. En la igualdad, un grupo máximo de cada columna cubre junto con el otro todo $Q$ y la intersección tiene tamaño uno. Cualquier otro grupo de la primera columna está contenido en el máximo de la segunda, por lo que es unitario. Vale lo mismo al intercambiar las columnas.

Las entradas son entonces $(r+s-n)^+$ y $(r+t-n)^+$. El residuo crece como $r$ hasta $s-1$, vale $s-1$ de $s-1$ a $t-1$ y luego decrece como $n-1-r$. Esto incluye $s=t$, con meseta de un punto. Restando las cargas de las dos columnas a $\binom n2$ se obtiene $(s-1)(t-1)$. Puesto que $t\ge\lceil(n+1)/2\rceil$, vale $t-1\ge\lfloor n/2\rfloor$. Es exactamente la cota suficiente del apartado anterior.

El redondeo de la §5 garantiza la no negatividad con $\sum_j s_j=n+1$. Para (F), la prueba de ese borde que revisé usa que hay dos columnas no binarias. No extiendo esa conclusión a un número arbitrario de columnas en la igualdad.
