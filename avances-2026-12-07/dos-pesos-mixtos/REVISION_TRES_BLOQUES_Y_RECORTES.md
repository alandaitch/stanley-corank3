# Revisión independiente de tres bloques y recortes en esquinas máximas

25 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Tres bloques y recortes en esquinas máximas](TRES_BLOQUES_Y_RECORTES.md).
Preparé el [programa propio](revision_tres_bloques_y_recortes/control.py)
y su [registro](revision_tres_bloques_y_recortes/control.log) antes de leer el programa del autor.

## 1. Primera lectura

**Haz.**
Tras cada cruce inicial, la horizontal del centro y las horizontales ya incorporadas al rayo actual están en el mismo tramo.
Por ello se puede extraer toda esa parte ante la vertical del punto siguiente.
Para empezar el rayo siguiente basta tomar la horizontal del centro.
El balance entre las letras leídas en ambas direcciones es cero en cada uno de esos giros.
Se extraen las piezas de etiqueta máxima.
Al suprimir la vertical inicial y la horizontal final del centro, la ordenada inicial baja en la masa del centro y se evita el descenso por esa misma masa.
Así se conservan las etiquetas.

**Geometría.**
Las tres rectas por el centro cubren las parejas de ese haz.
Las 27 parejas entre bloques distintos se reparten en las nueve ternas transversales por la unicidad de la tercera entrada de la congruencia.
Hay puntos no colineales.
La suma de pesos de los tres bloques es 702.
Con el centro se obtiene 772.
La perturbación es exactamente la del §4 de [Ciclos](DESCENSO_CICLICO.md) para diez puntos y esa suma.
En el tablero residual se omite solo el peso del centro.

## 2. Agotamiento independiente

Para las letras indivisibles guardé solo el estado local de cada terna.
Una terna intacta aporta las tres parejas pendientes.
Tras fusionar dos puntos quedan las dos parejas que contienen al tercero.
La fusión final no deja ninguna.
Cada pareja pendiente informa que una horizontal precede a la vertical correspondiente.
Por tanto los nueve estados determinan el orden relativo de todas las letras de distinta dirección.

Formé los vecindarios de cada horizontal y de cada vertical en el grafo de parejas pendientes.
Los de las horizontales son los conjuntos de verticales que aparecen después.
Los de las verticales son los conjuntos de horizontales que aparecen antes.
En cada lado están anidados por inclusión.
Dos letras de igual dirección están en un mismo tramo exactamente cuando tienen el mismo vecindario.
Para una horizontal con vecinos, las verticales del tramo inmediatamente siguiente son los vecinos cuyo vecindario tiene cardinal mínimo.
Para cualquiera de esas parejas la suma de las masas de sus dos vecindarios es la etiqueta del giro.

Probé cada transición local exigiendo que todas sus parejas estén en giros de etiqueta máxima.
En las transiciones que cruzan dos parejas, ambas comparten una letra y por tanto el mismo giro.
Así las pruebas de parejas bastan para todo el movimiento.
Las fases actualizadas bastan para el estado siguiente, pues solo se invierten las parejas del movimiento.
Ninguno de los doce recorridos llega a la fusión final.
Coinciden exactamente los recuentos de estados y transiciones de la tabla del §3.

## 3. Verificaciones positivas

En cada lista confirmé la elección de dos códigos por terna de uno de los dos árboles permitidos.
La reflexión intercambia la primera pieza de un árbol con la primera del otro y hace lo mismo con las segundas.
Reproduje las extracciones en las esquinas con el desempate indicado en la nota.
También comprobé el tablero por diferencias finitas en las dos coordenadas y la monotonía en toda pareja de piezas con celdas comparables.
Se obtuvieron 18 piezas en los doce casos.

Para el centro 0 partí de la palabra de los diez puntos y grupos unitarios en las doce rectas.
Comprobé los nueve pasos iniciales de etiqueta 772 y las dieciocho fusiones descritas en el §5.
En cada paso verifiqué la adyacencia en la recta, la disponibilidad de las letras y la maximalidad de la esquina.
Se reproducen todas las etiquetas del §5 y queda un solo grupo por recta.

## 4. Segunda lectura

Revisé el [programa del autor](control_tres_bloques_y_recortes.py) y su
[registro](tres_bloques_y_recortes.log).
El programa conserva la palabra de tramos además de las fases.
Recorre todas las cimas máximas y ambos primeros pasos de cada terna, sin fijar su árbol por adelantado.
Los índices de la perturbación se aplican antes de permutar los tres bloques.
Las dimensiones y el desempate de las listas numéricas concuerdan con el §4.
El cambio de centro usa los rayos y las parejas del §5.

Reproduje ambos registros sin diferencias.
Conforme como resultado candidato asistido por cómputo.
La exclusión se limita al comienzo prescrito en los doce casos indicados.
