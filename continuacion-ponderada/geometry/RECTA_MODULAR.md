# Unir pilas que terminan en una misma recta

Sea $L$ una recta de un espacio lineal ponderado de rango tres.
Particionemos sus puntos, y los del espacio restante, entre módulos disjuntos $A_1,\ldots,A_r$.
Cada módulo contiene al menos dos puntos de $L$ y un punto exterior.
Toda recta larga distinta de $L$ debe estar contenida en un módulo.
Una recta es larga cuando tiene al menos tres puntos de la simplificación.

**Teorema.** Supongamos que cada módulo dispone de una pila ordinaria con las siguientes propiedades.
Borra sus puntos exteriores y conserva todos sus puntos de $L$.
Entonces el espacio completo dispone de una pila con esas mismas propiedades.
Todas las multiplicidades son arbitrarias e independientes.

**Prueba.** Basta unir dos módulos $A,B$, pues la conclusión permite repetir la operación.
Llamemos $R=A\cap L$ y $S=B\cap L$.
Sean $q$ el primer centro de $B$ y $G_1,\ldots,G_t$ sus grupos ordenados.
Ordenemos los puntos de $B$ poniendo primero $q$ y refinando después $G_1,\ldots,G_t$ individualmente.

Ejecutemos las filas originales de $A$.
En cada una, después de sus grupos, añadimos la lista fija de $B$ como grupos individuales.
Todos son realmente individuales.
El centro está fuera de $L$ y ninguna recta larga distinta de $L$ atraviesa ambos módulos.
Los cortes interiores de $A$ conservan sus ventanas anteriores.
Los cortes ubicados desde el extremo derecho de $A$ retroceden exactamente el peso borrado.
Por tanto cada nueva fila queda anidada.

La última fila local de $A$ presenta todos los puntos de $R$ individualmente.
Dos puntos distintos de $R$ definen $L$, que evita al centro eliminado.
Denotemos por $r_1,\ldots,r_u$ su orden.
Prosigamos con las filas de $B$, anteponiendo siempre $r_1,\ldots,r_u$ como grupos individuales.
En la transición, los cortes propios dentro de $R$ se conservan.
El extremo derecho de $R$ también se conserva.
Cada corte interior en la primera fila original de $B$ aparece abajo aumentado en $w_q$.
Esto se deduce del refinamiento de $G_1,\ldots,G_t$ inmediatamente posterior a $q$.
En las filas siguientes se conservan los cortes de $R$.
Los demás se trasladan por el peso constante de $R$.
Las filas vuelven a quedar anidadas.
El resto terminal es exactamente $R\cup S$, colineal.
El criterio de apilamiento prueba la pureza y el histograma requerido. $\square$

**Ejemplo.** Se admiten arbitrariamente muchos módulos con tres exteriores.
Si estos son colineales, ordenemos sus centros por peso decreciente.
En cada fila, los exteriores restantes pertenecen a un único grupo.
Ubicamos ese grupo siempre en el mismo sitio entre las anclas.
Los cortes retroceden exactamente el peso eliminado, o se conservan.
Si los tres exteriores no son colineales, sus tres secantes tienen anclas distintas cuando existen.
Ordenando los bloques de parejas como en CUATRO_EXTERIORES se obtiene el borrado exterior.
También se admiten cuadrángulos exteriores con una o dos identificaciones de anclas opuestas.
Se aplica la tabla de siete patrones de CUATRO_EXTERIORES.
En todos estos ejemplos pueden variar libremente las geometrías y los pesos entre módulos.

**Controles.** recta_modular.py arma pilas con hasta diez módulos y 64 clases.
Contrastó sus 5.395.282 monomios totales por histogramas.
rev_pegar_recta.py verificó independientemente 80 espacios y 187.409 monomios.
