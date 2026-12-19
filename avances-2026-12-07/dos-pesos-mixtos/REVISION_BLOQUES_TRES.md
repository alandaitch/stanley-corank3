# Revisión independiente de tres parejas por piso

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [BLOQUES_TRES](BLOQUES_TRES.md). Revisé a mano la partición de posiciones, todas las transiciones y el presupuesto con bloques de uno y dos lugares.

## 1. Partición

En un tramo maximal de tres parejas, el último piso deja $m_*\ge6$ marcas. Las posiciones $m_*-1,m_*$ no tocan las cuatro primeras. Dos tramos distintos tienen índices finales separados por al menos dos, porque hay un piso de menor cantidad entre ellos. Como el número de marcas baja exactamente de a una, los bloques finales prescritos son disjuntos. Se puede formar una partición fija completando los huecos con lugares simples. Tomar el prefijo correspondiente a cada piso solo puede truncar el último bloque.

La llegada a cero usa la lista de letras antes de agrupar y suprime una sola. En cada antigua pareja, la primera posición nueva del mismo bloque recibe uno de los dos miembros. Si la borrada precedía a esa pareja, el cambio de prefijo es $b-u$, donde $u$ era su primer miembro. El segundo miembro cubre la ventana. La cuenta vale con cualquier cantidad de bloques de un solo lugar antes de la pareja.

## 2. Descensos y concatenación

De tres a dos, al menos una de las seis marcas queda individual. Se puede poner su pareja última y usar la marca sobreviviente como única individual del bloque truncado. De tres a una quedan por lo menos tres individuales de esas seis. Pertenecen a por lo menos dos parejas distintas. Se elige una pareja en cada extremo. Incluso con seis posiciones iniciales, al borrar una quedan cinco y el bloque de posiciones tres y cuatro no toca la última. La apertura al final usa el cambio de prefijo $x-(h_j-b)$, no negativo si $x$ es un miembro de la pareja previa.

El paso de dos a una requiere al menos cinco marcas previas. Con cuatro, el compañero de la borrada no puede volver a usarla en otra terna y los otros dos ya compartían pareja. También se cumple la regla para una pareja que deja de caber en las posiciones tres y cuatro, pues al menos un miembro de esa pareja queda individual al final. Todo paso de entrada deja libre el orden de las parejas para decidir el de salida. En los pasos de tres a tres el bloque final prescrito es el mismo.

## 3. Espacio y ventanas

Cada inicio retrocede menos de dos por paso y hay menos de $r$ pasos. El primer inicio queda no negativo. Cada separación queda por encima de $e_j(M+2)$ porque el inicio anterior también se desplaza a la izquierda o se mantiene. Los bloques efectivos miden a lo sumo $M+1$ si son simples y menos de $2M+3$ si son dobles. La congruencia de los inicios da huecos enteros.

Si se usaron $q$ posiciones antes del último bloque, el redondeo y la preparación de retrocesos cuestan juntos a lo sumo $(1+2r)q$. Descontar $qB$ deja la cota $2r+q(D+3+2r)$. Al sumar $D+3$ por el bloque final y usar $q\le r-2$ se obtiene $(r-1)(D+3+2r)$. La hipótesis de $n$ deja un margen de al menos $D+1$ respecto de $n-T$. La preparación de BM da al menos $r$ unidades sueltas para a lo sumo $r-1$ huecos y la cuenta de parejas ordinarias alcanza por $n\ge22$.

En cada posición de pareja fusionada anterior el retroceso es el residuo de (1). En una posición de individuales el retroceso incluye una unidad adicional. Esto asegura que el comienzo de la segunda individual, si sigue teniendo dos posiciones abiertas, retrocede entre cero y tres. Si se fusiona el nuevo bloque, llega al menos a $2B-2\ge M+3$ desde el comienzo anterior y cubre la prohibición de la segunda. Al perder la última posición, la congruencia terminal vale también si desaparece un bloque simple entero. La última marca deja todas las partes ordinarias en la retícula de paso uno.

La prueba mantiene las hipótesis de masas y de tres puntos por recta. Las aperturas extremas por sí solas no justifican tres aperturas simultáneas.
