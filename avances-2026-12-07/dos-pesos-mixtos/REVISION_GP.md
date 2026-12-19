# Revisión del criterio para exteriores en posición general

7 de diciembre de 2026. Codex, instancia distinta de la autora de la propuesta. Ningún humano revisó este texto.

**Dictamen.** Pasa por lectura independiente. La distribución se puede comprobar sin fijar qué exterior participa en cada secante. La última columna requiere un orden que se elige después de distribuir las fusiones. La tabla con primera fila prescrita permite precisamente esa elección.

Sea L una recta con puntos de pesos $1\le g_i\le A-B+1$. Fuera de L hay n puntos de peso A y m de peso B, en posición general, con $A>B\ge1$. Tomamos $n,m\ge1$. Si falta un peso exterior se aplica el [caso de pesos iguales](../iguales/RESULTADO.md). Sean $h_i,t_i$ las cantidades de secantes AA y AB alojadas en i. Escribimos
$$p=\lfloor(n-1)/2\rfloor,\quad u=n-2p,\quad l_i=\max(0,t_i-2(p-h_i)).$$
Suponemos $h_i\le p$ y $\sum_i l_i\le mu$.

## Distribución de las secantes

Hay $n=2p+u$ columnas. Las últimas u se reservan sin rebajas horizontales. Cada anfitrión debe colocar entre $l_i$ y $b_i=\min(t_i,u)$ fusiones AB en la reserva. En efecto, $2h_i+t_i\le n$ por disjunción de los pares de cada anfitrión. De aquí $l_i\le b_i$. Con $F=\sum_i t_i\le nm$ se tiene
$$\sum_i b_i\ge (u/n)F\ge F-2pm.$$
Por tanto es posible tomar cantidades enteras en esos intervalos con suma $\max(\sum_i l_i,F-2pm)\le mu$. Basta partir de los mínimos y aumentar sin rebasar los máximos.

En la reserva distribuimos esas cantidades por bloques consecutivos en el ciclo de u columnas, continuando cada bloque donde terminó el anterior. No hay repetición de un anfitrión en una misma columna y cada columna recibe a lo sumo m fusiones. Para las $2p$ columnas iniciales usamos el mismo procedimiento con los residuos $r_i$, cuya suma es a lo sumo $2pm$. Si $p=0$ todos son cero y se omite este paso.

Numeremos las columnas iniciales desde cero y emparejemos $0,1$ y luego $2,3$, y así sucesivamente. Distribuimos primero los residuos pares, desde la columna cero. Cada bloque par comienza en la primera columna de una pareja y usa $r_i/2$ parejas. Cada bloque impar toca a lo sumo $\lceil r_i/2\rceil$ parejas, comience donde comience, incluso al pasar por el origen. Como $r_i\le2(p-h_i)$, quedan al menos $h_i$ parejas libres para el anfitrión i. Podemos elegirlas por separado para cada i. Varios anfitriones en la misma pareja ocupan tramos diferentes de su sufijo.

## Alturas y uniones

Sean Q los n exteriores de peso A y T el resto, de masa S. En cada columna j de ancho A se forma una escalera $J_j$ sobre T. Cada fusión une un anfitrión con un B distinto de esa columna. Se ordenan libremente las clases salvo que en cada pareja de columnas los anfitriones horizontales elegidos para ella van sueltos en un mismo sufijo, en el mismo orden. Llamamos $f_j(z)$ a la altura de la escalera. Para $0\le z<S$ la altura central es
$$(n-1-j)A+f_j(z)-d_j(z),$$
con $d_j=A$ en el sufijo de la izquierda y cero en otro caso. Es no negativa y decreciente en z. Todas las clases tienen tamaño a lo sumo $A+1$. Si $c_j(z)$ es el primer corte estrictamente posterior a z, contando S, entonces
$$z+1\le c_j(z)\le z+A+1,\qquad f_j(z)=S-c_j(z).$$
Así $f_{j+1}(z)-f_j(z)\le A$. Esto basta al avanzar en x si $d_j=0$. Si $d_j=A$, el sufijo coincide exactamente en ambas columnas y las dos alturas finales son iguales. En particular, ningún tramo rebajado contiene una celda maximal. En uno intacto, el grado de la esquina candidata es
$$((j+1)A-1)+(c_j(z)-1)+((n-1-j)A+S-c_j(z)-1)=nA+S-3.$$

En $z=S-1$ la altura es al menos $\max(0,n-2-j)A$. Entra la cara del ideal unitario de Q dilatado por A y trasladado en z por S, pues el grado unitario es $n-3$. Si $n<3$ se toma vacío.

En la última columna no hay rebaja. Para fijar su orden, tomamos los anfitriones con fusión en esa columna y completamos hasta m marcas distintas con lugares de peso cero. A cada anfitrión se le carga su cantidad real de pares BB y a cada par BB sin anfitrión se le da otro lugar nulo de carga uno. Las cargas suman $\binom m2$ y no superan $\lfloor m/2\rfloor$. Las marcas nulas pueden tener carga cero. El [teorema de la primera fila prescrita](../virtual-extension/RESULTADO.md) da un orden y filas de $m,m-1,\ldots,1$ fichas B. Añadimos una fila vacía. La primera escalera es exactamente $J_{n-1}$ en el orden así elegido.

Las filas restantes son la pila de T, de espesor B por piso en el eje x. Cada corte posterior tiene en el mismo prefijo un corte anterior con exceso cero o B. Como las masas totales difieren en B, las escaleras se anidan y la primera de la pila cabe en $J_{n-1}$. Su serie es la de T por las cargas BB, según la [identidad de las pilas virtuales](../virtual-extension/APLICACION.md). Esta pieza se traslada en x por $nA$. Las dos piezas exteriores conservan el grado requerido y no se solapan.

## Serie central

Antes de las fusiones y rebajas, la construcción cuenta todos los soportes mixtos de Q y T de al menos tres puntos. Se puede usar el mismo [conteo por soportes](REVISION.md) con T de pesos variables. La escalera de sus puntos tiene serie independiente del orden. Por posición general y por ser L una recta, los únicos soportes que sobran son exactamente las ternas AA y AB con su anfitrión.

Con variable Y, $[b]=1+\cdots+Y^{b-1}$ y $M=nA+S$, fusionar $g_i$ y B en una escalera de masa S resta $Y^{S-g_i-B}[g_i][B]$. Multiplicando por el ancho $[A]$ y trasladando por $jA+(n-1-j)A$ se obtiene $Y^{M-A-g_i-B}[A][g_i][B]$. En el sufijo sin fusiones, rebajar A sobre el tramo de un anfitrión de peso $g_i$ quita una caja de serie $Y^{M-2A-g_i}[A]^2[g_i]$. Cada corrección se aplica el número prescrito de veces. Coinciden con las contribuciones completas de los soportes que dejan de generar.

## Una fusión adicional por pareja de columnas

La siguiente extensión se aplica cuando $k=\sum_i l_i-mu>0$. En este párrafo $mu$ denota el producto de m por u. Elegimos enteros $0\le d_i^*\le\min(l_i,h_i)$ con suma k. Usamos $l_i-d_i^*$ fusiones de i en la reserva, que queda llena, y $r_i=t_i-l_i$ fusiones ordinarias en las primeras $2p$ columnas. Su total $R=\sum_i r_i$ es a lo sumo $2pm-k$. Se hace la distribución cíclica anterior, todavía sin colocar los k extras.

Para cada i con $d_i^*>0$ se tiene $r_i=2(p-h_i)$. Su bloque par, alineado con las parejas, deja exactamente $h_i$ parejas sin i. Todas ellas deben llevar i en el sufijo horizontal. Entre esas parejas llamemos $P_i$ a las que tienen menos de m fusiones ordinarias en la columna derecha. Basta asignar a cada i un conjunto de $d_i^*$ parejas de $P_i$, sin compartir parejas entre asignaciones. El criterio exacto para esta distribución ya fijada es
$$\left|\bigcup_{i\in I}P_i\right|\ge\sum_{i\in I}d_i^*$$
para todo subconjunto I de anfitriones con demanda positiva, por Hall aplicado a sus copias.

Hay una condición suficiente que evita calcular las uniones. En el reparto cíclico desde la columna cero hay
$$f=\max(0,\lfloor(R-2p(m-1))/2\rfloor)$$
columnas derechas llenas, pues cada vuelta completa ocupa una plaza en cada columna y las derechas tienen índice impar. Formamos una lista con $\min(l_i,h_i)$ copias de $h_i$ para cada i. Si tiene al menos k entradas, tomamos las k mayores y las ordenamos $b_1\le\cdots\le b_k$. Basta que
$$b_j\ge f+j\qquad(1\le j\le k).$$
En efecto, esas copias determinan las demandas $d_i^*$. A la copia j le quedan al menos $b_j-f$ parejas admisibles y a lo sumo $j-1$ ya fueron tomadas. Las elecciones se hacen en ese orden. En particular, el criterio contempla $k=1$ si algún anfitrión con $l_i>0$ tiene $h_i>f$.

Para ejecutar una asignación, ponemos i **primero** en el sufijo horizontal de esa pareja. A la derecha tomamos un B todavía libre, lo colocamos inmediatamente antes de i y fusionamos ambos. El corte al final de i no cambia. En el intervalo completo de i a la izquierda, la clase derecha fusionada termina exactamente en ese corte porque empieza B unidades antes. Las alturas de ambas columnas siguen coincidiendo en todo el sufijo después de la rebaja horizontal. Antes del sufijo basta la cota general $g_i+B\le A+1$. Las últimas u columnas no se modifican. Se conserva el argumento de pureza y la serie descuenta una terna AB adicional por cada elección.

### Exceso de una unidad

El caso $k=1$ siempre admite la mejora local, incluso si el criterio numérico anterior no alcanza. Hay algún i con $l_i>0$ y $h_i>0$. De lo contrario, cada contribución positiva es $t_i-2p\le (u/n)t_i$ y la suma no supera $mu$. Elegimos ese i para el extra y empezamos por su bloque par de largo $2(p-h_i)$. La última pareja queda libre de i. Su columna derecha es la última en el ciclo y no queda llena, pues $R\le2pm-1$. Allí se pone el extra.

## Pesos de la recta y puntos libres

Releí [la prueba completa](GP.md). También pasan las dos variantes de peso. Para $t_i=0$ nunca se fusiona B con i en las columnas centrales, por lo que alcanza $g_i\le A+1$. Una fusión BB en la pila de T no afecta esta cota, dado que allí se comparan los prefijos entrelazados sin usar el ancho de las clases.

Los puntos libres de cualquier peso pueden formar un mismo prefijo en cada columna. En la tabla prescrita se omiten durante la construcción y se insertan como columnas de ceros al principio de todas las filas. No varían las diferencias de prefijos. En la zona central sus cortes coinciden y no llevan rebajas. Tras ese prefijo los cálculos anteriores siguen con el mismo desplazamiento en z. El argumento también cubre una recta formada exclusivamente por puntos libres.
