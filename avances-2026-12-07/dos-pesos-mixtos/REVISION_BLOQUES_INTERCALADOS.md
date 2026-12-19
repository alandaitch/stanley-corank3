# Revisión independiente de las parejas intercaladas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [BLOQUES_INTERCALADOS](BLOQUES_INTERCALADOS.md). Revisé a mano ambas familias y la modificación del argumento de [BLOQUES_MOVILES](BLOQUES_MOVILES.md), abreviada BM.

## 1. Posiciones

El posible bloque de una sola marca sigue siendo el último. Así se conservan las cuentas de masa y de huecos de BM. Una pareja fusionada en la posición $j$ deja en la fila nueva al menos $2j-1$ marcas, pues había al menos $2j$ antes del borrado. Su retroceso es exactamente el residuo. Para dos individuales se suma uno y se mantiene el control de ambos comienzos. Si desaparece una posición individual es la última marcada. El argumento por congruencia terminal sigue valiendo. No se usaba otra propiedad del orden de los tipos de bloque.

Al llegar a una fila sin parejas, si la marca borrada estaba en la propia pareja, su compañero queda en la posición $2j-1$ y basta el residuo nulo. Si se borró una anterior, el prefijo pierde $b$ y gana $u$, luego $p_j-q_j=b-u\ge0$. El residuo no supera ese valor. Para una apertura en el extremo final la diferencia es $b+x-h_j$ y el mismo argumento da la desigualdad.

## 2. Hasta dos parejas

Una pareja en la segunda posición necesita cuatro marcas como mínimo. Si la siguiente ya no cabe allí, quedan exactamente tres. Si se borró un miembro de la antigua pareja, el par formado por el pivote nuevo y el compañero ya estaba en una terna. El compañero queda individual. Si se borró una marca anterior, no se puede usar la pareja antigua entera en la nueva terna. De nuevo sobrevive un miembro como individual final.

Con dos parejas antiguas y cuatro marcas no puede quedar una pareja nueva. El compañero de la marca borrada queda excluido y los otros dos ya compartieron una terna. Así para pasar de dos a una hay por lo menos cinco marcas antes del borrado. Sobrevive como individual al menos uno de los cuatro miembros de las dos parejas. Se lo puede usar en la primera posición y hay otra individual para completar ese bloque. La pareja nueva en segunda posición cierra el paso. La entrada en una fila de dos parejas no impone su orden interno, por lo que estas reglas se concatenan.

## 3. Caminos de un descenso

Cada componente de los dos emparejamientos tiene diferencia de cantidades de aristas igual a uno, cero o menos uno. De la suma $k-l>0$ se deduce que existen por lo menos $k-l$ caminos de diferencia uno. Sus dos extremos no intervienen en parejas nuevas. La marca borrada solo puede aparecer en un extremo. De hecho, si pertenecía a una pareja, su compañero tampoco tiene pareja nueva por disjunción de pares.

En un camino elegido sin pérdida de marca, el primer bloque nuevo usa los extremos y su primera individual pertenece a la pareja inicial anterior. Los prefijos de entrada son iguales y el conjunto de marcas consumido también. El resto del camino se cubre por parejas fusionadas enfrentadas. Si el camino de la marca perdida es el último elegido y hay una individual extra, usarla para completar el primer bloque de ese camino solo cambia los prefijos cuando ya no se necesita otra apertura.

Si falta esa individual, todos los vértices de fuera de los caminos elegidos están en parejas nuevas. La cuenta de parejas restantes es igual en ambas filas. Por tanto también quedan cubiertos por las anteriores. Ponerlas antes del camino final conserva la igualdad de prefijos a su salida. El único bloque incompleto se deja último. La individual sobreviviente cubre la apertura final por la identidad de §2. Esto incluye caminos de una sola arista.

La fila de salida de cada descenso solo lleva parejas en las primeras $k$ posiciones. La recuperación a por lo menos $k$ permite elegir de nuevo el orden de las parejas libremente. La transición a cero admite cualquier orden de entrada. Así queda justificado el inicio de cada descenso bajo la hipótesis de la segunda familia. El argumento no cubre descensos sucesivos arbitrarios.
