# Revisión independiente de la sustitución de centros tras un cambio de eje

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

**Dictamen favorable** para [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md). Revisé el argumento, sus tres aplicaciones, el cambio de las rectas internas y las condiciones de proyección. No leí programas de los autores.

## Primera ronda. Las dos direcciones y sus signos

Cada recta mixta contiene un solo centro. Al reemplazar las rectas internas de $T$ por una sola no se repite ningún par que intervenga en una recta mixta. La lista de grupos sobre $Q$ de cada centro se conserva. En la geometría provisional, al traer un centro nuevo, **todos** los centros previos constituyen un único bloque, cualquiera que haya sido su eje de inserción. Para uno o dos centros vale la misma regla con bloque ausente o unitario.

La proyección de la base en $(z,y)$ es la que se necesita para las inserciones en $x$. En las palabras de $I$ los cortes internos del núcleo mantienen la ventana de signo positivo y el final de la palabra completa avanza por el aumento del bloque final. Ningún corte que separaba centros anteriores subsiste como obligación. El mayor prefijo propio de la lista completa pesa a lo sumo $D$. En particular, en toda la región de las franjas de $I$ se tiene $z<D$.

En la primera inserción en $y$ el bloque inicial de masa $a$ permite precisamente el rectángulo $x<a,z<D$, y a partir de $x=a$ se usa la proyección en $(x,z)$ del mismo ideal base. Es fundamental disponer de las dos proyecciones de un mismo certificado cuando hay dos listas. En cada paso posterior en $J$ los cortes del núcleo reciben un desplazamiento exterior $b_j$, de modo que sus incrementos globales quedan en $[0,b_j]$. El comienzo del bloque inicial se conserva y su final avanza $b_j$. Las reglas valen con una sola lista, incluso cuando el bloque inicial o final aún no existe en la primera fila. No se necesita un umbral sobre el último peso de cada lista.

## Segunda ronda. La sección exacta y la serie

En una losa de $I$ anterior a las inserciones de $J$, la condición $z=D-1$ solo permite el rectángulo de prefijo $D$ en $(z,y)$. Si es un corte extremo no aporta nada. Así la altura inicial en esa franja es $\sum_{h<i}a_h$. Las losas de $J$ la desplazan en $b$ y rellenan por debajo toda la altura $b$ cuando $x<a$. En efecto, para $J$ la condición $z=D-1$ exige el corte del final del bloque inicial, de masa $a+\sum_{h<j}b_h$. Si esa masa es cero tampoco hay contribución. El ideal original de $Q$ no alcanza la sección porque sus grados son a lo sumo $D-3$ y sus traslados solo cambian $x,y$.

Recalculé los dos órdenes a partir de esas franjas. Los intervalos en $x$ de las inserciones de $I$ aparecen en orden inverso, con alturas respectivas $b+\sum_{h<i}a_h$. En $x\ge a$ las franjas de $J$ están ordenadas por $y$ en orden inverso, por lo que sus cortes en la lectura por $x$ siguen el orden directo. Se obtiene exactamente $E(a_r,\ldots,a_1,b_1,\ldots,b_s)$. Esto incluye listas de una sola letra y el caso en que falta alguna lista.

Al añadir el ideal de $T$ trasladado en $z$ por $D$, la única condición de divisibilidad nueva se verifica al bajar desde $z=D$ a la sección calculada. Todos los posibles maximales tienen grado $D+A-3$. Los soportes que tocan $Q$ y al menos dos puntos distintos de $T$ generan necesariamente en ambas geometrías. Si tocan $Q$ y a lo sumo un punto de $T$, su rango se conserva. Los únicos soportes generadores agregados viven en $T$, y omitir todas las copias de la base desplaza su serie exactamente por $D$. Las rectas largas internas a $T$ no exigen ninguna otra corrección.

## Tercera ronda. Aplicaciones y umbrales

En Dos grupos de ciclos, el primer grupo se refleja y da los aumentos positivos. El segundo mantiene los negativos. Su construcción de extremos entrega las dos proyecciones de un mismo ideal uniforme. En Cuatro sin componentes el argumento para cada dupla da esos mismos signos. Cuando ambas duplas son perfectas las diferencias de pesos de sus partes están acotadas por la amplitud, incluso si es cero. Los cambios en las rectas de $T$ no tocan los emparejamientos que determinan esas listas.

En Exteriores, el orden no creciente de la cantidad de mixtas permite el signo positivo siempre, y el no decreciente permite el negativo. Las filas en empate admiten ambos signos porque los estados coinciden y solo cambian las aperturas de puras. La entrada prevista desde las filas de $B$ se orienta en los ejes de la única lista utilizada. El centro excepcional puede ser último en el orden correspondiente si su cantidad es extrema. Los pesos arbitrarios de los centros considerados internamente siguen sujetos a los umbrales de la aplicación exterior.

Para el ideal de $T$ revisé también la cota de grado. Si la tercera coordenada en los maximales es al menos $K-1$, entonces $x+y\le A-K-2$ en toda la proyección. El primer corte que supera $x$ mide a lo sumo $x+K$, queda estrictamente antes del final y deja altura suficiente para $y$. Una última inserción de espesor $K$ garantiza la cota incluso cuando el ideal anterior es vacío. Esto justifica las referencias a Tres pesos, a la dilatación monocroma y a Giro con rectas largas. Para cuatro centros de rango tres, si el borrado del máximo sigue teniendo rango tres, los otros tres puntos son independientes y su caja admite cualquier permutación de ejes. Un corte entre dos rayos distintos cubre las dos anchuras elegidas en esos rayos. En rango inferior del borrado basta la losa. En rango inferior de $T$ no hay pieza que trasladar.

## Cuarta ronda. Comprobaciones numéricas auxiliares

Verifiqué por construcción explícita de los rectángulos las inclusiones entre listas de masa $D=2,\ldots,6$. Tomé todas las composiciones de $D$ como núcleos, los dos signos, pesos entrantes de 1 a 4 y bloques previos de masa 0 a 5. Las 56 448 comparaciones que satisfacían las ventanas locales dieron la inclusión tras añadir o agrandar el bloque de centros.

Para la sección, recorrí independientemente las dos listas de longitudes de 0 a 3 con pesos de 1 a 3, para las mismas cinco masas de base y con distintas palabras locales. En 8 000 casos, incluyendo la sección vacía, la unión calculada por traslados de losas coincidió con la escalera afirmada. Estos controles respaldan las identidades locales. La demostración general de la sección es la de la segunda ronda.
