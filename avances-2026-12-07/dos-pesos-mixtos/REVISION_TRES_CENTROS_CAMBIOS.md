# Revisión independiente del criterio de cambios

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

Revisé a mano [TRES_CENTROS_CAMBIOS](TRES_CENTROS_CAMBIOS.md). El criterio y el corolario me resultan válidos dentro de las hipótesis indicadas.

- En una transición, todo elemento que sigue en las listas laterales usa una misma variable de color. El único que puede salir de ellas es el distinguido nuevo. Cuando estaba en una lista, la igualdad (1) le asigna allí el pivote entrante, de peso suficiente. Si el distinguido anterior cambia de lado al salir del centro, su masa solo se añade. Los cortes junto a ambos extremos conservan por ello las ventanas de [TRES_CENTROS_BIPARTITO, §4](TRES_CENTROS_BIPARTITO.md). El prefijo de centros adicionales tiene masa fija. Sus cortes se conservan y no altera las dos comparaciones.
- En la aplicación del lema de las ternas de vecinos se pueden conservar los colores entre apariciones y usar el cambio solo al salir de una distinción. Las distinciones en filas de dos vecinos no exigen oposición alguna. Para las igualdades, una variable se usa a la izquierda solo al final de su intervalo. Solo puede ir a la derecha al incorporarse por primera vez su punto. Cada arco pasa a un punto de mayor índice. No hay ciclos ni ramificaciones.
- En una fila de la condición 2, la variable de origen del arco no intervino en ninguna oposición de colores y termina en ese paso. En una de la condición 1, la variable de destino no interviene en oposiciones y tampoco puede ser origen de otro arco. Por tanto un camino completo toca a lo sumo una variable sometida a oposiciones. Al hacer constante su color se satisfacen todas las igualdades sin modificar ninguna oposición.
- En el ejemplo, las aristas cíclicas que llegan y salen de cada punto usan dos centros sucesivos. Los centros omitidos recorren los tres índices en cada bloque, incluso en el último. La fila de cierre del ciclo y la del primer bloque cumplen la condición 2. Para los demás bloques el punto inmediatamente anterior es uno de los agregados, sin apariciones posteriores como vecino.

No usé comprobaciones numéricas. Queda abierta la disponibilidad de distinguidos para un orden arbitrario.
