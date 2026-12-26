# Revisión de Dos marcas con la clase liviana impar y de menor tamaño

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable sobre [Desfase C menor](DESFASE_C_MENOR.md). No utilicé programas ni registros del autor. El [verificador independiente](rev_desfase_c_menor.py) repite 395 comparaciones locales con los prefijos abiertos de origen y cerrados de destino, incluidos los extremos, y verifica los inventarios. Se ejecuta con Python 3 sin argumentos. El [registro](rev_desfase_c_menor.log) da para cada comparación las ventajas de inicio y de fin en longitud y cantidad de $B$, seguidas por los índices de los testigos de llegada empezando por cero. No presupone el registro de la revisión del caso $b<c$.

### Reducciones y parámetros

Tomé como previas las construcciones de una sola marca y de la frontera sin mixtas superiores referidas en Marcas pares, §1. Los dos grupos están definidos cuando hay estrellas de ambas marcas. En los aislados no se pueden emparejar todas las letras porque su total es impar. Después de separar la cola fija quedan $c+1,c$ letras, suficientes para todas las mixtas posibles aun con reserva de una letra del color correspondiente. Se retiran solo pares completos y la cola está fuera de las listas de centros, así que cada corte interior de pura alcanza el principio de su pareja cuando se cierra. Con alguna mixta superior, EC, §5 da $k<c$ para $c\ge3$, y para $c=1$ se tiene $k\le1$.

En el primer grupo $s\le2n$ y $t=\max(0,\lfloor(s-1)/2\rfloor)\le h$. Los signos entre 1 y 2 funcionan en ambas direcciones al alternar las paridades, y los saltos de 0 a 2 tienen el sentido del cambio de $s$. El máximo impar admite signo negativo en ambos pasos contiguos. El máximo par positivo usa la misma palabra en ambas listas. Verifiqué también la permanencia en el índice posterior 0 con máximo nulo.

En el segundo grupo $s\le2n+1$. En bajada se tiene $j\in\{0,1\}$ hasta $s=2h+1$, y $j=2,3$ en los dos valores finales. En subida $j=0,1$ para los dos primeros valores, y después alterna entre 2 y 3. En ambas ramas $u$ no disminuye, y los cambios de $j$ de sentido opuesto al de $s$ usan comparaciones que aceptan ambos signos. La posición interna al terminal derecho es precisamente la última en activarse. Conté juntos los terminales del segundo grupo y retiré la última $B$ al calcular las puras disponibles. Los índices impares tampoco dejan dos sueltas del mismo color. Las comparaciones garantizan los signos de raíz a primera hoja y permiten los cambios de familia de Estrellas, §§2 y 3, incluso en caso de empate de varios máximos.

### Transiciones y entradas para $k<2n$

En subida ordinaria $d>a$ implica $a<h$. Si $s$ es el primer parámetro del segundo grupo, $u=\max(0,\lfloor s/2\rfloor-1)\ge d-1\ge a$. El origen termina su zona de ordinarios con $SL$ y el nuevo terminal izquierdo empieza con índice 2 o 3. Tras perder una $B$, el medio y el final admiten el signo global negativo. En bajada $u=d\le a$. Si $d=h$ se tiene $a=h>0$ y se excluye $CSL$ al salir del primer grupo. Esto permite el caso $j\ge2$ y evita solicitar $SL\,L\to XXB$. Si $d<h$ el destino final es $SLB$. El desfase positivo de una $B$ se compensa en el último paso. Los argumentos siguen valiendo con $h=1$ y medio vacío.

Las entradas con máximo positivo del primer grupo conservan la construcción de [Desfase C mayor](DESFASE_C_MAYOR.md), en bajada con copia final de $L$ y en subida con dos $B$ adicionales en el terminal inferior. En las entradas largas de subida las dos $B$ forman una pareja $L$ y no se interponen entre la $C$ suelta y una $X$. Las ventajas respectivas siguen siendo cero o $\gamma$ antes del especial según la paridad par o impar y $\beta$ después. La posición del especial cabe porque $k\le2n-1$.

Con máximo cero en bajada se apartan terminal y primer ordinario para $k\ge2$. Las palabras $SXBCX,SXXX$ usan tres $B$, cinco $C$, tienen dos y tres mixtas respectivamente y dejan ventaja $\beta$. Quedan como máximo $h-1$ paquetes $XX$ por asignar. Con máximo cero en subida, $XXCB$ para $k$ par positivo y $XXX$ para impar mayor que uno usan tres letras de cada color y dejan la misma ventaja. En todas estas ramas y las entradas cortas se conserva el número de mixtas y el contacto exigido cuando hay una $C$ suelta y $k>0$.

### Revisión especial de §5

Para $k=2n=c-1$, con $c\ge5$, sea $H=\#BBC$. De la minimalidad de $k$ se deduce

$$2H>(c-2)(2b-c+1).$$

El segundo factor del lado derecho es par pues $c$ es impar. Por tanto la diferencia es al menos dos. La cuenta de pares $BC$ da

$$\sum_a s_a\le bc-(c-2)(2b-c+1)-2\le4.$$

El coeficiente de $b$ es $4-c<0$ y en $b=c+1$ se obtiene 4. Así se conserva la cota aun con esta otra paridad.

Si $T=0$, los $h$ ordinarios antiguos son siempre $SL$. La columna de $k=2$ suministra dos mixtas, una $B$ suelta y una $C$ suelta junto a una $X$. Se completan las $2h$ mixtas con $XX$ en ventaja $\beta$. Para $d>0$ funciona el enlace ordinario de subida. Para $d=0$, con el nuevo valor de $u$, se entra en $j=0,1$ y se conserva $u=0$ en el enlace. Desde $CLSL,CLCXB$ la lista que empieza con $BSCL,XSL$ acepta las dos llegadas y el cambio posterior a la segunda lista si se alcanza el índice 2 o 3. Desde $CLXX,CLXCB$ ya hay al menos una mixta antigua. El parámetro de cada fila nueva es entonces a lo sumo tres, de modo que con $h\ge1$ resulta $u=\lfloor s/2\rfloor$ y $j\le1$. La lista $BCLS,XLS$ basta también si $h=1$ y el paquete del extremo derecho llega a activarse.

Si $T>0$ el primer grupo tiene una fila con al menos tres mixtas, por lo que $T=1$ y todo $s$ posterior del segundo grupo es a lo sumo uno. En la entrada están permitidos $XXC$ y $h$ paquetes $XX$ con ventaja cero porque el único ordinario activable, situado al final, está en $LS$ o $XX$ en la primera fila, igual que se exige en el texto. La $B$ inferior final llega a $L$ con ventaja $\beta$. Se conservan las únicas sueltas y el contacto. El medio fijo $LS$ se copia y el último ordinario antiguo admite $SL\,L$ o $XX\,L$ hacia $SLB$ en el enlace. La última fila del primer grupo puede tener $a=0$ sin causar un salto de orientación en el medio.

### Tamaños pequeños

Para $c=1$ la reserva agota la letra liviana en el primer grupo, así que $s=0$ allí. $CL$ recibe ambas entradas posibles y llega a las dos del segundo grupo. Para $c=3$ se tiene $k\le2$. La tabla de entrada contempla todos los posibles primeros terminales, incluido $CXXL$ cuando el cambio ya es inicial. La última fila del primer grupo solo puede usar $CLSL,CLCXB,CXXL$ con la selección del texto. Desde los dos primeros se llega con signo negativo a los índices 0 y 1 del segundo grupo y positivo a los otros dos. Desde $CXXL$ sirve el positivo en los cuatro casos. No hay ordinarios ni signo de arista que interfieran con esta elección. El descenso y la realización por las referencias cumplen las hipótesis indicadas. No encontré objeciones.
