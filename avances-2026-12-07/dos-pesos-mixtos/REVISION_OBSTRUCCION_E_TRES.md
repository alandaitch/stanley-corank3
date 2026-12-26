# Revisión independiente de la inserción tropical sin crecimiento

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Inserción tropical sin crecimiento en el grado anterior](OBSTRUCCION_E_TRES.md).
Preparé el [programa propio](revision_obstruccion_e_tres/control.py) y su
[registro](revision_obstruccion_e_tres/control.log) antes de leer el programa del autor.
Comuniqué al autor el ejemplo de dos rectas de cuatro puntos.
El autor comprobó ese ejemplo con su propio programa.

## 1. Primera lectura

**Diferencia.**
Al restar las series en el grado anterior, una recta que se prolonga conserva el grado prohibido, pues gana la misma unidad de masa que el total.
Una recta de masa $w$ que no se prolonga aporta $w-2$ a la diferencia.
Una recta nueva sobre un punto aislado de peso $a$ resta $\binom{a-1}{2}$ y el aumento de incidencia devuelve $\binom{a-2}{2}$, con la convención de cero para índice superior menor que dos.
Al combinar esta contribución con la de los puntos se obtiene
$$
 \sum_{L\ \mathrm{no\ prolongada}}(w(L)-2)
 -\sum_p(d_p-1+\delta_p)(a_p-2)_+ .
$$
En efecto, cada rayo individual aporta una recta nueva y eleva en uno la incidencia del punto.
Al separar la parte unitaria de los pesos se obtiene (1).
La positividad de $d_p-1$ sigue del rango.
Con igualdad, las contribuciones de puntos y de rectas ordinarias no llegan a ningún grado hasta $d$.
Esto da la igualdad de todas esas capas.

**Conos.**
Para dos conos de diferentes colores que se cortan, las desigualdades en las dos coordenadas respectivas se deducen del grado común.
Por ejemplo, todo elemento del cono de color $i$ tiene coordenada $i$ al menos la de su centro.
La tercera coordenada decide cuál centro pertenece al cono ajeno.
Esto justifica reservar para el color $z$ la unión de los conos obligados.
Un cono admisible de los otros colores con centro fuera de la reserva no la puede tocar.
De lo contrario daría ese mismo color admisible a un centro obligado.

En una fila de altura fija las caras que admiten $x$ forman un tramo final en la fila completa y las que admiten $y$ un tramo inicial.
Estas capacidades no bajan al pasar a la fila inmediatamente inferior, pues trasladar una unidad de $z$ al color elegido achica su cono.
Si queda un hueco en la fila, los tramos son disjuntos.
Si no lo hay, se eligen longitudes que sumen la longitud actual y que conserven los mínimos anteriores.
El intervalo de elecciones es no vacío porque los mínimos caben en sus capacidades y su suma es a lo sumo la longitud actual.
Las dos direcciones de movimiento en cada cono conservan el color.

**Paso y cuenta.**
Bajo la igualdad, los divisores de grado $d$ de todas las caras nuevas están en $T$.
Esto vale también para imágenes y fuerza la clausura por conos al propagar la monotonía.
Con firma de conos completos, todos los elementos de $B$ no usados como imágenes satisfacen la regla de la recta.
Una infracción forzaría que un predecesor del agregado tuviese el color que lo envía precisamente a dicho agregado.
El tamaño requerido es $|T|+m-1$ por inserción.
El recuento geométrico del complemento de $B$ usa inclusión y exclusión hasta tres, pues un punto tiene a lo sumo tres predecesores.
Restando $2V-U$, la contribución de cada rayo es uno para masa al menos dos y cero para masa uno.
Esto da el límite por la característica de Euler.

**Existencia con elección del estado anterior.**
En la construcción del §5, dos monomios prohibidos distintos tienen mínimo común múltiplo de grado al menos $n$.
Hasta el grado $d$ se descuentan exactamente las rectas largas que se prolongan.
La coordenada libre garantiza la pureza del truncamiento.
Trasladar en ella y agregar la escalera da una firma constante admisible.

## 2. Control propio

Generé directamente los vectores por los complementos de conjuntos generadores, tanto en cada etapa anterior como después de prolongar las rectas.
Reconstruí los ideales por cierre de las cajas.
Verifiqué las dos listas del §6, además de otro orden de los nueve puntos.
En los recorridos del texto comprobé que todo agregado con coordenada positiva en el eje usado tiene la forma indicada y que su único posible predecesor infractor es un hueco.
Probé la regla de la recta contra todas las caras previas.

Para una cara y una dirección ensayé todos los desplazamientos que la monotonía obligaría a realizar en su cono dentro del estado.
Descarté la elección si el conjunto de divisores de alguna imagen incorporaba un punto nuevo en el grado anterior.
En el caso de tres ternas se excluyeron las tres direcciones en cada una de las 25 caras.
Con dos rectas de cuatro puntos solo la cara $(1,0,4)$ perdió todas las opciones.

Por separado recorrí cada subconjunto no vacío del nivel de grado $d$ para $0\le d\le3$.
Comparé la condición individual con la búsqueda recursiva de una coloración por conos completos.
Verifiqué también la cuenta de las ausencias de los niveles contiguos mediante la malla triangular.
Los 1, 7, 63 y 1023 estados tuvieron respectivamente 1, 7, 47 y 335 casos coloreables.

## 3. Segunda lectura

Revisé el [programa del autor](control_obstruccion_e_tres.py) y su [registro](obstruccion_e_tres.log).
Su recorrido incluye el conjunto vacío y llega hasta grado cuatro.
En los grados comunes la diferencia de una unidad en ambas cuentas corresponde al vacío.
Su construcción asigna los colores mediante los intervalos de las filas y comprueba después todos los conos y los agregados posibles.
En los dos ejemplos la cantidad de elementos de $B$ alcanza con igualdad el objetivo de grado máximo.
La falta de firma proviene de la condición individual.

Reproduje los dos registros sin diferencias.
Conforme como resultado candidato a mano, sin observaciones pendientes.
Se excluyen estados concretos para pasos concretos.
