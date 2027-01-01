# Revisión de Inserción por contactos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Conforme con [Inserción por contactos](INSERCION_POR_CONTACTOS.md).
El desdoblamiento de una arista agrega una cara y una arista interna, incluso sobre el borde.
Las dos recepciones suman la longitud antigua en cada color por complementariedad.
La construcción local del §3 se puede hacer respetando el orden circular.
Para ello se usan las conexiones consecutivas, antes de elegir el árbol global.
Conservar solo un subconjunto de tales conexiones permite que varias compartan una marca.
Al separar cada intervalo se agrega un lado a sus dos caras extremas.
Las marcas que eran dígonos reciben así al menos un lado.

Para el §4 un ciclo en una componente sin raíz permitiría dos repartos distintos en un color, aun con dos enlaces paralelos.
En el §5 la interpolación usa unicidad en uno, sin exigirla en cero.
La afirmación sobre la pendiente de la posición necesita que la distancia se calcule hasta un arco completo.
Así la contracción de aristas de longitud cero conserva la distancia al arco.
Las tres distancias son no decrecientes y su suma aumenta en uno.
Por tanto solo aumenta una, incluso en las copias de vértices del borde.
La variación de la terna en una incidencia antigua se obtiene normalizando por su mínimo.
Los topes por componentes decrecientes garantizan la no negatividad en ambos extremos de cada arista.

## Segunda vuelta

Pedí que se separara el uso de la hipótesis matroidal.
Verifiqué la observación agregada al §3.
Para una red inicial cualquiera que cumpla los momentos y las desigualdades estrictas indicadas, basta la suma de las masas de las marcas para actualizar el segundo momento.
La necesidad del §4 conserva su propio planteo.
Revisé la tabla del §6 y reproduje el registro del autor.
Sin objeciones pendientes.

## Controles independientes

Preparé y ejecuté los dos programas antes de leer el código del autor.
Las cuentas son ilustrativas.

- [Red](revision_insercion_por_contactos/red.py) y [registro](revision_insercion_por_contactos/red.log).
  Usé las rutinas anteriores de Flujos de caras para obtener un disco podado por conjunto no vacío de sitios.
  Para masas tres, cuatro y cinco hay respectivamente 1, 7 y 63 conjuntos.
  Enumeré las familias de al menos dos marcas que suman la masa, son conexas por contactos y tocan los tres lados.
  Obtuve 13, 126 y 1.823 familias.
  Para las tres primeras por conjunto tomé un árbol del grafo de contactos y un peso de entre $1,n,2n+3$.
  En las 3, 21 y 189 pruebas comprobé los dos momentos, las desigualdades internas y los tres flujos máximos con NetworkX.
  Esto controla el argumento sobre los cortes para un árbol abstracto.
  El programa no asegura que el árbol elegido admita un dibujo sin cruces.
- [Ejemplo](revision_insercion_por_contactos/ejemplo.py) y [registro](revision_insercion_por_contactos/ejemplo.log).
  Para el §6 probé los 256 cortes de cada color en los pesos cero, uno y dos.
  En los dos primeros no falla ninguno y verifiqué los balances de la tabla.
  Las únicas ternas antiguas que cambian son las de las aristas entre 1 y 2 y entre 1 y 6.
  En peso dos fallan respectivamente cero, tres y dos cortes.
