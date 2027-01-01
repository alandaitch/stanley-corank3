# Revisión independiente de Ciclos del módulo canónico

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Se revisaron los dos criterios de [Ciclos](CICLOS_CANONICOS.md) y se escribieron y ejecutaron programas propios antes de leer el control del autor.

La necesidad en A requería una salvedad.
Una arista adicional de longitud mayor que todas las masas iniciales de las rectas puede exigir un ciclo que use la última posición de la lista.
Así ocurre al tomar todos los sitios de masa seis, un descenso mínimo por eje y sitio y una sola arista adicional de longitud tres.
Se señaló esta dificultad al autor, que también la había advertido.
El §4 incorpora el ejemplo y limita la necesidad.

En el §2, si el mínimo de una pareja tiene una coordenada empatada, el primer paso lateral que no acorta la distancia elimina el empate o llega al tercer vértice.
En ese último caso el descenso del otro sitio permite usar la misma inducción o encuentra el tercer vértice.
La dirección recíproca usa la primera arista de un camino en el filtro del mínimo óptimo, incluidas las salidas.

En el §3 se calcula el defecto de la fórmula de inclusión y exclusión para tres subespacios.
La aplicación a los tres bordes iguales permite anular toda terna con borde par.
En el origen hay una terna con borde impar usando tres caminos desde el mismo sitio.
La paridad no depende de la expresión porque la diferencia utiliza una cadena común sin salidas.
En (7) el signo de la contribución del origen se comprueba con la inversión del numerador del ideal.

La suficiencia de A usa el orden de las masas.
La disminución de los primeros cuadrados por cada unidad de masa es a lo sumo dos veces el máximo prescrito.
El último cuadrado gana estrictamente más por unidad si hay disminución, lo cual es imposible.

En B, cada filtro de un solo eje omite algún miembro del circuito porque hay un ciclo que utiliza una salida por ese eje.
El primer momento hace exactas todas las cotas de rango respectivas.
Al sumar los términos cruzados del segundo momento se deduce lo mismo para dos ejes.
En la reducción de tres caminos, el índice con umbral al menos dos asegura que las tres expresiones pertenecen a una sola familia independiente.
Cada sumando aparece entonces en cero o dos expresiones.
Esto permite modificar cada camino con ciclos del filtro correspondiente incluso si alguno de los umbrales intermedios es cero en una coordenada.

## Segunda vuelta

Quedaron precisados el §1 y el argumento de potenciales del §4.
La función lineal extendida a las aristas es un coborde en cada filtro indicado.
Sus potenciales coinciden en las intersecciones, que contienen al vértice auxiliar y son conexas.
La desigualdad estricta asegura que se cubren todas las aristas.
En el corolario de poda basta cubrir las del ciclo omitido.
Una arista de éste que no se cubra tiene exactamente la etiqueta del ciclo y contradice el final de la poda.

Se revisó también la prueba alternativa del §5.
En el filtro de un solo eje la suma de los dos caminos tiene una salida por cada uno de los otros dos ejes.
La base debe contener un ciclo con paridad impar en esas dos clases de salidas.
Esto da directamente que la unión de los dos conjuntos de índices es propia.
No hace falta el segundo momento en esta variante.

En el §6 las dos masas que usan la arista interior son respectivamente $n-b-c$ y $n-a-c$.
La igualdad de los coeficientes de las salidas obliga a tomar todo el circuito en una relación no vacía.
No se hallaron objeciones pendientes.

## Controles ilustrativos

- [Filtros](revision_ciclos_canonicos/filtros.py) y [registro](revision_ciclos_canonicos/filtros.log).
  Para masas de tres a siete y de uno a tres sitios se enumeraron todas las elecciones de una flecha de descenso por sitio y eje.
  Se identifican los grafos iguales para el mismo conjunto de sitios.
  Se calcula el núcleo de cada matriz de incidencia por eliminación binaria.
  En los grafos con todos los filtros conexos se comprueban (6) y (7) contando divisores.
  Las columnas indican masa, cantidad de sitios, grafos, grafos conexos en todos los filtros y, entre estos últimos, los que tienen alguna arista interior oblicua.
- [Circuitos](revision_ciclos_canonicos/circuitos.py) y [registro](revision_ciclos_canonicos/circuitos.log).
  Se ejecuta en la misma carpeta que el anterior, con Python 3.10 o posterior.
  Se usaron dos sitios en masas de cuatro a ocho y tres sitios en masas cuatro y cinco.
  Se enumeran los ciclos simples por subconjuntos de aristas, se elige una base y se exige que su suma sea un ciclo simple posterior a todos sus elementos.
  En una primera versión de este control la lista de ciclos simples no estaba ordenada por el entero que representa cada subconjunto y se repetían circuitos.
  Se corrigió el orden y se repitió el cálculo.
  Se informa masa, sitios, circuitos y circuitos que alcanzan el primer momento.
  En estos últimos se comprueban el segundo momento y el numerador por divisores.
  Por ejemplo en masa cinco con tres sitios son 304063 circuitos y 235 aciertos.

Finalmente se leyó y se ejecutó el [programa del autor](control_ciclos_canonicos.py).
Se reprodujo su [registro](ciclos_canonicos.log).
Los controles no intervienen en las pruebas a mano.
