# Revisión de las parejas en las fronteras de grupos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [FRONTERAS_GRUPOS](FRONTERAS_GRUPOS.md). El criterio admite pesos arbitrarios. Requiere encontrar los grupos y satisfacer los pedidos de los extremos.

## 1. Compatibilidad en un piso

Los pedidos heredados de un piso son de primera o última letra. Las parejas actuales entre grupos requieren esas mismas posiciones y que no haya letras intermedias. Las pesadas internas ocupan dos posiciones en un extremo. Si cualquier otra pareja interna ya tiene un miembro exigido en un extremo, su único vecino interior es forzoso. Si ambos extremos están prescritos para los dos miembros de la misma pareja, la verificación de posiciones solo los acepta si son vecinos.

Los conjuntos de posiciones fijadas son un prefijo y un sufijo, posiblemente vacíos o superpuestos. Los conflictos de letra y de posición detectan toda incompatibilidad en la superposición. Cada pareja que toca una posición ya fijada tiene sus dos miembros colocados. Las demás se ubican en el único intervalo restante. Esto vale también para grupos vacíos o con una sola letra. Los pedidos se refieren a grupos fijos y a supervivencias de letras, de modo que no queda una elección de orden oculta entre dos pisos.

## 2. Cobertura

Sea $s$ el inicio de una pareja de pesos $a_x,a_y$. El ancho de ventana $b$ es el máximo peso individual. Un corte no cubierto tendría que pertenecer a $(s,s+a_x+a_y-b)$. Las coordenadas son enteras, de modo que basta estudiar $a_x+a_y\ge b+2$.

Si se mantiene la letra izquierda y el pivote no está antes de la masa que la ubica, su intervalo empieza en $s$. Alcanza hasta $s+a_x\ge s+a_x+a_y-b$. Cuando se mantiene la derecha por pérdida de $b$ a su izquierda, empieza en $s+a_x-b\le s$ y termina en el extremo derecho de la prohibición. Las reglas de las parejas entre grupos dan esas dos identidades por la masa del prefijo de grupos. Para las parejas internas se usa el inicio del grupo o su extremo final. Si el pivote está dentro, el inicio permanece y el final disminuye en $b$, lo que justifica las dos opciones. Una nueva fusión de la letra conservada no introduce cortes en su interior.

Para un corte nuevo propio, la ventana queda estrictamente entre el inicio y el final del piso anterior. El test da un corte propio. La serie y la pureza siguen así de la pila de contracciones reales empleada en [GIRO_CICLOS](GIRO_CICLOS.md).

## 3. Familias y alcance

En una componente estrella se activa a lo sumo una pareja por piso. Si el pivote siguiente es otra hoja de la misma estrella, su arista ya apareció. No podría aparecer en el mismo piso ni después de su borrado. Se puede usar el lado que se le asignó. En todos los casos salvo el borrado del centro basta conservar el centro. Si este desaparece, en esa estrella ya no hay otra pareja que pueda desplazar a la hoja conservada.

En la familia de §4.3 las ternas tienen intersección de a lo sumo un punto. Las aristas sobre centros y hojas forman una cadena de centros enlazados mediante las letras $v_j$, con una hoja $u_j$ en cada centro. Las masas de las parejas son $18$ y los anchos son $10,10,9$ en las tres transiciones iniciales. En los dos primeros pasos los pivotes están a la derecha de todos esos grupos. Se conservan los centros de las parejas y las hojas pueden intercambiar el primer lugar. Tras el tercer piso no se exigen más adyacencias. Se puede conservar el orden sin el pivote borrado.

El ejemplo final sí obliga a dos letras distintas a ocupar el mismo extremo en el segundo piso de esa asignación. La obstrucción depende de los grupos elegidos. El criterio no prueba la existencia de una asignación para todos los sistemas de ternas. No usé enumeración.
