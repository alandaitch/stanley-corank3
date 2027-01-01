# Revisión de la construcción hacia atrás por componentes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [COMPONENTES_HACIA_ATRAS](COMPONENTES_HACIA_ATRAS.md), incluido el corolario para componentes que se separan en tres.

## 1. Una sola pareja

Las componentes de $G_{i+1}$ refinan las de $G_i$ después de borrar $q$. El orden fijado para las componentes y las hijas asegura que el segmento de una madre contiene exactamente las letras de sus hijas, salvo la posible pérdida de $q$. Si $q$ es exterior a la componente, desde el extremo indicado las coordenadas anteriores a ella permanecen fijas. Si está dentro, sirve desde la izquierda. Una distancia de testigo $e$ desde la derecha equivale a $b-e$ desde la izquierda porque el peso total disminuye en $b$.

Con una única pareja actual $xy$ pesada, el prefijo copiado de la lista nueva al llegar al primero de sus miembros no puede contener a ninguno de los dos ni al pivote que desapareció. Todas sus letras eran individuales en la componente actual. Estas dos propiedades usan que la pareja sea la única, contando también las ligeras. La expansión de una pareja de llegada para leer las letras solo añade cortes y no perjudica la verificación. Por $a_y\le b$ la prohibición queda en el interior del intervalo de $x$. La prueba sigue valiendo si $y=q$ o si ambos miembros pertenecen a nuevas parejas pesadas de hijas distintas.

Cuando no hay parejas pesadas basta la integralidad. La construcción no asigna a una fila ya hecha ningún orden interior nuevo por exigencia de una madre anterior. De esta manera se concatenan las ventanas. La serie y la pureza siguen de la pila real como en [COMPONENTES_FUTURAS](COMPONENTES_FUTURAS.md).

## 2. Dos parejas y tres hijas

En los pasos de centro a centro se conservan todas las letras exteriores y las masas de sus componentes. Los centros todavía presentes son individuales al final. El desplazamiento de un segmento de hermanas al cambiar su orden es el mismo en las dos filas de cada transición ya hecha entre centros. Conserva por tanto las ventanas interiores de esos segmentos. La entrada desde la madre se decide después de reordenarlos.

En el último piso de centro solo quedan parejas de su propio color como aristas futuras. Cada componente contiene a lo sumo una de ellas. Desde el orden de ese piso se puede volver a formar toda la cola borrando exteriores en orden de pesos y manteniendo el orden relativo de quienes sobreviven. Solo se abren parejas en la primera transición. Si se reordenaron componentes que afectan al piso del último centro, se usa ese nuevo orden para rehacer la cola.

En la hija central, las dos letras de enlace son distintas por ser un emparejamiento. Se leen en el orden interno elegido, incluso si la parte que las contiene es común. Al poner las hijas extremas en el orden indicado, las dos parejas quedan separadas en la lista expandida. Al llegar al primer miembro de la segunda pareja ya se recorrieron ambos miembros de la primera. El hecho de que se reunieran antes no cambia la masa de ese prefijo. Cada prohibición queda contenida en el intervalo de su primer miembro. En un árbol, quitar dos aristas deja tres componentes y el cociente al contraerlas es un camino. Esto justifica la aplicación a bosques.

## 3. Límite

En la lista de pesos $9,10,9,10$ los cortes $9$ y $19$ obligan a descartar respectivamente los órdenes anteriores $20,18,10$ y $18,20,10$. En la lista $9,9,10,10$ los cortes $9,18,28$ alcanzan $18,18,38$. El ejemplo requiere fijar el pivote a la derecha. No descarta otros órdenes.

La revisión no supone una condición de peso común en los exteriores. Tampoco extiende el argumento de dos parejas a componentes generales. No usé enumeración.
