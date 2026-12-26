# Revisión de Árboles ternarios, identidad de incidencia y cajas

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí [Árboles ternarios](SECCION_ARBOL.md).
La identidad de incidencia y la integridad abstracta se prueban sin exigir las desigualdades.
La realización estricta del árbol emplea lados auxiliares que pueden diferir de los prescritos.
El §1 señala esa distinción.

### Cajas y órdenes

En una caja, los exponentes de vecinos superiores del origen corresponden a los hijos.
Cada hijo interno cancela el término de su origen.
Los restantes términos dan las hojas, los lados y los sitios como afirma (2).

Un origen ausente garantiza disjunción cuando el prefijo anterior es un ideal.
El vecino inferior maximal de cada cara determina el testigo de (3).
Recíprocamente, ese testigo cubre toda la cara desplazada hacia abajo.
Los límites de (4) conservan los sitios que justifican (3) por los ancestros.
Para un hijo interno hace falta además una desigualdad estricta en su eje.
Se obtiene de la positividad de su lado y del límite restante.
Así el origen de ese hijo sigue siendo ausente mínimo al agregar su padre.

Con límites estrictos hay un abierto de parámetros.
Las coincidencias de coordenadas viven en hiperplanos propios.
Un sitio puede variar independientemente del otro.
Puede elegirse una realización racional y dilatarse.
Comparando las cantidades de términos por signo, no quedan cancelaciones multigraduadas.
De allí se identifican las matrices por acuerdo en un abierto.

### Etiquetas y rigidez

Por cada centro, el árbol binario introduce una bifurcación menos que sus grupos.
Toda bifurcación posterior a la primera cancela su hoja sin el centro.
La expansión de las rectas correspondientes da exactamente (6).
El balance formal, previo a cualquier sustitución de pesos, distingue coincidencias accidentales de masas.

Propuse al autor precisar la rigidez del emparejamiento natural.
Basta considerar una variación que anula las entradas libres.
Por isometría, las salidas libres también se anulan.
Así todos los lados de centro son cero.
En la primera capa, las hojas correspondientes a rectas por el centro quedan fijas.
Esto determina los lados de los grupos terminales.
Al unir dos ramas conocidas, la pareja con la hoja auxiliar determina su lado.
Al llegar a la raíz quedan fijadas todas las ramas.
También las masas de las rectas de la restricción quedan fijadas.
En efecto, siguen libres o se emparejaron con un grupo de la capa procesada.
Esto itera hasta la restricción de rango dos y anula toda la variación.

### Ejemplos y pilas

La raíz rotada y sus dos hijos satisfacen los límites estrictos indicados.
Los tres espesores señalados son positivos y menores que cualquier peso.
Para el uniforme unitario con siete puntos o más se requieren todas las ternas positivas.
Toda raíz admite entonces otra terna que la supera en dos ejes.
Los límites recursivos lo impiden porque $b_j+L_j$ no aumenta al pasar a un hijo.

El criterio de prefijos es más flexible.
Cada subdivisión binaria de una fila agrega escalones dentro de su segmento.
Procesar una fila completa antes de avanzar garantiza el apoyo de las ventanas.
No se requieren límites recursivos para ese recorrido.

## Segunda vuelta

Leí la mejora de rigidez en el §5 y comprobé el §8 actualizado.
No encontré objeciones pendientes.
Escribí el [control independiente](revision_seccion_arbol/control.py) antes de consultar el programa correspondiente.
Para la mejora también añadí mi comprobación antes de ver su implementación.
Este [registro](revision_seccion_arbol/control.log) usa Python 3.12 con aserciones activas.

~~~sh
python3 -B revision_seccion_arbol/control.py
~~~

Generé las formas ternarias expandiendo una hoja por vez.
Elegí los lados racionales perturbando proporciones de los límites.
Para cada árbol comparé todo el numerador multigraduado mediante inclusión y exclusión de cajas.
Resultaron $1,3,12,55,273$ formas de uno a cinco nodos internos.

Reconstruí las etiquetas por fusiones binarias desde las hojas.
Conté cada hijo y desconté los nodos internos para calcular el balance.
Ordené las variables por centro procesado y luego por tamaño de rama.
Fijé los lados de centros y comprobé un sistema triangular para los de ramas.
Cada fila determina una variable con coeficiente uno.
Solo usa lados de centros anteriores o ramas menores de la misma capa.
Así se verifica el rango exigido para la rigidez.
Con cinco puntos obtuve 12 555 árboles etiquetados y 37 350 parejas.

Verifiqué por monomios los prefijos de las cajas rotadas y los uniformes hasta doce puntos.
En los uniformes elegí cortes centrales recursivos.
Comprobé también la obstrucción de toda raíz de siete a doce puntos.
Finalmente leí el programa del autor y reproduje su registro sin diferencias.
