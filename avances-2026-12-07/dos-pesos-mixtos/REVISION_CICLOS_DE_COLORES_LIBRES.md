# Revisión de Ciclos sobre un núcleo con colores y pesos libres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Comprobación de la construcción

Revisé [Ciclos sobre un núcleo con colores y pesos libres](CICLOS_DE_COLORES_LIBRES.md). La hipótesis sobre la proyección del núcleo permite la primera fila por la escalera de los colores abiertos. Si el núcleo tiene rango menor que tres, la primera losa no vacía aparece al haber dos direcciones entre las letras anteriores. La hipótesis de rango total tres, explícita en la versión revisada, garantiza que esto sucederá. Las afirmaciones sobre las componentes de bosque se apoyan en [Bosques por postorden](POSTORDEN_BOSQUES.md), que también admite la condición de proyección en su §4.

Para el §2, si el color $C$ precede a la letra móvil $h$ y esta atraviesa el tramo $I$, el cambio básico en la palabra es
$$
       C\,A\,h\,I\longrightarrow [p,C]\,A\,I\,h.
$$
Antes de $C$ todos los cortes se mantienen. Los cortes después de $C$ y hasta el comienzo de $h$ avanzan $P$. Los de después de $h$ y hasta el fin de $I$ avanzan $P-H$. Se pueden servir las dos fronteras de la antigua $h$ con el mismo corte. Después de $I$ los demás avanzan $P$. Si se fusiona $h$ con el siguiente color $B$, el corte final de $I$ queda servido por el comienzo de la parte fusionada. La misma comprobación vale para $A$ o $I$ vacíos. La reflexión transforma un avance $d$ en otro $P-d$, que sigue en la ventana. La condición de peso afecta solo a $H$ y $P$.

En el §3, al salir del vértice mínimo por el menor de sus dos colores, un fallo exige que todos los demás colores salvo el de llegada sean estrictamente mayores. El fallo en sentido contrario exige la desigualdad estricta opuesta respecto del mayor. Quedan dos extremos únicos. Partir entonces del vecino más liviano deja al vecino más pesado en el puesto penúltimo y al mínimo en el último. El color inicial es interior y el penúltimo es el extremo opuesto al final. Esto asegura las dos desigualdades de pesos, también si hay empates.

En el §4, antes del movimiento se puede mantener $h$ junto a $c_1$ en las nuevas apariciones de ese color juntando las letras nuevas al otro lado. En el paso de índice $j$, si el cierre es posterior, se puede elegir cualquiera de los dos lados del color de destino, pues ambos se alcanzan en el mismo sentido, permitiendo avance nulo de la letra en la palabra. Las apariciones intermedias de ese color dejan libre el lado elegido. Al cierre se usa la segunda desigualdad de pesos. La separación de los dos grupos es válida porque los colores incidentes son distintos.

Para el §5, en una cadena de privados, una vez hecha la fusión inicial la comparación siguiente exige solo los cortes exteriores al grupo. Por eso se puede añadir el pivote en cualquier lugar interno de ese grupo, ordenando sus letras para conservar la vecindad que se quiera usar tras abrirlo. En el cierre se puede escoger la única arista terminal que lleva privados, si existe, y mantener su grupo mientras se abre el otro. Ningún paso posterior necesita volver a cerrarlo. Se respetan las direcciones impuestas por la geometría.

## 2. Recorrido independiente y segunda lectura

Escribí el [programa de revisión](revision_ciclos_de_colores_libres/prueba.py) antes de leer el control del artículo. El [registro](revision_ciclos_de_colores_libres/prueba.log) se reproduce desde su carpeta con Python 3 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

En cada fila el programa conserva una palabra de letras individuales y recupera los rayos usando la recta determinada por cada letra y el pivote. Verifica que cada rayo aparezca de forma contigua y comprueba las ventanas con los cortes propios. Las pruebas incluyen ciclos de tres a cinco vértices sobre tres colores con pesos binarios, todos los patrones de presencia de privados sobre esos ciclos con pesos unitarios en los vértices, y ejemplos adicionales de hasta veinte vértices por ciclo. Se prueban también dos ciclos concatenados con un camino y un aislado, con núcleos uniformes, de rango dos y con una terna interna.

En total se controlaron 3 616 geometrías con 3 656 ciclos y 26 177 puntos privados. Hubo 78 cambios del vértice de inicio y 2 649 movimientos previos al cierre. Se verificaron 757 159 ventanas propias en 72 086 filas.

En 1 781 geometrías se construyeron los maximales de la pila, trasladando los anteriores y añadiendo los de cada losa, y se comprobó su grado común. Por división descendente de los 45 232 maximales se recuperaron 26 205 coeficientes. Todos coincidieron con la cuenta independiente por complementos que generan rango tres. Para esta última se parte del polinomio uno y se restan los aportes de los soportes vacíos, puntuales o contenidos en una recta con al menos dos puntos. El aporte de complementos con soporte contenido en $A$ es $z^{n-w(A)}$, antes de dividir por $(1-z)^3$. Para cada recta se descuenta de su aporte el del soporte vacío y el de cada soporte puntual de la recta, evitando multiplicidades.

En la segunda lectura confirmé las elecciones al prolongar grupos de privados y al invertir el sentido. Ejecuté el control del artículo y reproduje su registro sin diferencias. No quedaron objeciones pendientes al enunciado revisado.
