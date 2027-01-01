# Replicar una pila por copias separadas del próximo pivote

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado para rectas completas

Sea $N$ simple de rango tres con pesos enteros positivos arbitrarios. Reemplazamos cada punto $i$ por un grupo de $m\ge1$ puntos distintos, todos de su peso $a_i$. Consideramos otra geometría simple de rango tres en estos grupos.

Para cada recta $L$ de tres o más puntos de $N$ pedimos $m^2$ rectas, cada una con un punto de cada grupo de $L$ y solo de ellos. No hay otras rectas de tres o más puntos. Equivalentemente se coloca un diseño transversal con grupos de tamaño $m$ sobre cada recta larga. En efecto cada par entre dos grupos de $L$ aparece una vez por conteo. El teorema supone la geometría dada. No afirma que existan los diseños para todos los parámetros.

**Teorema.** Si $N$ con esos pesos admite una pila real anidada en un eje, también la admite la geometría nueva con los pesos indicados. Por tanto el vector $h$ del dual de su expansión es una O-sucesión pura.

**Aplicaciones.** Con hasta diez puntos en $N$ se puede usar [el teorema de diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md) con asistencia de cómputo. Con Fano se usa [la prueba a mano en conos, §2](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md). En §4 admitimos además **cualquier subconjunto de las ternas** de la construcción de Fano. En ambos casos $m$ es arbitrario. El número de puntos simplificados puede ser arbitrariamente grande.

La replicación no necesita cómputo. Los grupos pueden compartir pesos.

## 2. Las ventanas de la réplica

Numeramos los puntos por el orden de borrado de la pila original. Sea $P_i$ la lista de masas de la contracción por $i$ en los puntos desde $i$ hasta el final. Su masa es $S_i=\sum_{j>i}a_j$. Al quedar rango dos seguimos borrando en cualquier orden, con una parte de masa $S_i$ si es positiva y lista vacía si es cero. Estos pisos no aportan monomios en la pila original. Contamos también los extremos de cada lista como cortes. En particular una lista vacía tiene el corte cero.

Recordemos el test entre $P_i$ y $P_{i+1}$ con $b=a_{i+1}$. Para cada corte $l$ de la segunda lista hay un corte de la primera en $[l,l+b]$. Para los extremos basta la diferencia de masas. Por eso se conserva al completar el orden tras llegar a rango dos.

Borramos juntos los $m$ puntos de cada grupo, uno por piso. En todos los pisos del grupo $i$ usamos $m$ copias de $P_i$. En el primero ponemos entre ellas $m-1$ separadores de masa $a_i$, uno en cada espacio. En cada paso interno suprimimos un separador, sin mover nada más. Llegamos al último piso del grupo con las copias concatenadas sin separadores.

En un paso interno, un corte nuevo ya estaba en la misma posición o desplazado en $a_i$ hacia adelante. Al cambiar de grupo pasamos de
$$
 P_i\ P_i\ \cdots\ P_i
 \quad\text{a}\quad
 P_{i+1},\ b,\ P_{i+1},\ b,\ \ldots,\ b,\ P_{i+1}.
$$
El comienzo de la copia $j$ es $(j-1)S_i$ **en ambas listas** porque $S_{i+1}+b=S_i$. Cada corte nuevo está en una copia, incluidos los extremos de los separadores. Sirve la ventana de la misma copia original. Esto vale incluso si las copias nuevas son vacías. Los testigos de cortes propios son propios porque el intervalo de la ventana no alcanza los extremos exteriores.

## 3. Por qué las listas son reales

Al contraer un punto del grupo $i$, los demás puntos de su grupo aún presentes quedan individuales. Para cada recta original por $i$ con otros puntos posteriores, hay $m$ rayos sobre los grupos posteriores de esa recta. En cada uno queda exactamente una letra de cada grupo posterior correspondiente. En efecto, fijado un segundo grupo, sus $m$ puntos determinan las $m$ rectas por el punto contraído. Si la recta original solo tenía dos puntos se obtienen $m$ individuales. Al restringir a los grupos posteriores solo se quitan letras de los grupos eliminados y se omiten los rayos vacíos. Esto da exactamente las $m$ copias de cada parte, incluso cuando todos los grupos pendientes corresponden a puntos originales colineales.

Se obtienen las contracciones reales con la masa correcta. Se detiene la pila al caer el rango si eso ocurre antes del final. En ese caso las listas restantes dan escaleras vacías. La serie por borrado y contracción y la pureza por las ventanas son las de [la pila real](../../RESULTADO.md). Esto prueba el teorema. $\square$

## 4. Ternas parciales, con una prueba especial para Fano

Sea ahora $N$ de rectas de hasta tres puntos. Supongamos que la pila original admite **abrir independientemente cada pareja**. Esto significa que en cada lista está fijado cómo partir cada pareja en dos letras consecutivas y que las ventanas valen para cualquier elección simultánea de las aperturas. Se incluye la continuación del orden hasta vaciar el conjunto. Una pareja correspondiente a la última terna colineal se considera también si la hay.

En la nueva geometría admitimos cualquier cantidad $f_L$ de ternas sobre los tres grupos de cada terna original $L$, con una letra de cada grupo. Pedimos que no haya otras rectas de tres o más puntos. Automáticamente $0\le f_L\le m^2$ por disjunción de pares. No se exige completar las ternas a diseños.

**Teorema.** Con la hipótesis de aperturas independientes se obtiene una pila virtual y el vector $h$ del dual de la expansión es una O-sucesión pura. En particular vale para las siete ternas de Fano con cualquier cantidad admisible de ternas en cada una, para cualesquiera pesos de los siete grupos.

**Prueba.** Una terna original da una pareja en el piso del primer grupo borrado de sus tres grupos. En la réplica hay $m$ copias de esa pareja en cada uno de los $m$ pisos del grupo. Escribimos $f_L=um+v$, $0\le v<m$. En $u$ copias conservamos la pareja en todos los pisos. Si $v>0$ la conservamos también en una copia adicional en los últimos $v$ pisos. En los demás casos la abrimos. Las elecciones se hacen por separado para cada terna.

Dentro del grupo, de un piso al próximo se quita un separador y solo se **cierran** parejas. Cerrar parejas quita cortes y no altera los restantes. Se conserva la ventana interna. De un grupo al siguiente se comparan las mismas copias que en §2. En cada copia, los dos pisos originales con esas elecciones de aperturas son compatibles por hipótesis.

Para la serie, sin parejas todas las listas son las del uniforme ponderado en los puntos nuevos. La fusión de dos letras de pesos $a,b$ en un piso de pivote de peso $c$ resta en el polinomio de Tutte
$$
 [a]_x[b]_x[c]_x,\qquad [a]_x=(x^a-1)/(x-1),
$$
por la [corrección por pareja](../virtual-extension/APLICACION.md). La misma resta por terna real se deduce de [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md). Se puede contar hasta que no quede ninguna letra, pues con una letra o ninguna la escalera es vacía. Se hicieron exactamente $f_L$ fusiones de cada tipo indicado. La pureza sigue de las ventanas y de que la masa disminuye en el peso del pivote siguiente. Así queda demostrada la variante.

La pila de [Fano en conos, §2](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md) especifica el orden de las dos letras al abrir cada pareja. Verifica cada nuevo corte usando un corte que ya estaba antes de las aperturas. Su orden deja una terna independiente al final, de modo que el resto tiene solo individuales. Esto comprueba la hipótesis para Fano. $\square$

En particular se cubre a mano **toda la familia que impide una sola palabra** en [LIMITE_DE_INTERVALOS, §3](LIMITE_DE_INTERVALOS.md). La necesidad de variar las listas se refiere al método de aquella nota.

## 5. Por qué se intercalan los separadores

Mandar todos los separadores al final puede fallar. Tomemos cuatro puntos de pesos $2,2,5,5$ y borremos en ese orden. Las dos primeras listas son $(7,5)$ y $(5,5)$, de ancho dos, con la terna que une al primer pivote, al segundo y a uno de los dos puntos de peso cinco. El corte cinco usa siete. Para tres copias sin intercalar, la lista anterior es $(7,5,7,5,7,5)$ y la nueva sería $(5,5,5,5,5,5,2,2)$. Su corte 15 pide $[15,17]$, entre los cortes anteriores 12 y 19. Al intercalar se usa $(5,5,2,5,5,2,5,5)$ y ya sirve §2.

El argumento no trata tamaños de grupos distintos ni geometrías internas arbitrarias. Para ternas parciales tampoco basta citar la existencia de una pila sin verificar la hipótesis de aperturas.

[Revisión independiente](REVISION_REPLICAR_PILAS.md).
