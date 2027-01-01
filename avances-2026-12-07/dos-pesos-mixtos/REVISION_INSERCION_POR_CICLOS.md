# Revisión de Inserción por circuitos de ciclos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura de las pruebas

Se revisó [Inserción por circuitos de ciclos](INSERCION_POR_CICLOS.md) en dos vueltas.
Antes de leer el control o registro del autor se hizo una primera lectura y se escribió y ejecutó un programa independiente.
No quedan objeciones a las pruebas candidatas a mano.

**§1.**
Los descensos existen también con sitios nombrados que coincidan, pues se pide disminución estricta en el eje.
Cada salida se cierra con un camino en un eje diferente y está en algún elemento del circuito.
El conteo de rangos en los filtros de un eje deja exactamente el primer momento como condición de igualdad, sin exigir simplicidad de los ciclos.
La paridad de salidas en los otros dos ejes evita que la unión de dos listas de índices sea el circuito completo.
Al intersectar con la tercera base basta que la unión de la intersección y la tercera esté incluida en una unión de dos.
Resultan las bases indicadas.

En el cociente de ternas, las aristas usadas se reparten por pares de índices porque la suma se toma módulo dos.
El borde común toma valores en los sitios del filtro positivo.
Cambiar las tres cadenas por una cadena común de ese filtro identifica exactamente los bordes del subespacio de incidencia.
Si el borde es cero, las tres cadenas ya son ciclos de filtros dobles y dan la combinación de pares iguales que se quiere anular.
En la otra dirección, un sitio del filtro positivo tiene los tres caminos de descenso requeridos, por lo que su clase está en la imagen.
Así el cociente cuenta las componentes y la dimensión en las bases es cero o uno según exista o no un índice omitido.
Una coincidencia de sitios daría dos vértices aislados del filtro de esa posición porque las longitudes son positivas.
La diferencia triple de [Ciclos canónicos](CICLOS_CANONICOS.md), §3, se aplica con estas bases y la dependencia única del filtro de cero.

**§2.**
En cada extremo de una arista interior hay a lo sumo un eje en que puede dar un descenso.
Por tanto se puede cerrar la arista siguiendo en ambos extremos un eje que no la vuelva a usar.
La necesidad se deduce entonces del §1.
La poda es admisible porque el camino alternativo de una arista está en todos los filtros que la contienen.
La demostración del corolario de poda de Ciclos canónicos usa la conectividad de los filtros y potenciales sobre las aristas, independientemente de la serie matroidal.
Al restaurar una arista, el ciclo nuevo aporta una coordenada independiente y sustituir el antiguo por la suma mantiene la relación.
El primer momento obliga a que se conserve la masa que solo se había acotado por arriba.

**§3.**
Al contraer los árboles la paridad se puede corregir de manera única desde las hojas, y en el núcleo de la proyección de réplicas basta trabajar por arista.
La elección final de una réplica de una aparición activa tiene a lo sumo una opción prohibida.
En las demás aristas duplicadas la condición de paridad es justamente la que permite completar cada base local con la suma requerida.
Las etiquetas de las aristas de los árboles que intervienen en el levantamiento dominan las de los ciclos originales, por incidencia.
La ecuación (4) permite aplicar el §1 a la nueva lista para obtener igualdades.
En el momento cuadrático la diferencia es $2a\sum G+(|G|-L)a^2$, con $|G|-L=1$, lo que da $\sum G=n$.
Las dos restricciones locales se siguen respectivamente de la distinción de posiciones y de la ausencia del monomio de etiqueta de una arista de árbol.
En particular no puede haber tres réplicas.

**§4.**
En la tabla se verificaron por mínimos los seis primeros ciclos y sus longitudes.
El camino entre los dos extremos da la masa $t+u+T$ y cada paso sucesivo usa una salida a cada lado y aporta $x+p_i$.
La arista duplicada lleva exactamente los dos colores elegidos por sus inactivos, incluso al insertar en las posiciones extremas.
Los rectángulos de la proyección fallan en cualquier orden de sus dos lados por $x>\max(t,u)$.
La extensión con todas las cuerdas usa siempre la misma etiqueta activa $(x,0,0)$.
El camino de cada cuerda vuelve por índices consecutivos, de manera que la masa de su ciclo es la suma de los pesos en ese intervalo.
En los dos extremos el grado final es $m+(m\bmod 2)$.
Se conserva la inserción aun en presencia de un subgrafo completo de tamaño arbitrario.

## 2. Controles propios

[Programa](revision_insercion_por_ciclos/control.py) y [registro](revision_insercion_por_ciclos/control.log) en Python 3.12.

- Se enumeraron circuitos sobre grafos de dos sitios y el vértice auxiliar usando todas las cadenas pares y eliminación binaria.
  Hubo 168 circuitos para cada uno de tres casos con seis aristas y 13.888 para cada uno de dos casos con siete.
  Se incluyeron sitios de posición coincidente, sitios distintos con y sin arista de conexión, y un par oblicuo con una salida de etiqueta presente que se ensayó también omitiendo esa salida.
  Hubo un único circuito exacto en cada uno de los dos grafos admisibles.
  Se comprobó la equivalencia de ausencias en todos los exponentes menores que la masa por coordenada y la identidad del perfil mediante divisores.
- Para los dos circuitos exactos se ensayaron las asignaciones de colores y elecciones de actividad.
  En siete y cinco casos admitidos se verificaron las restricciones locales y la serie para pesos nuevos uno, dos y cuatro.
- Se comprobaron 1.568 inserciones de la familia del §4 por comparación de sitios y series.
  Para $3\le m\le10$ se añadieron todas las cuerdas y se comprobaron el grado de los extremos, los ciclos, la dependencia única y el perfil anterior a la inserción.

Los controles son ilustrativos y no intervienen en la prueba.

## 3. Segunda vuelta

Se releyó el texto ampliado con las restricciones locales y el ejemplo de grafos completos.
Se comprobó la correspondencia del programa del autor con el §5, incluidas las seis inserciones en ciclos activos no simples.
Se reprodujeron sin diferencias ambos registros.
