# Varios pesos y rectas con dos colores

Sean $a_1>\cdots>a_k$ los pesos distintos de una matroide sin lazos de rango tres.
Llamemos color de un punto al índice de su peso.
Las rectas de un solo color tienen longitud arbitraria.

**Teorema.** Supongamos que toda recta multicolor no ordinaria contiene tres puntos de dos colores.
Si el peso repetido es el mayor, pedimos que los colores sean consecutivos.
Si se repite el peso menor, pueden intervenir dos colores cualesquiera.
Entonces el vector $h$ del dual es una O-sucesión pura.

**Prueba.** Ordenemos los puntos en bloques consecutivos por peso decreciente.
La celda de cortes $(i,j)$ queda asociada al bloque de $i$ y al de $j+1$.
Estas regiones son disjuntas.
Para un mismo bloque usemos la conclusión del dual simple, dilatada por el peso.
Si no tiene rango tres se eliminan todos sus ápices internos.
DOS_PESOS_MIXTAS.md justifica su contribución exacta por relajación monocromática.

Consideremos dos bloques de pesos $A>b$.
Sean $h,l$ sus tamaños respectivamente.
Llamemos $T_1,T_2$ a las cantidades de triples que usan precisamente dichos colores.
El índice cuenta cuántos puntos de peso $A$ contiene la recta.
Usar los pares entre ambos bloques da las tres cotas de DOS_PESOS_MIXTAS.md.
Los puntos de otros colores no afectan esas cotas.

Para bloques consecutivos usemos su construcción de filas pareadas, desplazando los índices.
Las celdas borradas de altura $A$ tienen un vecino retenido en la fila siguiente, del mismo rectángulo.
El borde elemental usa el intervalo vacío.
Todo competidor horizontal a su izquierda pierde al menos el peso $A$ anterior al bloque destino.
Los sitios de altura $b$ conservan un vecino horizontal dentro del mismo rectángulo, o son elementales.
Las modificaciones en los restantes rectángulos no cambian esas pérdidas.
En efecto, para intervalos de estos sitios entre dos bloques consecutivos sólo cabe usar esos dos colores.
Las cotas de la prueba anterior incluyen cualquier elección de las celdas internas.

Para bloques no consecutivos, la hipótesis impone $T_2=0$.
Sea $s$ el primer índice del bloque liviano.
Para cada índice pesado $i$ habilitemos $j=s,s+2,\ldots\le s+l-2$.
Así conseguimos $h\lfloor l/2\rfloor$ lugares de tipo uno.
Cada uno conserva el vecino $(i,j-1)$ en su rectángulo.
Su distancia cuesta $w_j=b$.
Cualquier subintervalo propio pierde al menos $b$.
En efecto, quitar un extremo resta una clase cuyo peso es al menos $b$.
Los bloques intermedios también tienen peso al menos $b$.
Por tanto cada lugar elegido contribuye $[A]_t[b]_t^2$.
La cota para $T_1$ permite elegir exactamente los lugares necesarios.

Las pérdidas globales suman las cajas mixtas y las relajaciones monocromáticas.
Cada recta multicolor no ordinaria usa exactamente un par de colores.
Por ello no se omite ni se cuenta dos veces su contribución.
El ideal retenido es puro y tiene el polinomio matroidal requerido. $\square$

## Controles

varios_pesos_mixtos.py reconstruye el ideal y las alturas sin asumir esta construcción correcta.
Incluye una realización racional con 15 puntos y cuatro pesos.
En ella aparecen rectas con peso repetido mayor entre cada par de colores consecutivos.
Otras dos rectas mezclan colores no consecutivos y repiten el peso menor.
El registro contiene las coordenadas y las 10.223 celdas del ideal.
Se verificaron además 90 espacios con 7.150.321 monomios y 1.117 triples multicolores.
