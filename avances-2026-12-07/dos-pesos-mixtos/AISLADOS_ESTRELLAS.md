# Estrellas de una marca con aislados arbitrarios

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Alcance

Usamos las hipótesis y notación de [Estrellas](ESTRELLAS.md), salvo la exigencia de una reserva en cada centro aislado. Sea $U$ la marca común de las aristas. Un aislado se llama saturado en $U$ cuando sus ternas con la base usan todos los puntos de $U$. Sea $J$ el conjunto de esos aislados. Como antes $s_a$ es el número de ternas $aBC$.

**Teorema asistido por cómputo.** Bajo las demás hipótesis de Estrellas, la conclusión vale para cualquier cantidad de aislados con cualquier emparejamiento inferior admitido por la geometría. En particular, cada centro puede tener su propio peso al menos $\beta$.

Los casos con $J=\varnothing$ y sin aristas están cubiertos por Estrellas y [EP](EXTERIORES_PESOS.md).

Si todos los $s_a$ valen cero, la frontera de Estrellas, §5 sirve aun con aislados saturados. Se los pone antes de las estrellas y se usa el número solicitado de parejas puras, incluyendo todas si se requieren. El borde solo se necesita libre al cerrar una arista. Los cierres anteriores entre letras de base se pueden abrir al llegar a esas filas.

## 2. El prefijo de aislados

Supongamos $J\ne\varnothing$, alguna arista y alguna mixta superior. Apartamos para el §5 la conjunción de las condiciones $U=C$, $c\le b$ con $c$ par, $\#BBC>b-1$ y $s_a=0$ para todo $a\in J$.

En los demás casos insertamos todos los puntos de $J$ antes de las estrellas y los demás aislados, en orden no decreciente de $s_a$. En la parte posterior mantenemos el orden de Estrellas, §3 y su cambio en una fila de máximo. Para ese cambio tomamos $s_*$ máximo solo en la parte posterior, incluso si vale cero.

Separamos paquetes y usamos $M,h,p,r,m$ de Estrellas, §4. Los bloques fijos quedan al final. Las letras $B,C$ de una fila del prefijo no requieren reserva. Puesto que cada punto de $U$ está en una pareja inferior, $s_a$ tiene la paridad de la cantidad de letras de $U$. Es también la paridad de $p$ si $U=B$ y la de $r$ si $U=C$.

**Regla general.** Tomamos $t=\min(h,\lfloor s_a/2\rfloor)$ y $j=s_a-2t$ en las filas del prefijo. Los primeros $t$ ordinarios son $XX$ y el resto $LS$. El terminal inicial tiene $p,r$ letras, $j$ parejas $X$ y las máximas puras en lo restante. Así $0\le j\le m$. Al crecer $s_a$ en esa paridad fija, $t$ y $j$ son no decrecientes. Exigimos, para los índices $j$ de la paridad indicada, palabras $Y_j$ que admitan las entradas de Estrellas, §5, y el signo $-$ de $Y_j$ a $Y_{j'}$ para $j\le j'$. Esto da los pasos del prefijo con las puras viejas abiertas y las nuevas cerradas. Las cantidades reales se obtienen abriendo las sobrantes.

**Regla especial.** Cuando $U=C$, $r=2$ y $p\ge2$, todos los $s_a$ del prefijo son pares. Para $s_a=0$ tomamos $t=j=0$. Para $s_a>0$ ponemos $j=2$ y $t=(s_a-2)/2$. Esto cabe pues $M=2h+2$. El índice 2 queda disponible incluso antes de agotar los ordinarios. Se exigen las mismas propiedades de entrada y paso en $Y_0,Y_2$. Si todo el prefijo tiene parámetro cero solo se usa $Y_0$.

La regla especial se aplica exactamente para $U=C$ con $c\le b$ y $c$ par, porque al retirar paquetes fijos se conserva el signo de la diferencia entre tamaños. Si en esta rama el prefijo solo tiene ceros, la hipótesis que queda es $\#BBC\le b-1$. Equivale a $k\le1$ en la notación de Estrellas, §5. Entonces solo se necesita la entrada corta. En todas las ramas, $k<M$ salvo la excepción $c=1<b$ de [EC, §5](MATCHING_EXTERIORES.md), pues hay alguna mixta superior en el conjunto total.

## 3. Del último aislado a la primera estrella

La primera fila de la parte posterior puede ser la de un aislado con reserva. En todos los casos utiliza la primera familia de Estrellas, incluso si coincide con la fila de cambio. Sea $i$ su índice terminal y $j$ el del último aislado del prefijo. No hay arista entre ambas filas. Basta un signo común entre el terminal y los ordinarios. Para esta comparación se pueden elegir las listas según $i,j$ y el signo que se necesite, pues el orden ya quedó fijado antes de elegir las palabras.

- Bajo la regla general, si $i,j\le1$ comprobamos por separado la existencia para cada signo. Si el mayor índice es al menos 2, ese índice requiere $t=h$. Por tanto, si $i>j$ basta el signo $-$ y si $i<j$ basta $+$. Para $i=j\ge2$ sirve cualquiera.
- En la regla especial, si $j=2$ probamos por separado la existencia para cada signo. Si $j=0$ ningún ordinario del prefijo está activo y basta $-$.

La lista inicial $A$ de la parte posterior ya no requiere entrada desde las filas de $B$. Solo debe coincidir con la segunda lista $D$ en el índice de cambio y satisfacer las comparaciones internas de Estrellas, §4. Se usa la entrada a $Y$ desde la base. Cuando esta entrada es larga se conservan el contacto y los dos testigos a ambos lados de la marca del §5 de esa nota. Si la entrada corta usara la excepción con pérdida de una pareja, su validez seguiría del margen de una mixta superior.

## 4. Control del prefijo

El [programa](aislados_estrellas.py) usa las funciones del [segundo control de Estrellas](rev_estrellas.py). Para cada tamaño, marca, índice de cambio y rama de entrada genera las dos listas $A,D$ y las listas $Y$ de la paridad admisible. Para las $Y$ exige la entrada en todos los índices de la lista y el signo negativo en todo paso no decreciente. Elige después testigos para cada comparación del §3. Cuando se necesitan dos signos, las soluciones pueden ser distintas. El [registro](aislados_estrellas.log) cubre 386 comparaciones generales y 36 especiales en entrada corta, 342 generales y 24 especiales en entrada larga. Las columnas son $p,r,U,e_*$, rama, $i,j$, signo solicitado, signo usado y listas $Y,A,D$ por índices crecientes. El pedido 0 admite cualquiera de los dos signos.

El argumento de las ventanas y de serie de Estrellas se aplica sin otros cambios. Todos los centros del prefijo aparecen como sueltas exteriores una vez insertados. Se pagaron en sus propias filas todas sus ternas con la base y no tienen aristas.

## 5. La rama con los aislados al final

Queda la conjunción apartada en §2. Entonces $r=2$, $p=2,3,4$ y $2\le k<M=2h+2$, de modo que $h\ge1$. Ponemos ahora **al final** todos los aislados de $J$. Los otros centros se ordenan como en Estrellas, §3. Sea $s_*>0$ el máximo entre estos otros centros y fijemos su fila de cambio. En los dos pasos contiguos a la fila de cambio, cuando existan, podemos escoger el signo $-$. La llegada al máximo se hace en ascenso o empate y la salida en descenso o empate, con los signos respectivos de las familias primera y segunda. Si lo que sigue es ya un aislado de $J$, esa salida también es un descenso.

### Palabras y cambio

Salvo en la fila de cambio, los terminales de las dos familias se toman de la tabla siguiente, en orden de índices 0 y 1. Los terminales $N$ de los aislados finales no llevan reserva. Los demás empiezan con la reserva $C$.

| $p$ | $A_0,A_1$ antes | $D_0,D_1$ después | $N$ | $W$ |
|---|---|---|---|---|
| 2 | CLC,CBX | CCL,CXB | SL | CXLCX |
| 3 | CLBC,CLX | CLCB,CLX | SBL | CLXXCB |
| 4 | CLCL,CLXB | CCLL,CXLB | SLL | CXLLCX |

Ponemos $t=\lfloor s/2\rfloor$ y $T=\lfloor s_*/2\rfloor$. Como $s\le c-1$, se tiene $t\le h$ y el índice es $s-2t$. Los primeros $t$ ordinarios son $XX$. Desde $t+1$ hasta $T$ se usan $LS$ antes del cambio y $SL$ después. Por encima de $T$ todos los ordinarios son $LS$ en todas las filas, salvo si la fila de cambio es la primera, en cuyo caso se elige $SL$ para ese tramo en todo el recorrido. En los aislados finales rige la regla posterior con $t=0$.

- Si $s_*$ es impar usamos $D_1$ en la fila de cambio y los ordinarios indicados.
- Si $s_*$ es par entonces $T\ge1$. En la fila de cambio usamos $W$ **en lugar del terminal y del primer ordinario juntos**. Tiene $p+2,4$ letras y dos $X$. Las demás parejas puras son máximas tras reservar la primera $C$. Los ordinarios 2 a $T$ son $XX$ como antes.

Los pasos internos de cada familia admiten las comparaciones de Estrellas, §4. Para el cambio y el paso al sufijo se verifican las siguientes comparaciones con signo $-$, donde $i=0,1$, $Z\in\{LS,XX\}$, $Z'\in\{SL,XX\}$ y $F\in\{D_0,D_1,N\}$.
$$
 D_i\to N,\qquad A_i\to D_1,\qquad D_1\to F,
 \qquad A_i Z\to W,\qquad W\to FZ'.
$$
Las comparaciones que usan $W$ sustituyen exactamente la parte ocupada por el terminal y el primer ordinario. En los demás ordinarios el signo $-$ es posible por las reglas de activación. El paso $N\to N$ conserva la palabra. La pareja que contiene a la raíz sigue a la izquierda de la base durante cada estrella y se abre al salir de ella. En particular ya no está cerrada en las filas de $J$.

### Entrada desde la base

Si el cambio no está en la primera fila, se usa la entrada larga a $A_i$ de Estrellas, §5. Ambos terminales de cada fila de la tabla la admiten. Las letras del prefijo superior aquí son el terminal y los ordinarios de la primera familia.

Si el cambio está en la primera fila, todos los ordinarios siguientes a la parte inicial son $XX$ o $SL$. Sea $P$ la parte inicial, que consta del terminal y del primer ordinario juntos. Es $W$ para máximo par y $D_1 Z'$ para máximo impar. Tomamos $j=2$ para $k$ par y $j=3$ para $k$ impar. La tabla da las dos palabras inferiores en el orden $j=2,3$.

| $p$ | $P=W$ | $P=D_1 XX$ | $P=D_1 SL$ |
|---|---|---|---|
| 2 | XXSB,CXXX | XXSB,XXXC | XXSB,XXCX |
| 3 | XXLS,XXXCB | XXLS,XXXCB | XXSL,XXXCB |
| 4 | XXLSB,CXLXX | XXLSB,XXLXC | XXLSB,XXXCL |

Cada palabra usa $p+1,4$ letras, tiene el contacto necesario, da las puras máximas y llega a $P$ con signo $+$. Queda una ventaja de $\beta$. Ponemos $XX$ abajo en los $(k-j)/2$ ordinarios siguientes, que caben pues $k\le2h+1$. En los restantes se pone $LS$ debajo de $XX$ y $SL$ debajo de $SL$. En efecto, con ventaja inicial $\beta$ se necesita el signo local negativo. Lo cumplen los pasos $XX\to XX$, $XX\to SL$, $LS\to XX$ y $SL\to SL$.

Las parejas fijas se copian al final. La comprobación de las tablas en la función `verificar_sufijo` del mismo programa incluye las 17 comparaciones y las seis entradas de cambio inicial para cada $p$.

La bajada, la proyección de $C$ y la serie son las de Estrellas. Con el sufijo de aislados tampoco aparece ninguna arista nueva. Esto concluye. $\square$
