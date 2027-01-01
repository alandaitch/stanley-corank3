# Una pila exterior para rayos de tamaño arbitrario

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea $N$ simple de rango tres. Los puntos de una recta completa $T$ tienen pesos enteros positivos arbitrarios $a_p$. Los $n$ puntos de $Q=N\setminus T$ tienen un mismo peso entero positivo $w$. No hay cota de tamaño para las rectas ni para los rayos. Llamamos rayo por $p\in T$ al conjunto de puntos de $Q$ de una recta por $p$ distinta de $T$.

## 1. Datos y resultado

Armamos columnas con $n$ entradas, por ahora sin orden.

- Por cada $p\in T$ hay una columna de base $a_p$. Cada uno de sus rayos de tamaño $s$ aporta las entradas $s-1,s-2,\ldots,1$.
- Por cada recta de $N$ enteramente en $Q$, de tamaño $s$, hay una columna de base cero con las entradas $s-1,\ldots,1$.
- Se completa cada columna con ceros. Hay a lo sumo $n-1$ entradas positivas pues los rayos de un centro particionan $Q$. La suma de todas las entradas es $\binom n2$, por unicidad de la recta de un par en $Q$.

Llamamos binarias a las columnas de máximo a lo sumo uno. Su carga es la cantidad de unos. Para las demás, anotamos las filas donde aumentan al ordenar las entradas de menor a mayor en filas $0,\ldots,n-1$. Estos son sus **saltos**. Todos miden uno porque una parte de tamaño máximo $h+1$ aporta todos los valores de uno a $h$. En concreto, para cada $i=1,\ldots,h$ hay un salto en $n-\#\{\text{entradas}\ge i\}$.

**Teorema.** Si no se repite ninguna posición de salto entre las columnas no binarias, el vector $h$ del dual de la expansión ponderada es una O-sucesión pura.

**Variante en dos lados.** También basta repartir las columnas no binarias en dos listas sin posiciones de salto repetidas dentro de cada una. En esta variante hay que verificar además las condiciones siguientes. Sean $J_1,J_2$ las dos uniones de saltos, $b_1\ge b_2\ge\cdots\ge b_l$ las cargas binarias y
$$
 d_r=r-|J_1\cap\{1,\ldots,r\}|-|J_2\cap\{1,\ldots,r\}|,\qquad 0\le r<n.
$$
Pedimos $d_r\ge0$ y
$$
 \sum_{j=1}^t b_j\le\sum_{r=0}^{n-1}\min(t,d_r)\qquad (1\le t\le l). \tag{F}
$$
La suma de los $d_r$ es la suma de las cargas. Las listas pueden ser vacías.

Esto permite centros con cualquier cantidad de pares. Con rayos de tamaño a lo sumo tres, una columna con $t>0$ ternas y $b$ pares tiene saltos en $n-2t-b$ y $n-t$. Las rectas enteramente en $Q$ también cuentan. El criterio no presupone dos cadenas de perfiles.

## 2. Por qué sirve una tabla

Sea $k_{rj}$ la entrada de la fila $r$ en la columna $j$. Buscamos un orden de columnas y una permutación interna en cada una tales que $\sum_j k_{rj}=r$ y
$$
 0\le\sum_{j\le c}(k_{rj}-k_{r-1,j})\le1\qquad(1\le r<n,\ \text{todo prefijo }c). \tag{P}
$$

Ponemos $A=\sum_{p\in T}a_p$. En la fila $r$ usamos partes de longitud $\text{base}_j+wk_{rj}$ en el orden elegido. Omitimos las nulas. La suma es $A+rw$ y hay al menos dos partes positivas por los puntos de $T$. Apilamos las escaleras en orden $n-1,\ldots,0$, cada una con espesor $w$. Para cada corte propio de la fila $r-1$, el mismo prefijo en la fila $r$ da un corte entre el pedido y el pedido más $w$. Es propio porque los totales difieren en $w$. Así (P) da el cierre por la [regla de ventanas](../../avances-2026-11-28/estrategia/PROPUESTA.md). El grado de los maximales es $A+nw-3$.

**Serie.** Comparemos con borrar los puntos de $Q$ en cualquier orden real. Si quedan $r$ exteriores después del borrado del pivote, su contracción tiene una clase por recta incidente, de masa igual a la suma de los pesos restantes en ella. Por cada $p\in T$ hay una clase que lo contiene. Al borrar los $s$ puntos de un rayo por $p$, las masas de esa clase son $a_p+(s-1)w,\ldots,a_p$. En una recta enteramente en $Q$ se obtienen $(s-1)w,\ldots,w$ y luego se omite la clase vacía. Es exactamente el multiconjunto global de partes de la tabla, incluso las apariciones de cada base positiva sin aumento.

La suma de las series de las losas reales da la serie pedida, sin exigir que las losas reales encajen. En efecto, al clasificar los soportes generadores según el primer exterior tocado se obtiene la serie de cada contracción multiplicada por $[w]_u u^{(n-1-r)w}$, donde $[w]_u=1+\cdots+u^{w-1}$. Los soportes sin exterior no generan. Para una composición de masa $M$ con $e$ partes positivas $c_i$, la [fórmula de escaleras](../../continuacion-2026-11-27/informe.md) es
$$
 (1-u)^2 H_E=1-\sum_i u^{M-c_i}+(e-1)u^M .
$$
Aquí $M+(n-1-r)w=A+(n-1)w$ es constante. Por eso la suma ponderada de series depende solo de las masas totales por fila y del multiconjunto global de partes positivas. La tabla la conserva. Esto prueba la suficiencia de (P) para Stanley. La pila puede ser virtual.

## 3. El tramo binario entre dos estados

En un prefijo que cumple (P) registramos el conjunto $S\subseteq\{1,\ldots,n-1\}$ de filas donde la diferencia es uno. La fila cero es nula. Así la suma acumulada en cada fila $r$ es $|S\cap\{1,\ldots,r\}|$.

**Lema.** Dados dos estados $S,U$, se puede pasar del primero al segundo usando solo una lista fija de columnas binarias si y solo si hay una matriz binaria con esas cargas de columnas y sumas de filas
$$
 d_r=|U\cap\{1,\ldots,r\}|-|S\cap\{1,\ldots,r\}|.
$$
Para la existencia de la matriz bastan y son necesarias la igualdad de totales, la no negatividad y (F), usando las cargas ordenadas para el control. El orden de las columnas al pegarlas puede ser cualquiera.

*Prueba.* Los márgenes son necesarios. Para obtener una matriz, enviamos flujo de la fuente a cada columna con capacidad igual a su carga. De cada columna a cada fila se admite una unidad. Cada fila envía al destino hasta $d_r$. Si quedan $t$ columnas del lado de la fuente, el menor costo de corte a través de las filas es $\sum_r\min(t,d_r)$. Las columnas del otro lado pagan su carga. Así (F) equivale a que todo corte alcance el total. El flujo máximo entero da la matriz.

Adaptamos el [suavizado de la tabla binaria](../virtual-extension/RESULTADO.md). Sean $P_{rc}$ las sumas de los prefijos de esta matriz, sin las columnas anteriores. Ponemos $\gamma_0=0$ y
$$
 \gamma_r-\gamma_{r-1}=2\mathbf 1_{r\in S}-1.
$$
Entre las matrices de esos márgenes minimizamos primero $\sum_{r,c}P_{rc}^2$ y en empate $\sum_{r,c}\gamma_r P_{rc}$.

Consideremos dos filas consecutivas $r-1,r$. En las columnas donde difieren, alternemos los unos empezando por la fila $r$ si $r\notin S$ y por la fila anterior si $r\in S$. Se conservan las sumas porque $d_r-d_{r-1}=\mathbf 1_{r\in U}-\mathbf 1_{r\in S}$. En cada prefijo la suma de ambas filas queda fija. La alternancia minimiza la suma de sus cuadrados y la baja estrictamente si la diferencia superaba uno en valor absoluto. Cuando la suma es impar, la fila de coeficiente menor recibe la unidad adicional. Esto minimiza también el segundo funcional entre las dos opciones equilibradas.

Por minimalidad, si $r\notin S$ las diferencias de prefijos de la matriz son cero o uno. Si $r\in S$ son cero o menos uno. Sumando la diferencia de entrada se obtiene (P) en todos los prefijos. El estado de salida es $U$. $\square$

## 4. Las dos listas y la cota automática

Para la primera lista usamos en cada columna su orden no decreciente. Partimos del conjunto vacío. Sucesivamente agregamos los saltos de cada columna. Por disjunción llegamos a $S=J_1$ sin violar (P). Para la segunda lista usamos también el orden no decreciente. Si antes de ella estamos en $U=\{1,\ldots,n-1\}\setminus J_2$, los saltos llevan al conjunto completo y todas las filas terminan con suma $r$. Entre ambas listas el lema binario pide exactamente (F). Esto prueba la variante.

Si todos los saltos son distintos ponemos todas las columnas no binarias en la primera lista. El máximo de $d_r$ es $D=n-1-|J_1|$ porque sus incrementos son cero o uno. Una columna de máximo $h$ cuesta a lo sumo $nh/2$. En efecto, $\binom s2\le sh/2$ para cada rayo y las longitudes suman $n$. Para una columna de base cero basta $s\le n$. En particular, cada carga binaria es a lo sumo $n/2$. Como la suma de los máximos no binarios es $|J_1|$,
$$
 \sum_r d_r\ge\binom n2-n|J_1|/2=nD/2.
$$
Si $D=0$ no queda ninguna carga positiva. Si $1\le t\le D$, el lado derecho de (F) es al menos $(t/D)\sum_r d_r\ge tn/2$. Para $t>D$ basta la suma total. Esto prueba el teorema. $\square$

La prueba no requiere cálculo finito. La condición de saltos disjuntos es suficiente. Pueden existir otras tablas con entradas no monótonas y columnas binarias intercaladas.

## 5. Hasta dos columnas no binarias sin restricciones

**Corolario.** Basta que haya a lo sumo dos columnas no binarias. Es decir, al sumar los centros con algún rayo de tres o más puntos y las rectas de tres o más puntos enteramente en $Q$ obtenemos a lo sumo dos. Un centro cuenta una vez, aunque pase por muchas rectas largas. Las parejas de cualquier centro y las razones de pesos no están acotadas.

Más generalmente, en la variante en dos lados alcanza que la suma de los tamaños máximos de las columnas no binarias sea a lo sumo $n$. Se entiende por tamaño máximo $s_j$ el del mayor grupo de la columna, es decir, uno más que su altura máxima. Se sigue pidiendo que los saltos sean disjuntos dentro de cada lado.

*Prueba.* Completamos cada recta pura con grupos unitarios para tener una partición de $Q$ por columna. Para una columna no binaria con grupos $F$ y tamaño máximo $s_j$, escribamos $x_{rj}$ para la entrada en orden creciente y $C_j$ para su suma. Las entradas son la unión con multiplicidades de $0,\ldots,|F|-1$ sobre los grupos. Para $x=x_{rj}$ hay a lo sumo $r$ entradas menores que $x$. Por tanto
$$
 r\ge\sum_F\min(|F|,x)\ge nx/s_j.
$$
Si $\sum_j s_j\le n+1$, las entradas de estas columnas suman a lo sumo $r+r/n<r+1$ en la fila $r$. Por integridad, $d_r\ge0$.

Además, hay a lo sumo $n-1-r$ entradas mayores que $x$. Así
$$
 2C_j-nx=\sum_F |F|(|F|-1-x)
 \le s_j\sum_F (|F|-1-x)^+\le s_j(n-1-r).
$$
Como $d_r=r-\sum_j x_{rj}$ y $\sum_r d_r=\binom n2-\sum_j C_j$, al sumar resulta
$$
 2\sum_i d_i-nd_r\ \ge\ (n-1-r)\left(n-\sum_j s_j\right).
$$
Cuando $\sum_j s_j\le n$ se tiene $2\sum_i d_i\ge n\max d_r$. El cierre de §4 con $D=\max d_r$ prueba (F).

Para dos columnas no binarias, ponemos una en cada lado. Sus particiones se cruzan en a lo sumo un punto por par de grupos, por unicidad de rectas. Sus tamaños máximos $s\le t$ cumplen $s+t\le n+1$. Solo falta la igualdad. Los dos grupos mayores cubren $Q$ y se cortan en un punto. Todos los demás grupos de esas dos columnas son unitarios. Así
$$
 d_r=r-(r+s-n)^+-(r+t-n)^+=\min(r,s-1,n-1-r).
$$
El máximo es $D=s-1$ y la suma es $(s-1)(t-1)\ge D\lfloor n/2\rfloor$. Basta repetir la cuenta de (F) con la cota entera $\lfloor n/2\rfloor$ para las cargas. Con cero o una columna no binaria ya vale §4. $\square$

## 6. Revisiones

La [primera revisión](REVISION_COLUMNAS_RAYOS.md) abarca la tabla, el tramo binario, la condición de saltos y el corolario. La [segunda lectura de §5](REVISION_COLUMNAS_RAYOS_5.md) verifica las dos extensiones y el redondeo de las capacidades. Se trata de revisiones de otras instancias de la misma familia de modelos.
