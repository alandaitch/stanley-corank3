# Bosques de centros con marcas de pesos arbitrarios

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Sea $N$ simple de rango tres sobre dos conjuntos no vacíos, $Q$ y $T$, con pesos enteros positivos. Los centros $T$ no tienen ternas colineales internas. Toda recta de tres o más puntos que toca ambos conjuntos es una terna. El grafo de centros tiene una arista por cada terna de dos centros, marcada por su punto en $Q$. La lista local de $a\in T$ está formada por las parejas que determinan sus ternas de un centro sobre $Q$ y los demás puntos de $Q$ sueltos. Sea $K$ la mayor masa de bloque entre todas estas listas. Con $B$ el peso máximo de $Q$ se tiene $K\le 2B$.

**Teorema.** Si $Q$ es uniforme, el vector $h$ del dual de la expansión es una O-sucesión pura en cualquiera de los casos siguientes.

1. El grafo de centros es un bosque. Cada árbol admite una raíz desde la cual los pesos de los centros son no decrecientes a lo largo de las ramas. Cada centro pesa al menos $K-1$.
2. Cada componente es un árbol con un camino del que todos los vértices distan a lo sumo dos. Cada centro pesa al menos $K$. Si las distancias son a lo sumo uno alcanza $K-1$.

En ambos casos las marcas son arbitrarias, incluso en aristas de un mismo progenitor. Se permiten aislados y caminos de un solo vértice. No hay límite en el número de pesos ni en las frecuencias de las ternas de un solo centro. El caso 2 incluye caminos, orugas y los árboles conocidos como *lobsters*. Los pesos de sus centros no necesitan seguir ningún orden. En ambos casos el último centro en el recorrido usado en la prueba tiene peso libre, incluso por debajo del umbral y, en el caso 1, sin exigir monotonía en la arista que llega a él.

Se puede reemplazar la uniformidad de $Q$ por la existencia de un ideal puro de grado $D-3$, con $D$ la masa de $Q$, de la serie buscada para $Q$ cuya proyección esté contenida en la escalera de la primera lista ordenada que usa la prueba. En rango menor que tres se toma el vacío. Se permiten también rectas de un solo centro con más puntos de $Q$ si se consideran sus grupos completos al calcular $K$ y se mantiene la condición sobre la primera lista.

[Aristas en la sección](ARISTAS_EN_LA_SECCION.md) permite geometría interna de centros y usa en los caminos una condición de monotonía de pesos de marcas. [Caminos con dos colores](CAMINOS_RANURAS.md) y las pruebas por paridad que culminan en [Orugas con mínimo impar](ORUGAS_MINIMO_IMPAR.md) tratan dos pesos en $Q$ con el umbral $B$. [Estrellas, §2](ESTRELLAS.md) conserva un progenitor al lado de la base entre hermanos de una misma marca. Aquí son útiles dos operaciones distintas, cambiar la marca en el mismo extremo y mover a un extremo un progenitor antiguo. Se usa la observación de saltos enteros de [Centros separadores](CENTROS_SEPARADORES.md).

## 2. Ventanas para recuperar a un progenitor

En un orden en que cada vértice llega después de su progenitor, la palabra de cada fila contiene su lista local y todos los centros anteriores repartidos en dos listas de individuales, una a cada lado. Si hay arista entrante se fusionan el progenitor y la marca en la frontera correspondiente. La marca es una suelta local por unicidad de la recta del par. En la fila siguiente se permite abrir de nuevo la fusión. Hacerlo en el origen de una comparación solo agrega cortes a comprobar.

Sea $D$ la masa de $Q$. Escribimos $W$ para el peso del centro de la fila vieja, que se agrega a la palabra al pasar a la nueva. Para cada corte antiguo buscamos un corte nuevo con avance en $[0,W]$. Usamos los extremos incluidos. Para pasar entre componentes basta insertar el nuevo peso a la derecha de la lista local sin cerrar pareja. Cada corte local viejo se sirve con el primer corte local nuevo no menor, a distancia a lo sumo $K-1$. Por reflexión se puede insertar a la izquierda y usar el último no mayor. Al invertir ambas palabras un avance $v$ se transforma en $W-v$.

**Lema de recuperación.** Sea $p$ el progenitor que se exige en la fila nueva, de peso $P\le W$, $P\ge K-1$. Puede ser el mismo centro que acaba de pasar. Se puede colocar $p$ en la frontera derecha y cerrar con la última letra local nueva de peso $u$ si el último bloque local antiguo pesa al menos $u$. Vale la regla reflejada a izquierda.

**Prueba.** Si $p$ ya estaba, lo reemplazamos en su posición por el centro de peso $W$. Llevamos $p$ al extremo derecho de la base, justo antes de la lista exterior derecha. Si $p$ es el centro que pasa lo agregamos en ese extremo sin reemplazo. La lista local se desplaza en $d=W-P$ si se reemplazó a la izquierda y en $d=0$ en otro caso. Las fronteras exteriores de las listas individuales que no se pierden por el cierre avanzan en cantidades entre cero y $W$. En concreto, antes y después de la sustitución se suman cero y $W-P$ y después de la inserción de $p$ se añade también $P$.

Para un corte local antiguo $t<D$ se tiene $t\le D-u$. El primer corte local nuevo que lo alcanza está a lo sumo en $D-u$, luego sigue disponible. El avance con el desplazamiento exterior no supera $d+K-1\le W$. El corte local $D$ usa el final de la pareja con avance $d+P$. Esto incluye la antigua frontera de la lista derecha. La inversión prueba la regla izquierda. $\square$

Al definir las listas es fácil preparar ese extremo. Se conoce la marca de la arista de llegada siguiente. Si el bloque que contiene a esa marca en la fila vieja ya sirve de reserva entrante, se vuelve a elegir ese lado. Si es otro bloque se pone en el extremo opuesto. En una raíz se elige el lado libremente. Ese bloque, aunque sea una pareja, tiene masa suficiente. La nueva lista coloca su reserva en el lado así indicado y prepara a su turno la transición siguiente.

Por tanto se admite **cualquier** orden de raíces a hijos en que para cada hijo el peso de su progenitor sea a lo sumo el del vértice inmediatamente anterior. En el caso 1 recorremos cada árbol en profundidad, listando un vértice antes de sus subárboles y completando cada uno de ellos antes de pasar al siguiente. Antes de un hijo se encuentra su progenitor o el último vértice de otro subárbol suyo. La condición se cumple. Las comparaciones solo usan pesos hasta el penúltimo centro.

## 3. Dos progenitores simultáneos

En el caso 2 fijamos en cada árbol un camino central, orientado de una punta a otra. Desde cada vértice del camino salen estrellas laterales, cada una con un hijo directo y sus eventuales hojas. Tras cada vértice del camino recorremos sus estrellas, cada hijo directo seguido por sus hojas. Terminamos con el sucesor en el camino, si lo hay. Esta regla se itera desde ese sucesor. El progenitor del camino se mantendrá disponible durante todo el recorrido de sus estrellas.

Supongamos que $p$ está en el camino y va a recibir su primer hijo por la derecha. Para ello ponemos la marca correspondiente al final de su lista local y la de su primer hijo. Se inserta $p$ a la derecha y se cierra con la marca por el lema con $P=W$. Si $p$ había pagado su propia arista entrante a la izquierda, la preparación es posible porque las dos marcas en $p$ son sueltas distintas, por unicidad de la recta del par. En la raíz la elección inicial es libre.

**Hermanos y retornos.** Para cualquier otro hijo directo de $p$, incluido el sucesor en el camino, dejamos a $p$ inmediatamente a la derecha de la base. Abrimos el pago antiguo e insertamos el centro anterior a la izquierda de la base. Ponemos al final local la nueva marca de peso $u$ y cerramos con $p$. Todo corte antiguo local $t<D$ usa el último corte local nuevo no mayor que $t$. La pérdida local no supera $K-1$ y el desplazamiento exterior es $W$. Si en la fila antigua existía el corte local $D$, se sirve con $D-u$, pues $W\ge K\ge u$. Si era otro hijo directo de $p$ sin hojas intermedias, ese corte ya estaba tapado por la pareja antigua. En ese caso basta $W\ge K-1$ y se omite la apertura de la pareja en el origen. Los cortes exteriores antiguos se mantienen a la izquierda y avanzan en $W$ a la derecha, salvo la frontera con la base ya tratada.

**Estrella de un hijo directo.** Si $v$ es un hijo de $p$ fuera del camino con hojas propias, las ordenamos por peso no creciente de sus marcas. Ponemos la marca de la primera al comienzo de la lista de $v$, reservando todavía la última para su pago a $p$. Insertamos $v$ en el extremo izquierdo y cerramos con la primera marca en la fila siguiente, por el lema reflejado. En las filas sucesivas de sus hojas ponemos al comienzo de la lista local la marca que toca. Dejamos $v$ en la frontera izquierda y agregamos la hoja que pasa por fuera de $v$, también a la izquierda. El progenitor $p$ sigue en su sitio a la derecha.

En estos pasos de hoja a hoja, para cada corte local antiguo positivo $t$ tenemos $t\ge u_{\rm anterior}\ge u_{\rm nueva}$. El último corte local nuevo no mayor que $t$ es positivo, por lo tanto está disponible. El retroceso es a lo sumo $K-1$ y el desplazamiento es $W$. El corte local cero faltaba en la palabra antigua por el cierre con $v$. El comienzo exterior de la pareja antigua alcanza el de la nueva y los demás cortes exteriores son inmediatos. Tras las hojas se aplica la regla de retorno a $p$ si hay otro hijo. Se puede entonces liberar a $v$.

Cuando se alcanza al sucesor de $p$ en el camino, ese sucesor puede pagar sus propios hijos por la izquierda, reflejando todo el procedimiento. Al completar la componente se abre el último pago y se pasa a la siguiente sin fusión. Este recorrido solo usa $W\ge K$ en un retorno desde una estrella con hojas y allí basta que el peso anterior alcance el de la nueva marca, además de $K-1$. Para distancia a lo sumo uno no hay tales retornos. Esto da las ventanas del caso 2.

## 4. Entrada y conclusión

Elegimos la primera lista tras preparar el primer pago. Con $Q$ uniforme su proyección se consigue abriendo las parejas de esa lista y usando las cajas de tres segmentos de [Reducción de pesos, §5](REDUCCION_PESOS.md). En la variante más general basta la proyección supuesta.

Toda palabra es la de los rayos reales sobre los puntos anteriores. En efecto solo el progenitor puede formar una pareja con una marca, los demás centros anteriores están sueltos y los grupos restantes son los de la lista local. Por [el Teorema 1 de la raíz](../../RESULTADO.md) las ventanas permiten trasladar y agregar las losas sucesivamente, con la pureza y la serie requeridas. Se conserva la interpretación por soportes al comenzar con un ideal vacío en rango menor que tres. Se demuestra el teorema. $\square$

**Alcance frente al criterio previo.** Si en el caso 1 el peso de todo centro salvo el último alcanza también el mayor peso de la base uniforme y solo hay ternas, la conclusión de Stanley ya se obtiene de [G2 con pesos, §4](G2_CON_PESOS.md). Basta ordenar esos centros por peso, rompiendo empates de padres a hijos. Los bloques locales no pesan más que la ventana más uno después de la primera fila de centros. Para esa primera fila sirve directamente la entrada del §4 de esta nota y se puede ordenar por peso la base por [Filas fijas, §4](FILAS_FIJAS.md). Las siguientes filas tienen a lo sumo una arista entrante. La recuperación del §2 ofrece además el recorrido indicado, aun si baja el peso entre ramas, y se aplica a la variante con proyección y grupos mayores.

[Revisión independiente](REVISION_BOSQUES_PONDERADOS.md).
