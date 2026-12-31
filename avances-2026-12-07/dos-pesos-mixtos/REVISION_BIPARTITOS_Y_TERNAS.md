# Revisión de las ternas por grafos bipartitos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [BPTX1 y BPTX2](BIPARTITOS_Y_TERNAS.md) en dos vueltas.
Tomé [PPLX1](PARTICIONES_PLANAS.md) como antecedente con revisión separada.
No consulté el programa ni los registros del autor.
En la segunda vuelta leí la descripción de su control en el §6.
Inicialmente había considerado ciclos fundamentales.
Para distinguir los métodos usé eliminación entera en mi programa definitivo.

## Primera vuelta

- La bipartición impide tres ternas por un punto.
  Por simplicidad, dos rectas distintas comparten a lo sumo un punto.
  Las incidencias compartidas dan las aristas del grafo inicial.
  Cada vértice de grado $k$ tiene exactamente $3-k$ puntos propios.
- Con seis copias, las aristas nuevas unen lados opuestos.
  Los índices $i+j$ recorren residuos distintos para $0\le j<3-k$.
  También llegan $3-k$ aristas nuevas a cada copia invertida.
  En la primera copia original ninguna arista nueva sirve a dos vértices originales.
  Así las aristas retenidas representan fielmente los puntos cubiertos.
  Restringir las listas conserva cada comparación estricta entre elementos retenidos.
  Agregar puntos sin terna no modifica esas comparaciones.
  Cada clase es uniforme porque las únicas rectas largas atraviesan las tres clases.
  Esto verifica las hipótesis de PPLX1, también cuando no hay ternas.
- Hall da el primer emparejamiento perfecto por recuento de incidencias.
  Los dos restantes se obtienen alternando en ciclos pares.
  Para cualesquiera dos colores, su unión cubre todos los vértices por ciclos.
  Así no hay puentes.
- Las constantes por color de suma cero distinguen aristas de colores distintos.
  Las clases restantes se separan simultáneamente evitando finitos hiperplanos propios de $F$.
  Entre estrellas con ternas de valores diferentes hay una diferencia positiva y otra negativa.
  Ningún desempate altera esos dos signos.
- Sean $v,w$ gemelos.
  Un ciclo simple que contiene a $v$ usa dos aristas de su estrella.
  Alternando signos en el ciclo, las correspondientes en $w$ reciben valores no nulos.
  Por tanto el ciclo contiene a $w$.
  Una componente restante no puede tocar dos veces a $v$, ni dos veces a $w$.
  Si tuviera un solo contacto, este sería un puente.
  Así hay tres ramas, contando la posible arista directa.
- Una arista interior pertenece a un ciclo interior o a un camino entre los extremos.
  En el segundo caso se cierra el camino con cualquiera de las otras ramas.
  Para la arista directa se procede igual.
  Por tanto ninguna clase cruza ramas.
  Sugerí precisar que se evitan las aristas de la rama descartada.
  Los dos vértices extremos pueden seguir en el ciclo.
- Un tercer gemelo faltaría en el ciclo construido con las otras dos ramas.
  Dos gemelos interiores tampoco pueden pertenecer a ramas distintas.
  Bastaría un ciclo por uno evitando las aristas de la rama del otro.
  Son precisamente las dos propiedades necesarias para la separación en el grafo auxiliar.
- Las clases vecinas de una pareja distinta quedan dentro de una sola rama.
  Cada clase vecina de la pareja eliminada pertenece a una rama distinta.
  No puede subsistir un camino entre dos de estas últimas clases.
  Esto excluye los ciclos, incluso si una clase tiene muchas parejas vecinas.
  Cada pareja tiene al menos dos clases vecinas por simplicidad.
  Siempre hay una hija disponible para imponer la comparación opuesta.
  Cada clase se ordena solo al visitarla por primera vez.
  El orden inverso de componentes en la segunda lista resuelve el caso desconexo.

## Segunda vuelta

La nueva expresión del §4 exige evitar las aristas de otra rama prefijada.
Esa precisión cubre también la rama formada por una sola arista.
Revisé la construcción por ciclos descrita en el §6.
Los ciclos fundamentales generan $F$ porque el resto queda soportado en el bosque.
Las diferencias de dígitos tienen valor absoluto a lo sumo dos.
Una potencia de tres domina el doble de la suma de todas las menores.
No encontré objeciones pendientes a BPTX1 ni a BPTX2.

## Control auxiliar independiente

El [programa](revision_bipartitos_y_ternas/revision.py) obtiene los colores por caminos aumentantes.
Elimina las ecuaciones de las estrellas con pivotes enteros de valor absoluto uno.
Para cada arista obtiene su vector de coeficientes en las incógnitas libres.
La igualdad de vectores caracteriza las clases.
Los compara lexicográficamente y comprueba que en cada estrella suman el vector cero.
El orden lexicográfico respeta la suma.
Esto permite trabajar sin seleccionar un único funcional real.

El programa comprueba la descomposición en ramas para todas las parejas de gemelos encontradas.
Examina el bosque auxiliar e impone la comparación opuesta en todas las clases hijas.
Finalmente compara las posiciones de cada par de estrellas en las tres listas.

- Enumeré todos los grafos cúbicos bipartitos simples etiquetados con tres a cinco vértices por lado.
  Las matrices binarias de sumas tres por fila y columna dieron 1, 24 y 2040 casos.
- Tomé todas las matrices binarias con cero a tres filas y cero a tres columnas.
  Excluí solo la matriz de tamaño cero por cero.
  En los 688 casos comprobé las seis copias, los puntos retenidos y las listas restringidas.
- Ensayé 40 grafos por sustitución de aristas en $K_{3,3}$.
  Cada sustitución añade dos vértices y dos ramas entre ellos.
  Una rama es $K_{3,3}$ sin una arista, unido por sus dos extremos libres.
  La otra es directa o del mismo tipo.
  Los antiguos extremos se conectan a los dos vértices nuevos.
  Repetí la operación hasta diez veces, prolongando una rama interior o exterior.
  En los bosques auxiliares se alcanzó profundidad veinte.

En total hubo 2793 grafos ensayados, 634 parejas de gemelos y 604 579 comparaciones.
Se cuentan repeticiones entre grafos isomorfos.
Los ensayos no intervienen en la prueba a mano.

Reproduzca el [registro](revision_bipartitos_y_ternas/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_bipartitos_y_ternas
python3 -B revision.py | diff - revision.log
~~~
