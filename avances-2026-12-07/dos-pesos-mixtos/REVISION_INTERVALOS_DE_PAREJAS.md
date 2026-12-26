# Revisión de Intervalos de parejas y elección simultánea por 2-SAT

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura independiente

Revisé [Intervalos de parejas](INTERVALOS_DE_PAREJAS.md), §§1–5, antes de consultar el programa del autor.

- En una transición con un rectángulo persistente, invertir sus dos listas refleja los cortes respecto del mismo total. Cambia el signo del desplazamiento sin cambiar su valor absoluto.
- En el caso de dos pesos, las cantidades de parejas de cada tipo caben en [Exteriores con pesos propios](EXTERIORES_PESOS.md), §3. Las posiciones de las letras sueltas y de las parejas se pueden asignar a los puntos reales de cada fila por separado. Si empatan las cantidades mixtas se mantienen los paquetes y las únicas pérdidas posibles de cortes se deben a cierres de parejas puras. Ambos signos sirven.
- Para dos filas y pesos arbitrarios basta [Filas sueltas](FILAS_SUELTAS.md), §2, Lema 3. En cada ciclo alternado se empieza en un vértice de peso mínimo, lo que da la diferencia no negativa de pesos. En cada camino el corte perdido llega al extremo de la pareja nueva por una sola letra.
- En cada paso solo importan la mayor demanda de cota inferior y la menor de cota superior. Si están ambas, las presenta un par de rectángulos distintos. La cláusula de ese par verifica la existencia de al menos una frontera que sirva para todas las demandas del paso. Si falta uno de los tipos hay una frontera extrema. Las cláusulas son exactas para esas demandas y esos conjuntos de fronteras.
- Fijado un centro $i$, desde la transición $k_i$ todos los pesos de transición son al menos $b_i$. Antes de esa transición el centro permanece en su frontera inicial. Si en la preparación para $r$ aparece en el interior de la región móvil, debe tener $k_i\le r-2$. En otro caso la fila $r$ ya estaba entre las que lo excluían de su frontera. La fila $r-1$ permite entonces el desplazamiento. El orden junto a la frontera izquierda impide pasar por encima de un centro que estaba en ella.
- Una letra antigua que permanezca en su frontera conserva su origen o lo aumenta en el peso de la transición. Las permutaciones de letras en intervalos disjuntos de su posición preservan la masa a cada lado. Para un intervalo activo en la nueva fila vale lo mismo por la preparación o la actividad anterior. En los dos casos, si toda la ventana fallara dentro de ese tramo nuevo, el corte viejo estaría estrictamente dentro del tramo de partida. Esto es imposible para una letra suelta y queda descartado por el signo o la preparación en un intervalo.
- En la entrada inicial se puede ordenar por peso la inserción de $Q$ y aun así reordenar las sueltas de la última fila de $Q$. Al expandir la primera fila de centros se omite un punto de peso máximo. Los cortes anteriores al lugar omitido alcanzan el final de su pareja, los posteriores alcanzan el principio después de sumar el peso que entra. En el lugar de inserción sirve al menos un extremo.
- El paso a la serie usa [Puente con herencia](PUENTE_CON_HERENCIA.md), §2, con todas las edades nulas. La prueba de esas reglas funciona cualquiera sea el orden de los pesos una vez satisfechas las ventanas. Para un corte interior $0<c<M$ la ventana está estrictamente entre $0$ y el nuevo total $M+b_i$.

## 2. Ejemplo en que importa el horizonte intermedio

Use el núcleo y los tres intervalos del §5 de la nota, pero coloque una segunda fila vacía antes de la pareja final. Así resultan seis centros de pesos
$$
                     (12,11,10,15,17,19)
$$
con los emparejamientos
$$
 02\mid13\mid46,\quad03\mid45,\quad01\mid23\mid56,
 \quad\varnothing,\quad\varnothing,\quad14.
$$

Con las demandas canónicas los dos primeros rectángulos piden respectivamente $(+,+)$ y $(+,-)$. Si se declara móvil un centro solo cuando lo es ya en el instante de su incorporación, ninguno de los dos primeros centros puede moverse. Ambos tendrían que evitar el interior del intervalo total de la fila seis. En cada una de las dos primeras transiciones harían falta signos iguales. No se puede obtener eso con las inversiones permitidas, pues un rectángulo conserva el signo entre las transiciones y el otro lo invierte.

En la regla de la nota $k_1=k_2=4$. Elija las fronteras siete y cuatro en esas dos transiciones sin invertir los rectángulos. En los demás pasos se puede escoger el extremo derecho. La transición de la cuarta fila a la quinta permite mover el segundo centro al extremo izquierdo para preparar el último intervalo. La construcción funciona. La separación se refiere a las demandas canónicas. El control comprueba que si se admiten ambos signos cada vez que lo permiten los cortes concretos, este mismo ejemplo también sirve sin movilizar centros.

## 3. Programa propio

Escribí [control.py](revision_intervalos_de_parejas/control.py) antes de leer el programa del autor. El [registro](revision_intervalos_de_parejas/control.log) se obtiene con `python3 -B control.py` en esa carpeta. Se usa Python 3.10 o posterior.

Se comparan las cláusulas, decididas por cierre transitivo de las implicaciones, con la prueba directa de todas las inversiones y todas las fronteras admisibles por paso. Se usan tres reglas de movilidad.

- En el modo 0 los centros permanecen fijos.
- En el modo 1 son móviles solo cuando pueden serlo desde que se incorporan.
- En el modo 2 se usa el horizonte de la nota.

El primer dígito tras «sí» indica si se han sustituido demandas por libertad de signo al verificar las dos ventanas locales. El segundo indica el modo de movilidad.

En el ejemplo del §5 con cinco pesos nueve, en la extensión de seis centros y en dos variantes de pesos de cinco centros se recorren todas las inversiones y todas las sucesiones de fronteras aprobadas por cada regla. Se verifican las ventanas de todas las filas construidas, con las sueltas de la preparación inicial. Se obtuvieron respectivamente 2560, 14080, 632 y 384 listas, contando con multiplicidad entre reglas.

En otras 600 muestras generadas con semilla fija, de cuatro a doce puntos iniciales y tres a ocho centros, se ensayó una solución por combinación de reglas cuando existía. Se verificaron 3600 listas y 1243 movimientos. Para dos pesos se construyen los paquetes con el orden fijo del programa. Para más de dos pesos en dos filas se buscan directamente permutaciones de los bloques que sirvan con el signo positivo.

En cada uno de los cuatro ejemplos y en cada muestra se reconstruyó además una unión de cajas con las alturas de las filas. Se calculó su serie por columnas y se comparó tras multiplicar por $(1-t)^3$ con
$$
 1-\sum_{A}t^{N-w(A)}\prod_{i\in A}(1-t^{w_i}),
$$
donde $N$ es la masa total y $A$ recorre el vacío, los puntos, las parejas y las ternas reales. Son exactamente los soportes que no generan. La prueba del teorema en la nota es a mano.

## 4. Segunda lectura

Leí los §§1–6 de la versión final y el programa del autor. Quedó explícita la distinción entre el orden de inserción del núcleo y el orden de las sueltas de cada fila.

Comprobé además a mano el recuento de los pesos del §6. Para las demandas del ejemplo la frontera cuatro debe estar disponible en al menos una de las dos primeras transiciones. Esto también basta. Si está disponible en la primera, se invierte el segundo rectángulo y se usan las fronteras cuatro y siete. Si está disponible en la segunda, se usan siete y cuatro sin invertir. La condición es por tanto
$$
                   \min(b_1,b_2)\le\min(b_3,b_4).
$$
Con cuatro pesos posibles, las multiplicidades de los cuatro valores del mínimo de una pareja son $7,5,3,1$. Hay $7^2+5^2+3^2+1=84$ empates. Sumando la mitad de los $256-84$ casos estrictos se obtienen los 170 admitidos por esas demandas.

Reproduje los registros del autor y del control independiente. No quedan objeciones.
