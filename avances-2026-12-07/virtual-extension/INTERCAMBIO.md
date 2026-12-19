# Dos excepciones con anfitriones livianos

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

Conservamos la [notación de los dos soportes](DOS.md). Hay m ordinarios de peso w y dos excepciones de pesos x,y con `y≥w`. Las columnas X,Y indican sus parejas con ordinarios. U aloja la pareja de las excepciones, las masas de las columnas son `g_j` y las cargas de parejas ordinarias son `p_j`. Se permiten anfitriones ficticios de masa cero. Tomamos `m≥2`.

**Proposición.** Vale Stanley si `g_j≤y` para cada columna de X que no está en Y. No se requiere cota para las demás columnas. La pila virtual es de un eje.

Con dos o más columnas comunes basta [el teorema de los dos soportes](DOS.md), incluso sin la cota. Suponemos entonces cero o una columna común.

## 1. Bloques de las filas superiores

Borrá las excepciones en orden x,y y después los ordinarios. Las dos primeras filas llevan las mismas fichas que en [DOS](DOS.md), pero pueden diferir en el orden de las clases.

Emparejá cada columna exclusiva de X con una exclusiva de Y. Cada par ocupa dos posiciones contiguas en la fila inferior de esas dos. Escribí u para la masa de la columna de X y v para la de Y. La fila superior se construye por bloques.

* Antes de U poné arriba `[w+u,v]`. Si abajo va `[u,w+v]`, el primer corte tiene diferencia w. Si abajo va `[w+v,u]` y `u≥v`, el primer corte tiene diferencia `u−v≤y`. Si `u<v`, usá el final del bloque superior. La diferencia es `u≤y`.
* Después de U usá el orden superior inverso. La masa de U en la fila superior es y mayor, de modo que la diferencia pasa de δ a `y−δ` al invertir los dos bloques. La prueba anterior permite ambas orientaciones abajo.
* La columna común, si existe, forma un bloque de una sola posición con la misma masa en ambas filas. U y las columnas restantes se ponen entre bloques, en el mismo orden en las dos filas. Las diferencias en los bordes de bloques valen cero antes de U e y después.

Así se cumple la ventana y para toda orientación. Un corte propio posterior siempre tiene testigo propio, porque la diferencia de los totales es y. Las columnas vacías se omiten.

## 2. Cómo ordenar los bloques y repartir las cargas

Prepará dos listas de longitud m. La primera contiene las marcas de Y. La segunda contiene las exclusivas de X y un símbolo vacío de carga cero si hay una marca común.

En cada lista emparejá un elemento de carga mínima con otro cualquiera y dejá los demás como grupos individuales. En la primera lista, si hay una marca común, exigí que pertenezca al grupo doble. En la segunda, si hay símbolo vacío, usalo como mínimo. En cada lista la diferencia entre las cargas extremas de los grupos es a lo sumo `⌊m/2⌋`. Emparejá estos grupos por carga en sentidos opuestos. Así quedan `m−1` parejas de grupos con el mismo límite para la diferencia de cargas, como en [DOS, §2](DOS.md).

Cada pareja de grupos representa un hueco entre marcas Y. Ordená los huecos de forma que los grupos dobles de ambas listas queden en el mismo hueco o en dos huecos consecutivos. Al desplegar en orden cada lista, un grupo doble del hueco i ocupa los bloques i e `i+1`. Por eso los dos dobles comparten al menos un índice de bloque. Si hay marca común, ponela en ese índice en la primera lista, y el símbolo vacío en ese mismo índice de la segunda.

Leé ahora las dos listas desplegadas en paralelo. Cada bloque contiene una marca de Y y, salvo en la marca común, también una exclusiva de X. La dirección se determina por el hueco donde ha sido cargada esa exclusiva. En el bloque j puede estar en el hueco j, en cuyo caso se coloca a la derecha de su marca, o en el hueco `j−1`, a la izquierda. Son las únicas opciones porque cada lista tiene un solo grupo doble. El mismo argumento asegura que la carga de cada marca de Y se contabilizó en un hueco adyacente.

Con esto, cada columna de las dos listas está en el hueco asignado o en uno de sus extremos. Agregá U y las columnas que faltan una por una al hueco de carga mínima y colocalas entre los dos bloques que lo delimitan. Se conserva la cota de las cargas. La [construcción de flujo y suavizado](RESULTADO.md) completa las filas desde Y. El paso superior ya está verificado y las [correcciones por pareja](APLICACION.md) dan la serie buscada. ∎

## 3. Control

[intercambio.py](intercambio.py) implementa la distribución en huecos, completa las filas y comprueba por cortes las dos filas superiores. Se verificaron 408 casos con `2≤m≤18`, con cero y una marca común, masas entre cero e y para las exclusivas de X y hasta diez veces y para las demás columnas. Se reproduce con `python3 -B intercambio.py` mediante la cola en la Mac de trabajo.
