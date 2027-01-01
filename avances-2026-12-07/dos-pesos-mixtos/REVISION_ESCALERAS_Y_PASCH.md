# Revisión independiente de Escaleras, cortes y la configuración de Pasch

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

Revisé [EYPX1 y EYPX2](ESCALERAS_Y_PASCH.md) en dos vueltas.
No encuentro objeciones pendientes.
No consulté los programas ni registros del autor.

## 1. Primera vuelta

**Reducción.** La coloración de las aristas permite completar las incidencias privadas.
En las ocho copias se añade exactamente una arista por cada color faltante.
Desde cualquier copia se puede cambiar el bit de cada color ausente.
Basta acercarse a un vértice donde falte, cruzar y desandar el camino.
Los tamaños de las nuevas componentes excluyen $K_4$ en el caso no cúbico.
La restricción conserva la regla de listas de [Particiones planas](PARTICIONES_PLANAS.md).
En la sustitución de una hoja, las comparaciones estrictas previas se preservan entre bloques.
Esto basta incluso si se deshacen empates.

**Sin cortes pequeños.** Comprobé el argumento de etiquetas.
Dos aristas equivalentes tienen el mismo color.
Al quitarlas queda conexión por hipótesis.
La combinación lineal de filas que expresa la equivalencia fuerza los signos indicados.
En efecto, las magnitudes son constantes por conexión y deben sumar uno en la primera arista.
Para tres aristas equivalentes, el producto de signos daría un corte de dos aristas.

En el caso no bipartito, dos gemelos no vecinos determinan seis coordenadas.
Su imagen tiene dimensión dos por las etiquetas constantes en cada color.
La cuenta de dimensiones da dos componentes bipartitas residuales.
Cada componente residual necesita al menos tres incidencias con los vértices suprimidos.
Por tanto solo hay esas dos componentes.
Tres incidencias repartidas en dos partes con diferencia divisible por tres
deben caer todas en la misma parte.
El grafo completo sería bipartito, contradicción.

**Desempates y escaleras.** En un triángulo de gemelos cada estrella tiene una única salida.
Al ordenar las salidas después de las aristas internas se obtiene una anticadena.
Una clase usada allí incluye una arista interior al triángulo.
Por tanto el desempate de una pareja distinta no puede necesitar esa clase.
Para las parejas restantes basta propagar una elección por cada camino auxiliar.
Un ciclo auxiliar consume las tres incidencias de cada vértice participante.
Esto fuerza la escalera entera por conexión.

En el prisma verifiqué los cuatro pares de comparaciones entre parejas distintas.
La tercera coordenada decrece al pasar de la pareja cero a la uno.
En la misma letra crece la segunda.
De $A_0$ a $B_0$ crece la primera.
De $B_0$ a $A_0$ crece la segunda.
En la escalera torcida aumentan las posiciones de $X$ entre las parejas cero y dos.
Las de $Z$ siguen el orden opuesto.

Pedí explicitar dos compatibilidades del §4.
Una afecta a las verticales dentro de $I$ y al orden de los hijos de $I$.
La otra concierne a los dos órdenes pedidos para cada par $H_0,H_1$ en $X$.

**Cortes de dos aristas.** Ambos extremos del corte deben ser distintos en cada lado.
Si coincidieran, la conexión con el resto de ese lado sería un puente.
En el cierre mínimo, cualquier corte de dos aristas daría otro más pequeño.
Se elige para ello el lado que contiene a lo sumo un extremo virtual.
La apertura de la arista virtual en el otro cierre evita dos aristas cerradas paralelas.
También evita el único caso excepcional.
Para un cierre mínimo $K_4$ sin aperturas internas, se puede insertar la arista opuesta
entre las incidencias del corte en la lista expuesta.
Para dos vértices basta una arista abierta con el orden opuesto al del corte.

**Uniones y Pasch.** Cada arista interior nueva es lado superior de una pieza central.
Los cortes adicionales de contacto se hacen en el borde previo de la esquina.
Al trasladar las caras interiores de la esquina se mantienen sus masas.
Así se aplica [Redes oblicuas](REDES_OBLICUAS.md), §1.

Las tres parejas de opuestas de $K_4$ deben recibir residuos constantes por pareja.
Si no coinciden las tres, la suma cero fuerza tres residuos distintos.
Entonces las cuatro estrellas representan una clase de paridad del cubo binario.
No pueden ser una anticadena.

Las filas del §7 tienen los desplazamientos anunciados.
En particular el segundo corte pasa de $x+z+x'$ a $x+y'+z$.
La condición $y'\ge x'$ da la ventana.
Al contraer las igualdades de [Flujos débiles](FLUJOS_DEBILES.md) se conservan las salidas.
Refinar sus grupos da las listas de borde necesarias para la unión.

## 2. Segunda vuelta

La versión revisada distingue el orden $O_2(I)$ usado hacia la raíz
del orden $O_1(I)$ que sirve para las verticales en $Y$.
La numeración indicada de los hijos hace compatibles los dos requisitos.
En la escalera torcida, los dos órdenes para $H_0$ se obtienen simultáneamente.
Para $H_1$ incluso coinciden los índices de los lados pedidos.
Revisé también las aperturas, las sustituciones y el §7.
No encontré objeciones a los enunciados corregidos.

## 3. Control independiente

El [programa](revision_escaleras_y_pasch/revision.py) usa Python 3.10 o posterior.
Se necesitan aserciones activas.
Véase el [registro](revision_escaleras_y_pasch/revision.log).

Generé los multigrafos cúbicos conexos sin lazos hasta diez vértices
con coloración propia de aristas por tres colores fijos.
Los dos primeros colores forman ciclos pares alternados, incluidos ciclos de longitud dos.
Se usan todas las particiones de la mitad del número de vértices para esos ciclos.
Se agrega cada emparejamiento perfecto posible del tercer color.

Para identificar isomorfismos que conservan los colores, se recorre desde cada raíz.
El orden de vecinos se fija por color.
Se usa la menor tabla de vecinos renumerados entre las raíces.

| Vértices | Multigrafos coloreados |
|---:|---:|
| 2 | 1 |
| 4 | 4 |
| 6 | 11 |
| 8 | 60 |
| 10 | 318 |

En cada grafo probé abrir ninguna, una o todas las aristas.
En cada conjunto de paralelas cerré a lo sumo una, abriendo también las restantes.
Descarté repeticiones de aperturas y el caso cerrado excepcional.
No se recorren todas las combinaciones de aperturas.
Se verificaron 5 810 árboles reconstruyendo los tres órdenes en cada nodo.
Se revisaron allí todas las estrellas transversales y sus comparaciones.

El programa usa coordenadas racionales del núcleo en orden lexicográfico.
Prueba los desempates dentro de las clases.
Cuando no los encuentra reconstruye las parejas de gemelos y aplica el §4.
Para los cortes se conserva la identificación de las incidencias originales en ambos cierres.
También se ensayaron por separado las dos elecciones de índices para $I$
en cada escalera de 3 a 44 parejas, dando 84 ensayos adicionales.

En Pasch se recorrieron 2 560 asignaciones con pesos entre uno y cuatro y $y'\ge x'$.
Cada fila con cortes propios aporta dos sitios.
Se comprobaron los desplazamientos y las tres proyecciones en listas refinadas.
Por inclusión y exclusión sobre las seis cajas se comparó el numerador completo con el requerido.
Los ensayos son auxiliares.
No se usan en la demostración a mano.
