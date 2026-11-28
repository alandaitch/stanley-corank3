# Insertar exteriores entre pesos consecutivos

Los puntos exteriores a $L$ están en posición general.
Cada secante $ij$ ocupa un bloque, como en CUATRO_EXTERIORES.md.
Un bloque puede reunir aristas disjuntas si sus secantes comparten una ancla.
Las secantes sin ancla reciben cada una un bloque virtual.
Un bloque privado contiene una única arista.
Ordenamos los exteriores según pesos no crecientes y usamos ese mismo orden de centros.

Para un prefijo de bloques, sea $P_i$ el conjunto de vecinos posteriores activos de $i$.
La diferencia necesaria entre dos filas consecutivas $i,u$ es
$$0\le w(P_i)-w(P_u)\le w_u.\tag{1}$$
El peso de las anclas y los puntos adicionales de $L$ se cancela.
Una lista de bloques válida verifica (1) para todos los prefijos.
La pila resultante admite los pesos indicados sobre los exteriores.
Si cada desigualdad usa solamente su orden, la lista funciona en todo ese cono.

## Lema de inserción

Incorporemos un exterior $v$ cuyas secantes con todos los anteriores tienen bloques privados nuevos.
Sea $x$ su vecino posterior inmediato en orden de pesos, cuando existe.
Sea $p$ su vecino anterior inmediato, si existe.
Supongamos que ningún bloque activa simultáneamente vecinos posteriores de $p$ y $x$.
La condición es vacía si alguno falta.
Entonces la lista válida anterior se extiende a todos los exteriores.

**Prueba.** Si $v$ queda último, añadamos sus bloques $(i,v)$ al final.
Procesémoslos en orden inverso de los centros anteriores.
Entre dos filas antiguas, la diferencia final anterior era el peso de la fila siguiente.
En el nuevo tramo puede disminuir temporalmente en $w_v$, nunca mayor.
Entre la última antigua y la nueva queda cero o $w_v$.
Esto prueba el caso terminal.

Supongamos que $x$ existe.
Introducimos primero los bloques $(i,v)$ para $i$ anterior a $v$, en orden creciente.
Añadimos a continuación el bloque $(v,x)$.
Recorremos después los bloques antiguos en su orden.
Inmediatamente después de cada bloque que activa $(x,y)$, introducimos $(v,y)$.
Estas instrucciones ubican todas las aristas nuevas exactamente una vez.

En el prefijo inicial, entre centros anteriores a $v$, las diferencias valen cero o $w_v$.
Este peso cabe en la ventana del centro siguiente porque ambos preceden a $v$.
Entre $p,v$ la diferencia evoluciona desde cero hasta $w_v$ y luego $w_v-w_x$.
Entre $v,x$ vale cero o $w_x$.
Entre las filas posteriores sigue siendo cero.

Consideremos ahora los instantes después de completar el refinamiento de un bloque antiguo.
En las filas anteriores a $v$, ambas filas comparadas contienen ahora al vecino adicional $v$.
En las posteriores a $v$, los conjuntos antiguos permanecen idénticos.
Para el par nuevo $v,x$, la diferencia vale exactamente $w_x$.
Para $p,v$, sea $\Delta$ la antigua diferencia entre $p,x$.
El nuevo valor es $\Delta+w_v-w_x$.
Por $0\le\Delta\le w_x\le w_v$ pertenece a $[0,w_v]$.

Quedan los instantes intermedios entre activar $(x,y)$ y activar $(v,y)$.
Entonces la diferencia entre $v,x$ vale $w_x-w_y$, contenida en $[0,w_x]$.
Entre $p,v$ permanece el valor anterior al bloque recién procesado.
En efecto, $p$ y $v$ todavía no incorporaron vecinos en ese instante.
Aquí interviene la hipótesis que impide una activación simultánea de $p,x$.
Las otras comparaciones ya corresponden al instante antiguo posterior al bloque.
Las condiciones inexistentes cuando falta $p$ se omiten.
Así se comprueba (1) en cada posición. ∎

## Una ancla doble sin límite de exteriores

**Teorema.** Admitamos una sola ancla en dos secantes exteriores.
Las restantes secantes tienen anclas privadas o virtuales.
Existen pilas para todos los pesos y cualquier cantidad de exteriores.

**Prueba.** Conservemos los cuatro extremos de las dos aristas emparejadas.
Sean $u,v$ los comienzos respectivos de esas aristas, según el orden de pesos.
Si son consecutivos entre los cuatro, podrían existir exteriores omitidos entre ellos.
En ese caso, conservemos uno de estos exteriores como separador adicional.
Tras renumerar por pesos, sólo quedan cinco casos, resueltos por esta tabla.

| Exteriores | Ancla doble | Bloques en orden |
|---:|---|---|
| 4 | 01/23 | 02, 12, 01/23, 13, 03 |
| 4 | 02/13 | 02/13, 03, 23, 12, 01 |
| 4 | 03/12 | 01, 03/12, 23, 13, 02 |
| 5 | 03/24 | 01, 12, 03/24, 14, 04, 34, 23, 13, 02 |
| 5 | 04/23 | 01, 12, 04/23, 14, 02, 34, 24, 13, 03 |

Para verificar cada renglón, tomamos todos los prefijos de su lista.
En cada prefijo $A$ del orden de pesos contamos los vecinos activos pertenecientes a $A$.
Entre centros consecutivos la diferencia queda entre cero y el indicador del siguiente centro en $A$.
Sumar estos conteos ponderados por los saltos de pesos demuestra (1).

Ahora reinsertamos cada exterior omitido en su posición, por el lema.
Los únicos centros con activación simultánea posible son $u,v$.
Si eran vecinos peligrosos, el separador los mantiene apartados.
Si son consecutivos también en el orden original, nadie se inserta entre ellos.
Nunca aparece por tanto la obstrucción del lema. ∎

**Reducción general.** Sean $h$ los exteriores incidentes a bloques con dos o más aristas.
Cuando $h>0$, conservemos esos $h$ exteriores.
Consideremos cada hueco entre dos consecutivos de ellos.
Si ambos inician aristas del mismo bloque, retengamos un separador ordinario cuando exista.
La lista corta tiene a lo sumo $2h-1$ exteriores.
Si admite un orden de bloques válido con centros por peso, cualquier lista completa también.
En efecto, todos los puntos omitidos tienen secantes privadas.
El procedimiento anterior impide que sus vecinos de inserción se activen simultáneamente.
Para $h=0$, ya sirve el orden explícito por columnas de CUATRO_EXTERIORES.md.

## Módulos consecutivos por peso

Supongamos que $X,Y$ forman intervalos consecutivos, con $X$ antes que $Y$.
Cada bloque con más de una arista está contenido en uno de los intervalos.
Supongamos que las dos listas internas verifican (1).
Entonces existe una lista de bloques válida para el conjunto completo.

**Prueba.** Procesemos primero todos los bloques internos de $X$.
En ese tramo, el último centro de $X$ y el primero de $Y$ tienen diferencia cero.
Sea $q$ el primer centro de $Y$.
Añadamos todos los bloques privados $(i,q)$, con $i\in X$, en orden inverso sobre $X$.
Recorramos a continuación los bloques internos de $Y$.
Después de cada bloque que activa $(q,y)$, añadamos los bloques $(i,y)$ en aquel orden inverso.

Las filas internas de $Y$ siguen exactamente su lista válida.
En la parte posterior al tramo interno de $X$, compare dos filas consecutivas $i,i'$ de $X$.
Su diferencia de pesos vale $w_{i'}$ tras cada columna cruzada completa.
En una columna incompleta de vértice $y\in Y$ puede descender hasta $w_{i'}-w_y$.
Este valor es no negativo por el orden de pesos.

Entre el último centro de $X$ y $q$ queda la diferencia $w_q$ tras cada columna completa.
Durante la primera columna puede valer cero.
Al activarse $(q,y)$, antes de incorporar su columna, pasa temporalmente a $w_q-w_y$.
Ambos valores satisfacen (1).
Esto verifica toda la lista y permite concatenar cualquier cantidad de módulos consecutivos. ∎

**Controles.** ancla_doble_siempre.py verificó 2.426 patrones y todos sus prefijos.
Los códigos construyen espacios abstractos reales mediante sus particiones de pares.
ensaya_concatenacion_anclas.py comprobó 35 construcciones, hasta ocho módulos y 35 exteriores.
El primer teorema no impone ninguna restricción de separación entre pesos.
