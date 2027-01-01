# Revisión de Bosques de centros con pesos libres por postorden

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Postorden en bosques](POSTORDEN_BOSQUES.md) a mano, sin leer programas del autor.

## Primera ronda. Hipótesis y recorrido

Señalé la posible ambigüedad de llamar uniforme a la restricción a los centros, pues en sentido literal un conjunto colineal de tres o más puntos también podría ser uniforme de rango dos. La versión corregida dice explícitamente que ninguna recta contiene tres centros. Con esa precisión y la condición sobre las ternas mixtas, todas las parejas que hay que cerrar en una fila proceden de aristas con centros anteriores. No se necesitan parejas de dos letras de la base. Si dos aristas incidentes tuviesen la misma marca, la recta determinada por el centro y ese punto de la base tendría al menos cuatro puntos y tocaría ambos conjuntos.

Para todo vértice que no es hoja, sus vecinos ya emitidos en el postorden son exactamente sus hijos directos. El último centro emitido antes de él es el último de esos hijos, aunque el peso máximo de todo su subárbol esté en otro punto. Para un hijo que no es el último, la fila que recibe por primera vez su letra pertenece a una hoja del subárbol del hermano siguiente. Allí no se cierra nada y cabe insertar esa letra en un hueco cualquiera. Al cambiar de componente la primera fila también es una hoja, incluso si es una componente de un solo centro. Así la preparación de las letras no exige comparar sus pesos con los de las marcas.

## Segunda ronda. Huecos y operaciones simultáneas

Fijé el orden de la base y consideré el estado después de abrir los pagos de la fila anterior. Es legítimo abrirlos para la comparación porque cada corte antiguo efectivo sigue presente. El hijo no final de marca anterior a la marca distinguida se asignó al hueco posterior a su propia marca. Existe ese hueco aun si las dos marcas son consecutivas. A la derecha ocurre lo correspondiente con el hueco anterior. Dos obligaciones pendientes de progenitores distintos pueden compartir hueco o marca. Ninguna operación de un paso cruza una letra de centro ya existente sobre una letra de base. Por ello la pertenencia al hueco se conserva al reabrir los pagos del paso, aun cuando la letra quede en medio de una lista de otros centros.

En un cierre de la izquierda el traslado local $q\,I\,x\longmapsto[q\,x]\,I$ sirve cada corte entre el final de $q$ y el inicio de $x$ con incremento $w(x)$. En la derecha $x\,I\,q\longmapsto I\,[x\,q]$ sirve los cortes interiores con incremento local $-w(x)$. El tramo total en ambos casos conserva masa y ambos bordes. Cada tramo solo usa su propia marca y una porción del hueco hacia la marca distinguida. Los tramos de un mismo lado son disjuntos y las familias de ambos lados quedan separadas por esa marca. Tampoco se solapan cuando un tramo acaba justo en su frontera con el siguiente.

La nueva letra $v$ se agrega en el bloque de la marca distinguida. Su peso $W$ desplaza toda la parte derecha. Así los incrementos finales son $0,w(x),W-w(x),W$, todos en la ventana cerrada por la elección de $v$ como hijo directo de peso máximo. Los dos extremos del bloque distinguido reciben los cortes antiguos anterior y posterior a su marca. Verifiqué también los casos de un único hijo, huecos vacíos, todos los hermanos del mismo lado y empate de pesos. No se usó cota para los centros interpuestos.

## Tercera ronda. Entrada y serie

En [Reducción de pesos, §5](REDUCCION_PESOS.md), para la lista fijada de la base con sumas parciales $s_i$ y masa total $D$, cada caja de anchuras $s_i,s_j-s_i,D-s_j$ con $i<j$ tiene su primera y tercera proyección bajo la esquina de anchuras $s_i,D-s_i$. La primera fila de centros admite exactamente esa lista sin agrupaciones. En rango inferior sirve el ideal vacío, incluida una base colineal si se usa la variante final. Con un solo punto de base el bosque solo puede tener grados a lo sumo uno, por la exigencia de marcas distintas, y no hace falta un hueco para un hijo no final.

En cada fila posterior los cierres se corresponden biyectivamente con las aristas hacia los hijos. Cada terna mixta aparece en una sola fila y los demás puntos anteriores son individuales. Las masas son las de las contracciones reales y la inclusión de proyecciones da el pegado por losas con grado final común. La variante para una base provista de certificado y proyección solo utiliza ese orden de la base, que es precisamente lo que requiere el recorrido.

**Dictamen favorable** tras la precisión sobre los centros. No encontré otras objeciones.
