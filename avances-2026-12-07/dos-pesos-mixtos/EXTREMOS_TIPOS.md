# Extremos sin cota inferior en la construcción por clases grandes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Corolario.** En el [teorema de todos los tipos](TODOS_LOS_TIPOS.md) se pueden permitir a la vez los siguientes cambios, con un umbral que sigue dependiendo solo de $r$.

- La clase más liviana puede tener cualquier tamaño positivo. Se permite además que contenga rectas de cualquier longitud.
- Se puede añadir un punto de peso positivo arbitrario fuera de las $r$ clases, que se inserta al final.

Toda recta de al menos cuatro puntos debe estar íntegramente en la primera clase. Se mantienen el rango tres y el orden no decreciente de pesos de las $r$ clases. No hay exigencia de orden sobre el peso del punto adicional.

**Prueba.** Si hay un punto adicional $f$, reservamos todas las ternas que lo contienen para su propia fila. Constituyen un emparejamiento de los demás puntos porque las rectas por $f$ tienen a lo sumo tres puntos. Al calcular los perfiles anteriores ignoramos esas ternas. Para cada clase $A\ge2$ aplicamos §§2 a 5 del teorema citado. La estimación de diferencias entre perfiles solo usa el número de colores, independientemente de los tamaños inferiores. La abundancia de la reserva depende del propio tamaño de $A$.

En el cuadro de paquetes del §6 se omiten las ecuaciones de la etapa $A=1$, manteniendo el tamaño $m_1$ y sus ecuaciones en las demás etapas. Si existe $f$, incluimos una etapa más en el cuadro con una pieza por pareja o suelta de la fila reservada y las ecuaciones de color para los $r$ colores. Esto agrega un número acotado de tipos y coeficientes. Se aplica el mismo argumento de Dickson. Se requieren puestos de reserva solo para las etapas $2,\ldots,r$. La fila de $f$ se ordena en el empalme del §6, igual que la primera fila de una clase siguiente. Todos sus pesos de letras son a lo sumo $b_r$. La última ventana tiene longitud $b_r$ y no depende del peso de $f$. Todos los pasos internos de las clases grandes permanecen iguales. Si no hay $f$, se usa la salida ficticia habitual.

Para iniciar, sobre la primera clase usamos el ideal de [D′](../../continuacion-2026-11-27/informe.md) dilatado por $b_1$, o el vacío en rango menor que tres. La primera fila posterior, sea de la clase 2 o de $f$ si $r=1$, tiene solo letras de la primera clase en sueltas o parejas. Cualquier orden de esta fila recibe la proyección del ideal inicial. Es el argumento de [Arcoíris por inducción, §2](ARCOIRIS_INDUCCION.md). En efecto, para las coordenadas $(z,y)$ de la proyección,
$$
 \lfloor z/b_1\rfloor+\lfloor y/b_1\rfloor\le m_1-3 .
$$
Entre $\lfloor z/b_1\rfloor+1$ y $m_1-1-\lfloor y/b_1\rfloor$ hay al menos dos enteros consecutivos. Alguno es un corte en unidades, pues los saltos valen uno o dos. Por tanto el punto está en el rectángulo de ese corte. Si no hay fila posterior, basta el ideal inicial.

Al colocar cada nueva losa se traslada el ideal acumulado en el espesor del centro y se pone la escalera en la losa libre. La inclusión de la proyección basta para el cierre. El grado de los máximos aumenta en el espesor y los máximos nuevos tienen el mismo grado, por la prueba de [Pares saturados, §2](PARES_SATURADOS_POR_DOBLES.md). Para la serie se parte del espacio con la restricción inicial y todos los demás puntos genéricos. Contamos cada soporte generador con algún punto exterior por su último punto exterior en el orden. Al fijar ese punto genérico se debe tocar al menos dos puntos anteriores distintos. Esa condición es también suficiente y da el factor $[b]_x$ del centro por la contribución de la escalera abierta, incluso si los puntos anteriores forman una recta. Con menos de dos puntos anteriores la contribución es cero. Los soportes enteramente iniciales están contados en D′ o no generan. Así, con las parejas abiertas, la pila da la serie de ese espacio. Reconstruir cada terna exterior resta exactamente su producto de tres factores, pues ningún otro soporte generador deja de generar. Las rectas largas internas ya se contaron en el ideal de la base. Esto concluye. $\square$

[Primera revisión independiente](REVISION_TODOS.md). [Segunda lectura del corolario](REVISION_TODOS_C.md). Se precisó la cuenta por último punto exterior para incluir las restricciones iniciales de rango bajo.

[Dos primeras](DOS_PRIMERAS.md) elimina además la cota de tamaño de la segunda clase con un empalme distinto.
