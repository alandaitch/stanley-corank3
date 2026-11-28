# La Conjetura C falla con un orden de borrado prescrito

La Conjetura C de RESULTADO.md, sección 8, permitía tres ejes y fijaba el orden.
Esa afirmación es falsa.

**Espacio.** Tomemos puntos exteriores $p_0,\ldots,p_6$ y siete puntos $a_0,\ldots,a_6$ sobre una recta.
Las otras siete rectas largas son $\{a_i,p_i,p_{i+1},p_{i+3}\}$, con índices módulo siete.
Los pares restantes determinan rectas ordinarias.
En las siete ternas exteriores, cada diferencia no nula aparece una sola vez entre posiciones.
Por eso cada par exterior pertenece a una única terna.
Las ocho rectas declaradas se cortan en hasta un punto.
La construcción define una matroide genuina de rango tres.
Demos peso uno a los exteriores y peso $8\cdot2^i$ al punto $a_i$.
Prescribamos el borrado $p_0,p_1,\ldots,p_6$; después queda la recta de anclas.

**Condición necesaria.** Numeremos las filas desde cero según el orden anterior.
En la fila $s$ hay exactamente siete grupos, uno por ancla.
Cada exterior todavía presente comparte con $p_s$ el grupo de su recta.
Sea $D_s(P)$ la masa exterior de los grupos de un subconjunto $P$ de anclas.
Su masa total es
$$8\sum_{i\in P}2^i+D_s(P).$$
La fila $s$ usa algún eje $d_s$ para su altura.
En las otras coordenadas $e<f$, un corte de peso $l_s$ da la esquina $(W_s-l_s-1,l_s-1)$.
Aquí $W_s$ cuenta todo el peso restante tras borrar $p_s$, y $W_s-W_t=t-s$.

Consideremos dos filas $s<t$ con el mismo eje $d$.
Entre ellas, sean $n_e,n_f$ las cantidades de borrados en sus otros dos ejes.
Cada borrado intermedio desplaza el resto una unidad en su eje.
El cierre por divisores exige que la escalera posterior trasladada por $(n_e,n_f)$ quepa en la anterior.
En efecto, bajar la coordenada $d$ hasta la losa de $s$ conserva las otras coordenadas.
Por cada corte propio de $t$ debe existir uno de $s$ con
$$n_f\le l_s-l_t\le t-s-n_e.$$

Ambos cortes necesariamente usan el mismo conjunto $P$ de anclas.
Para la desigualdad inferior comparamos el corte de $s$ con el de $t$ más $n_f$.
Para la superior comparamos el de $t$ más $t-s-n_e$ con el de $s$.
Las contribuciones exteriores de ambos lados están entre cero y seis.
En efecto, $D_t\le6-t$ y $n_f\le t-s$.
Una diferencia de masas de anclas es múltiplo de ocho.
Por tanto, ambas comparaciones imponen igualdad de las masas de anclas.
Sus expansiones binarias identifican los subconjuntos.
Los cortes de una fila forman una cadena completa de subconjuntos propios.
Así, todas las filas del mismo eje comparten exactamente el orden de sus anclas.

**Enumeración.** Enumeremos patrones de ejes hasta permutar los nombres de los tres ejes.
Primero usamos el eje cero. Un nuevo eje recibe el menor nombre disponible.
Esto produce una posibilidad con un eje, 63 con dos y 301 con tres.
Para un eje y sus usos consecutivos $s,t$, un prefijo $P$ debe cumplir
$$n_f\le D_s(P)-D_t(P)\le t-s-n_e.$$
La cantidad $D_s(P)$ se obtiene contando exteriores futuros en las ternas por $p_s$.
Retengamos los subconjuntos que pasan todas estas pruebas para ese eje.
Existe una permutación admisible sólo si podemos agregar anclas sucesivas usando prefijos retenidos.
Una búsqueda por cardinalidad examina todas las cadenas posibles, comenzando en el conjunto vacío.
Alcanza con verificar las seis primeras incorporaciones, pues el último elemento queda determinado.

| Ejes usados | Patrones | Algún eje carece incluso de extremos compatibles | Pasa extremos pero falta una cadena |
|---|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 63 | 55 | 8 |
| 3 | 301 | 214 | 87 |

Ningún patrón cumple esta condición necesaria. Por tanto, el orden prescrito impide cualquier pila tridireccional. □

**Controles.** [El verificador en Python estándar](prefijos_c.py) permiten reproducir la tabla.
[El registro entero](prefijos_c.log) da todos sus recuentos.
[Otra implementación](../geometry/rev_conjetura_c.cpp) utiliza las esquinas numéricas de todas las losas.
Obtuvo [365 respuestas negativas](../geometry/rev_conjetura_c.log).
[Controles positivos](../geometry/rev_conjetura_c_controles.log) verifican la admisión de otros pesos.
El programa tres_ejes_anclas.cpp también examina las comparaciones entre ejes distintos.

**Stanley en este ejemplo.** Cambiando el orden de borrado existe una pila ordinaria.
Su ideal tiene 42 maximales y 2.407.948 monomios.
Se verificaron sus 1.021 coeficientes. [Pila y recuentos](../geometry/pila_contraejemplo_c.log)
La Conjetura A general y el caso ponderado general de Stanley permanecen abiertos.
