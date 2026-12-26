# Dos excepciones y un anfitrión mixto pesado

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea `N=L∪R` simple de rango tres con R en posición general. Sean `X,Y` dos exteriores y sean los restantes m exteriores de peso común w, con `m≥1`. Un anfitrión mixto es un punto de L sobre la secante que une una de las dos excepciones con un ordinario.

**Teorema.** Si algún anfitrión mixto pesa al menos w, vale Stanley. No hay condición sobre los pesos x e y de las excepciones, los demás anfitriones, los emparejamientos ni la cantidad de puntos libres.

La construcción usa dos ejes y una base virtual. Usa la [tabla de primera fila prescrita](RESULTADO.md), el [cómputo por tipo de pareja](APLICACION.md) y W1.

## 1. Una sola lista de la recta

Elegí los nombres para que el anfitrión pesado h aloje un par de Y con un ordinario. Conservá en la base todos los puntos de L, salvo aquellos que alojan una pareja de X con un ordinario y ninguna de Y con un ordinario. Llamá Z a la lista de los que se quitan. El anfitrión de la pareja XY, cuando existe, sigue en la base. No puede alojar una pareja mixta.

En Z, cada anfitrión tiene el rayo de X con un ordinario, el rayo individual de Y, p parejas de ordinarios y los restantes ordinarios sueltos. Ordená los rayos en ese orden, con la clase de L al final. Ordená Z por p creciente, de afuera hacia adentro. Los cortes entre rayos solo se pierden al avanzar, pues cada pareja adicional reúne dos sueltos contiguos. El total exterior es un corte propio porque queda h. Por lo tanto, en la lista vale (C1) de [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md).

## 2. La base virtual con un extremo prescrito

Usá una columna por punto de L conservado y lugares adicionales de base cero para pares no alojados. En lo que sigue ya se quitaron los puntos de Z. Un par antes alojado por un punto quitado pasa a ser un par sin anfitrión.

Borrá por el eje vertical primero X, después Y y después los ordinarios. Construí primero la parte que empieza en Y. Sus m marcas son los lugares de las parejas de Y con ordinarios, usando lugares nulos distintos para las que carecen de anfitrión. Las cargas inferiores son los números de parejas ordinarias por columna, contando por separado las ausentes. Aplicá el teorema de la primera fila prescrita.

Se puede exigir que h sea la primera columna. En efecto, elegí cualquier orden de las m marcas empezando por h. Cuando `m≥2`, juntá una marca de carga mínima con una marca contigua en el hueco común. Cada marca anterior al grupo se asigna al hueco de su derecha y cada marca posterior al de su izquierda. La diferencia de cargas iniciales entre huecos es a lo sumo `⌊m/2⌋`. Si la carga doble es máxima, su exceso sobre cualquier otra es a lo sumo la de la vecina de la mínima. Continuá con las demás columnas al hueco menos cargado, el flujo y el suavizado. Para `m=1` solo importa el orden inicial.

Para preparar la fila de X, recorré las clases de la fila de Y.

* Si un anfitrión aloja tanto una pareja de Y con un ordinario como una de X con un ordinario, conservá su clase de masa `g+w`, donde g es su peso.
* Si aloja solo la de Y, abrí la clase en orden `w,g`. La ficha de peso w es ahora una de las fichas sin anfitrión de X. Cuando g es cero queda solo w.
* Dejá los demás lugares en su sitio. Agregá la ficha y a la columna de XY. Si esa columna no existe, insertá la ficha sola al final.

Hay exactamente m fichas ordinarias en la fila de X. Se usaron todos los anfitriones mixtos de X que quedan y solo ellos. Cada corte propio de la fila de Y conserva su testigo en la fila de X, con diferencia cero o y según la posición de la ficha y. Las aperturas solo agregan cortes. El cálculo de [la corrección por pareja](APLICACION.md) prueba que el ideal de la base tiene la serie debida. Para pesos x e y distintos se cuentan por separado sus parejas con ordinarios.

El extremo elegido pesa al menos w en **todas las filas**. En la de X empieza con w o con `a(h)+w`. Desde Y en adelante contiene a h, con o sin ficha.

Puede quedar solo h en L. Para ese caso se interpreta como vacía la escalera de una sola clase. La identidad de rango dos sigue dando cero con una sola clase. Más explícitamente, para cualquier restricción se cuentan los subconjuntos de rango tres con peso `(t−1)^(|S|−3)`, con suma cero si el rango bajó. Al separar los subconjuntos según usen o no copias del pivote se obtiene la misma recurrencia: el factor de las selecciones no vacías es `[a(p)]_t` y la contracción cuenta los conjuntos que completan rango tres. La cuenta con clases individuales y las correcciones por unión siguen siendo válidas. Al final solo quedan puntos de L y la suma de rango tres es cero. Una fila vacía no aporta monomios ni pide cortes. Las inclusiones ya probadas y la pureza de las filas no vacías bastan. La base inicial tiene rango tres porque contiene los tres exteriores no colineales X,Y y un ordinario.

## 3. Incorporar la lista

Si Z es vacía ya está. Si no, orientá el extremo elegido hacia la proyección que se compara con la pared del anfitrión más interno de Z. Para la altura acumulada C de una fila de la base alcanza con un prefijo M de rayos que cumpla `C≤M≤C+w`, pues su clase extrema pesa al menos w.

* Para `C=x` sirve `x+w`.
* Para `C=x+y` sirve `x+w+y`.
* Para `C=x+y+jw`, con `1≤j≤m`, los prefijos desde el segundo rayo tienen índices 1, luego pasos de dos y finalmente pasos de uno hasta m. Se alcanza j o j+1.

Es el criterio de lados de CW″, directamente por proyección. También vale si la última losa es vacía, que no pide nada. W1 incorpora al primer anfitrión desde adentro. Las incorporaciones siguientes usan los cortes anidados de la sección 1. En cada paso queda rango tres por los exteriores. El ideal final es puro y tiene el vector h requerido. ∎
