# Revisión independiente de Estrellas de una marca con aislados arbitrarios

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para AISLADOS_ESTRELLAS.md. Revisé el texto y repetí las tablas con una implementación independiente. No leí programas ni registros del autor ni de otros revisores. El [verificador](rev_aislados_estrellas.py) y el [registro](rev_aislados_estrellas.log) acompañan esta nota. Para repetir el control se ejecuta python3 con la opción -B y el nombre del verificador.

### Alcance y reducciones

Tomo como lemas previos la entrada inferior y la bajada de EP, la frontera de EC, la cuenta por soportes de Extremos y el resultado de Estrellas cuando todos los aislados tienen reserva. En la extensión revisé expresamente la ubicación de las raíces y el criterio de signos de Estrellas, §§2–5.

En un vértice que toca una arista queda libre en su emparejamiento inferior la letra de esa arista, por unicidad de la recta por dos puntos. El único caso sin reserva es pues un aislado saturado. Si no hay aristas sirve EP. Si no hay mixtas superiores, la frontera de Estrellas no necesita mantener libre la reserva durante las filas de esos aislados. Se los puede poner antes. El primer cierre que usa una raíz se hace al insertar esa raíz y puede reabrir la pura necesaria. Los cierres junto a esa raíz se mantienen en las hojas. No hay que volver a cerrar una pareja de letras que pesen más que el centro que entra.

Con alguna mixta superior se cumple $k<M$ salvo el borde $c=1<b$ de EC. El argumento solo usa que haya una mixta en el total, incluso si se encuentra en una fila del prefijo. La paridad de $s_a$ en el conjunto $J$ es la de la clase de la marca porque todas sus letras quedan en parejas y las puras consumen dos. Quitar parejas fijas conserva esa paridad. En la regla general los índices $t,j$ no disminuyen al aumentar $s$ de dos en dos. El índice $j\ge2$ implica que se acabaron los ordinarios, salvo en la regla especial. En ella $s\ge2$ da $t=(s-2)/2$ entre cero y $h$ y el índice terminal es 2. La equivalencia entre $r=2,p\ge2$ y $c\le b$ con $c$ par usa que al quitar las parejas fijas se conserva el signo de la diferencia.

Si el último aislado saturado del prefijo tiene índice especial 0, también lo tienen todos sus predecesores y no hubo ordinarios activos. En entrada larga esa posibilidad se trata en el sufijo del §5, pues $k\ge2$ equivale a $\#BBC>b-1$. Por ello el control del prefijo solo necesita el índice especial final 0 en entrada corta. Si hay algún índice especial 2 en el prefijo, exigí ambas palabras con sus entradas, aunque a veces baste una.

### Control reproducible del prefijo

Representé cada palabra mediante letras individuales $B,C$ y bloques $L,S,X$. Para cada inventario y número de mixtas generé las permutaciones distintas del multiconjunto con el máximo de parejas puras, anteponiendo la reserva solo en las familias $A,D$. Para cada corte del origen abrí todas sus puras y busqué entre los cortes del destino cerrado los cuatro posibles pares de diferencias con el signo solicitado. En el código los pares de coordenadas son longitud y cantidad de letras $B$.

Generé por separado cada familia $A$ y $D$ con comparaciones en ambos sentidos, verificando ambos signos para los índices 0 y 1 y los signos opuestos pedidos para los demás índices. Luego exigí igualdad literal en la palabra de índice $e_*$. Para $Y$ probé todas las entradas de cada palabra y cada transición no decreciente de la lista completa, incluido el empate.

En las entradas cortas recorrí cada $k<m$ y el valor 1 cuando $r=1<p$. Para las largas recorrí $j=m,m+1$ y cada ordinario $XX,LS$ detrás del terminal. La palabra inferior tiene el inventario requerido, las puras máximas y, cuando hace falta, la $C$ individual junto a una $X$ de su lado de la marca. La marca se escoge entre bloques y deja $p$ letras $B$ a la izquierda, con longitud $p+r$ o $p+r-1$. Un corte viejo estrictamente anterior no puede tener testigo posterior a la marca nueva porque su longitud puede aumentar a lo sumo uno. Análogamente un corte estrictamente posterior no necesita testigo anterior. Esto justifica insertar allí las repeticiones de $XX$ y conserva el contacto exigido. Ninguna de las entradas cortas de los testigos registrados necesitó la excepción de pérdida de una pura.

Los signos del enlace con $A_i$ funcionan con los ordinarios. Si ambos índices generales son a lo sumo 1 se controlan las dos opciones por separado. Si el mayor es al menos 2 y es $i$, la llegada tiene todos los ordinarios activos y sirve el signo negativo. Si el mayor es $j$, los tenía el origen y sirve el positivo. En igualdad alta no cambia ningún ordinario. En el caso especial con $j=2$ se controlan ambos signos y con $j=0$ basta el negativo. No hay pago de arista en este enlace y las listas pueden elegirse después de fijar el orden de los centros.

| Entrada | General | Especial |
|---|---:|---:|
| Corta | 386 | 36 |
| Larga | 342 | 24 |

Las 788 peticiones tuvieron solución. El registro da el signo usado y las listas $Y,A,D$ por índices crecientes. La última columna separa con punto y coma las entradas de cada $Y$. Dentro de cada una se leen los $k$ crecientes en el caso corto. En el largo se leen primero $m$ y después $m+1$, para $XX$ y $LS$ en ese orden dentro de cada valor. La barra vertical señala el corte elegido para las repeticiones.

### Sufijo

La conjunción apartada da $2\le k\le2h+1$ y $h\ge1$. La existencia de una mixta superior y la ausencia de mixtas en $J$ fuerzan $s_*>0$ en los demás centros. El signo negativo en la llegada al máximo y en su salida es compatible con la raíz y sus hojas en la reserva izquierda. El cambio par sustituye un ordinario existente porque $T\ge1$. En el máximo impar $T$ puede ser cero y se usa $D_1$ con los ordinarios que indica el texto. Si el máximo está al comienzo se admiten todos los $SL$ después de $T$, conservándolos también en los aislados finales.

Por cada $p=2,3,4$ comprobé inventarios y reservas de $A,D,N,W$, las comparaciones internas de ambas familias, las entradas largas de los dos $A_i$ y las 17 comparaciones de cambio y de llegada al sufijo con signo negativo. El desglose de estas últimas es $2+2+3+4+6$. En las tres posibilidades de palabra inicial de cambio comprobé cada entrada inferior de la tabla para dos y tres mixtas, con sus puras máximas, contacto y signo positivo. Son 51 comparaciones y 18 entradas explícitas, todas válidas. Además se verifican los cuatro tipos de transiciones de los ordinarios posteriores a esa entrada con el signo local negativo. La cantidad de ordinarios con $XX$ abajo es a lo sumo $h-1$ por la cota de $k$ y la paridad de $j$.

El paso a los aislados finales libera la raíz y no introduce cierres con letras antiguas de centros. El contacto pedido en la entrada inferior se conserva al completar los paquetes. La serie y la pureza siguen por la misma cuenta por ternas y el pegado de las losas. No encontré objeciones.
