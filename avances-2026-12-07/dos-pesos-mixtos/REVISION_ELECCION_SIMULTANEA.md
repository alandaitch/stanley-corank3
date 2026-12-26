# Revisión independiente de la elección simultánea de sectores y relleno

26 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Leí [Elección simultánea](ELECCION_SIMULTANEA.md) y completé un control propio antes de consultar el programa del autor.
La prueba de las cotas es candidata a mano.
El problema que decide exige $J\setminus Y=\psi(G)$ en todos los grados, además del perfil en $Y$.

La construcción de la caja enumera todos los sectores del cubo.
En efecto, la esquina superior fuerza toda la cara de su etiqueta por descenso en los ejes restantes.
Al retirar esa cara se obtiene una caja menor y se puede repetir.
Una vez vacío algún eje, las letras todavía pendientes representan caras vacías.
En sentido inverso, al añadir una cara de etiqueta $i$, cualquier punto que antes ganaba por $i$ sigue ganando al subir por ese eje.
Bajar por otro eje conserva la cara de etiqueta $i$.
El truncamiento por coordenadas prolonga las etiquetas a todo el ortante.

En la cara nueva, la posición anterior por su propio eje puede tener ese color solo si entró en el último aumento del mismo eje.
La esquina posterior a aquel aumento decide exactamente esa pertenencia.
Un sucesor transversal futuro llega con un color distinto del que tiene la posición actual.
Si tuviese preimagen, esta sería la posición actual, con el color inadecuado.
Por eso el sucesor pertenece a $Y$.

## 2. Fronteras y espera

En una frontera de eje $r$ el bit se recupera para una posición de grado al menos $M-1$ que no lleve la etiqueta $r$.
El posible predecesor por su etiqueta sigue en esa frontera y, si existe, su grado es al menos $M-2$.
Esto distingue la imagen de $Y$.
Para una posición de $Y$ se necesita el bit guardado solo desde $M$.

En la diagonal de la frontera la etiqueta transversal creciente aparece en un sufijo.
Su primer índice no disminuye al avanzar de grado, pues de otra manera se podría bajar por la coordenada opuesta y adelantar el primer índice en la diagonal anterior.
El incremento es a lo sumo uno al subir por el eje de la etiqueta, incluida la convención del sufijo vacío.
La primera aparición de la etiqueta opuesta desde el otro extremo tiene el mismo comportamiento.
A partir de la segunda posición de cada una de esas etiquetas transversales ya hay preimagen.
Así las posiciones libres que se necesitan en las fronteras se guardan con $O(K)$ bits una vez elegidos los índices iniciales.

Si un punto de la cara nueva se encuentra en la imagen y está presente, su predecesor por el eje de la cara queda en $G$.
Si pertenece a $Y$ y está por debajo de $M$, el predecesor por ese eje ya debió estar presente por la comprobación anticipada.
Desde $M$ se puede recuperar su bit.
Las pruebas de descenso por los demás ejes se hacen dentro de la propia cara.

Cuando falta decidir la existencia de algún sucesor transversal, el punto anterior permanece en la frontera de cada eje cuyo sucesor aún no haya llegado.
Al llegar el último, los otros sucesores transversales están en la frontera anterior de ese eje.
Ninguno puede tener su etiqueta, pues bajando se impondría esa etiqueta al punto que espera.
Se pueden leer por tanto sus bits.
Para la condición fuerte no hace falta esperar, porque los sucesores futuros cambian la etiqueta.

## 3. Costo y segunda lectura

En una columna de la cara los grados son distintos.
Solo $K-1$ grados pueden requerir bits libres, pues $L-M+1=K-1$.
Las comprobaciones son de vecinos, de modo que basta un número constante de columnas al avanzar.
Al conservar los contadores y las decisiones que sobreviven en la frontera queda determinada toda prueba posterior.
Los $K-1$ contadores aportan a lo sumo $D^{K-1}$ elecciones.
El resto aporta $2^{O(K)}D^{O(1)}$, incluidas las coordenadas de la palabra necesarias para reconocer imágenes.

En dimensión fija $c\ge4$ se conserva en cambio la palabra de construcción de la caja, de longitud $c(L+1)$.
La prueba sobre una diagonal sigue dando a lo sumo una posición de $Y$ por cada etiqueta transversal y por cada elección de las coordenadas restantes.
En un grado fijo hay $O((L+1)^{c-3})$ de esas elecciones.
También en un corte de la cara con el grado fijado quedan $c-3$ coordenadas libres.
Los contadores usan $O(k\log(L+2))$ bits y la palabra y las fronteras entran en el límite de $O(k(L+1)^{c-3})$ bits.
La aclaración sobre guardar la palabra en el §7 quedó comprobada.

## 4. Verificación independiente

Ejecute el [programa](revision_eleccion_simultanea/revisar_eleccion.py) con Python 3.10 o posterior y aserciones activas.
El [registro](revision_eleccion_simultanea/revisar_eleccion.log) contiene los resultados.

~~~sh
python3 -B revision_eleccion_simultanea/revisar_eleccion.py
~~~

Para cada palabra ensayada calculé las etiquetas por orden de aparición de sus letras.
Probé cada umbral de grados $M=1,\ldots,L+1$.
Simultáneamente consideré todos los ideales puros previos no vacíos y todas las elecciones de bits de $Y$ por encima o en el umbral.
Cada elección tiene un bit en las máscaras del programa.
Por debajo del umbral se exigió la presencia de todo $Y$.
No fijé metas para los contadores, por lo que se contrastan las dos condiciones para todas las elecciones antes de filtrar por el perfil.

En el control directo usé el cierre por divisores de los presentes del último grado y la inclusión de las imágenes en el cierre del primer inflado.
En el segundo cálculo recorrí las caras en orden, distinguiendo comprobaciones inmediatas, anticipadas y diferidas.
También verifiqué los umbrales y las cotas de puntos de $Y$ por recta en cada frontera de cada prefijo.
Los dos cálculos dieron las mismas máscaras en ambas modalidades.

En tres ejes usé las 90 palabras de $L=1$ y 60 muestras con semilla fija para cada $L=2,3$.
En cuatro ejes usé otras 60 muestras para $L=2$.
Las cuentas incluyen las repeticiones de etiquetas que produzcan palabras diferentes.
Los controles no se usan en la demostración.

## 5. Ampliación al simplex finito

Revisé además los §§9 y 10 tras completar el control anterior.
La caja sin activos es vacía si alguna entrada de $b$ se anula.
En ese caso no se necesitan datos interiores.
Al salir de una caja no vacía se activa el eje por el que se sube.
Los sucesores transversales de ese tipo siguen siendo de $Y$.
La información de las fronteras permite resolver las condiciones al cruzar hacia una región de un activo.

En cada región de un activo solo la primera cara puede necesitar elecciones de bits.
Un sucesor que activa un segundo eje parte del borde de la cara o de una posición cuyo bit ya está determinado por $G$.
Desde un punto con dos sucesores de ese tipo, la suma $|b|=L+1$ y el grado a lo sumo $L-1$ fuerzan los dos excesos nuevos a ser cero.
Por tanto las decisiones anticipadas de esos dos puntos y de las primeras letras de los caminos resuelven todos los cruces entre dos regiones distintas de dos activos.

En la región de activos $i,j$ la posición sin preimagen de cada grado y nivel tiene $x=p_l$.
A la derecha se puede restar por $i$, y a la izquierda por $j$.
Cuando se desactiva un eje al restar, no puede haber preimagen por él.
La etiqueta de la posición actual usa $p_{l+1}$.
Basta conservar los dos niveles anteriores al avanzar y comprobar las pruebas locales.
Esto justifica que se mantenga el coste del §1.

El [segundo control independiente](revision_eleccion_simultanea/revisar_simplex.py) importa las utilidades del anterior.
Su [registro](revision_eleccion_simultanea/revisar_simplex.log) se reproduce con

~~~sh
python3 -B revision_eleccion_simultanea/revisar_simplex.py
~~~

Enumeré las firmas por grado creciente, imponiendo directamente el descenso por los ejes ajenos.
Recuperé los centros admisibles por sus predecesores en $Y$.
Para todos ellos comprobé la descripción de los niveles mediante los caminos y que, después de las decisiones anticipadas, ninguna prueba local necesita dos regiones pendientes distintas.
Recorrí las 12, 60, 336 y 1968 firmas para $L=1,2,3,4$ respectivamente.
Hasta $L=3$ comparé también las dos modalidades con los cierres por divisores para todas las elecciones simultáneas de ideales y bits según cada umbral.
El cálculo no implementa la búsqueda completa del §9.
Reproduje los dos registros del autor.
No quedan objeciones.
