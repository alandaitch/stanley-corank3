# Revisión de «Once puntos por capas»

*20 de diciembre de 2026. Registro escrito por el autor (Claude, Anthropic). Ningún humano revisó este texto. No hay prueba general.*

Nota revisada: [ONCE_PUNTOS_POR_CAPAS.md](ONCE_PUNTOS_POR_CAPAS.md). El revisor es otra instancia de IA (un agente Claude Opus). Trabajó en una carpeta propia. No leyó los programas del autor ni otros controles del repositorio. Usó dos programas del autor como cajas negras: uno responde si un sistema de 11 puntos está en la lista de malos; el otro escribe en texto la lista de malos mínimos.

## Primera ronda: el cómputo

**Encargo.** El autor le dio las definiciones y seis afirmaciones: la cantidad de sistemas, la tabla del §3, la cima llena y el grado mínimo, el contraejemplo $S_1$ con la cifra 59 762, la quita de puntos de grado 0 y 1, y el sistema $S_3$ del §6. Le pidió verificar primero el contraejemplo, comparar la lista con una búsqueda directa en muestras elegidas para romperla, y repetir las cuentas exactas baratas.

**Programa del revisor.** Una búsqueda directa propia. Acepta cualquier orden. Arma cada palabra, permuta todos los bloques y aplica la definición prefijo por prefijo. No usa $S^{f\uparrow}$: pone el punto $f$ al final sin cambiar rótulos. La calibró así:

- Todos los sistemas de 7 y de 8 puntos: 6 y 15 malos, los de la tabla.
- Las 1674 líneas de la lista de 9 puntos: todas malas mínimas y distintas.
- 1110 sistemas de 10 puntos del revisor de [Diez puntos por capas](REVISION_DIEZ_PUNTOS_POR_CAPAS.md): coinciden con su método de bloques.

**Confirmado de forma exhaustiva.**

- *El contraejemplo.* $S_1$ es malo y su prefijo de 10 puntos es bueno. Hay pila con los últimos puntos 0 a 8. No hay pila con el último punto 9. La Conjetura M falla.
- *$S_3$.* Es malo mínimo. Sin la terna `017` es bueno.
- *Sistemas malos con prefijo malo.* Desde las listas de 7 y de 9 puntos, extendiendo: 64 678 con 10 puntos y 8 688 088 con 11 puntos. Con 11 puntos, 3 084 420 tienen primer prefijo malo de 7 puntos y 5 603 668 de 9 puntos. Supone que no hay sistemas malos mínimos de 8 ni de 10 puntos: es la Proposición C10.
- *Sobre toda la lista de malos mínimos del autor.* Tiene 21 687 827 sistemas válidos y distintos. Todos tienen la cima llena. El grado mínimo es 2, 3 o 4 en 9 292 189, 11 997 168 y 398 470. Esto prueba la cima llena y el grado mínimo solo si la lista es correcta y completa.
- *Puntos de grado 0 y 1.* Recorrió los 8 688 088 sistemas: 95 464 pares con grado 0 y 1 323 960 con grado 1. Quitar el punto nunca arregla.

**Confirmado por muestra.**

- *Lista contra búsqueda directa.* 47 608 sistemas de 11 puntos del revisor. Coinciden todos, en la etiqueta y en el tamaño del primer prefijo malo.

| tipo de sistema | cantidad | buenos | malos |
|---|---|---|---|
| malo mínimo sin una terna | 3000 | 2266 | 734 |
| malo mínimo sin una terna de la cima | 3000 | 3000 | 0 |
| malo mínimo con una terna más | 2755 | 487 | 2268 |
| malo mínimo con una terna movida | 2908 | 2260 | 648 |
| malo mínimo con dos rótulos cambiados | 3000 | 2388 | 612 |
| malo mínimo con dos rótulos vecinos cambiados | 3000 | 1359 | 1641 |
| malo mínimo con dos cambios de rótulos | 3000 | 2849 | 151 |
| con un punto de grado 0 o 1 | 3000 | 3000 | 0 |
| al azar, tres densidades | 9000 | 9000 | 0 |
| malo mínimo con otra cima llena, todas las posibles | 7996 | 4030 | 3966 |
| malo mínimo con la cima incompleta | 3003 | 3003 | 0 |
| malo de 10 puntos más ternas por el punto nuevo | 2000 | 0 | 2000 |
| lo anterior con una terna movida | 1946 | 1089 | 857 |

- La prueba más fuerte de completitud es la décima fila: 1001 sistemas malos mínimos, cada uno con todas sus cimas llenas posibles. Las 3966 malas están en la lista.
- *Muestra del autor.* 10 221 sistemas cerca de la frontera: coinciden todos.
- *Sistemas de la lista.* 3000 sistemas de la lista de malos mínimos: los 3000 son malos mínimos. En 2988 hay pila con todo último punto $f<10$. En 12 falla solo $f=9$. Son el 0,40 %. El autor da el 0,28 %. La diferencia es compatible con el azar.
- *Sistemas malos no mínimos.* 200 sistemas: los últimos puntos con pila son los de la Conjetura M.

**No hecho.**

- No contó los 2 100 400 533 176 sistemas de 11 puntos.
- No recontó los 21 687 827 sistemas malos mínimos. Su completitud tiene solo la muestra.
- No hizo la cuenta exacta de las 59 762 fallas. Con su búsqueda directa pediría unas 30 horas.

**Discrepancias.** Ninguna.

## Segunda ronda: el texto, el Lema V y más muestras

**Encargo.** El autor le dio la nota entera. Le pidió revisar a mano el Lema V y la equivalencia del §5, repetir las ventanas chicas, comparar la lista con su búsqueda directa en sistemas al azar con la cima llena, probar la criticidad por muestra, comprobar $S_2$ y el ejemplo del §7, y objetar el texto.

**Revisado a mano.**

- *Lema V.* La prueba es correcta. El revisor no halló huecos. Pidió dos aclaraciones (objeción 14).
- *Criticidad y M corregida.* La equivalencia es correcta, par por par.
- *Cuentas del §5.* Cierran todas las sumas que el texto usa.

**Confirmado de forma exhaustiva, con el programa del revisor.**

- *Ventanas de 5 a 9 puntos.* 26, 236, 3140, 55 982 y 1 303 460 ventanas. Malas: 0, 0, 3, 0 y 182, como en la tabla del §6. En todas, «bueno» coincide con «hay $B\to M\to A$ con $B$ cualquiera».
- *Punto 1 del Lema V.* Toda disposición de $W_{n-3}$ es alcanzable en todas las ventanas de 5 a 7 puntos y en las 182 ventanas malas de 9 puntos.
- *Ventanas de arriba.* Las 3 y las 182 ventanas malas son las ventanas de arriba de los 6 y de los 1674 sistemas malos mínimos de 7 y de 9 puntos.
- *Ejemplos.* $S_2$ es malo mínimo y solo falla $f=7$ entre los $f<10$. El punto 7 es lleno. $S_2^{7\uparrow}$ es malo mínimo. $S_1$ con los rótulos 9 y 10 cambiados es malo mínimo y falla solo $f=9$. En el ejemplo del §7, ninguna de las 6 disposiciones de $W_5$ es continuación.

**Confirmado por muestra.**

- *Punto 1 del Lema V.* 2000 ventanas de 8 puntos y 2006 de 9 puntos.
- *Cimas llenas al azar.* 150 000 sistemas de 11 puntos con base al azar y cima llena al azar, más 300 bases con todas sus cimas llenas (58 816 sistemas). La lista da 140 malos, todos con primer prefijo malo de 11 puntos. La búsqueda directa del revisor comparó 91 368 de los 208 816 dentro del plazo de la ronda, y 197 589 al cierre de la tercera ronda. Coinciden todos. Los 140 malos están confirmados. Los 11 227 sistemas que faltan son buenos según la lista; esa parte no se afirma. Actualización: la comparación terminó durante la cuarta ronda, con los 208 816 sistemas y sin discrepancias.
- *Criticidad.* 300 sistemas malos mínimos con $z=0,\dots,9$ y 200 sistemas malos no mínimos con $z<k$: 4698 pares. Todos quedan buenos.
- *Sistemas con ventana de arriba buena.* 301 de los 45 048: son malos mínimos y su ventana de arriba es buena.

**Objeciones y respuesta.** No hubo objeciones graves. Ninguna cifra contradijo los datos del revisor.

| # | clase | objeción | respuesta |
|---|---|---|---|
| 1 | media | La fila de 12 puntos de las ventanas se afirma sin calificar. | El resumen y el §6 dicen ahora que sale de un solo programa y que nadie la repitió. |
| 2 | media | El §4 nombraba una segunda corrida sin dar su resultado. | El §4 da ahora el resultado de la segunda corrida. |
| 3 | media | El §7 decía «enunciado probado» de un enunciado falso. | Dice «enunciado intentado». |
| 4 | media | «Daría la cima llena con un paso» no tenía argumento. | El §7 escribe el argumento. |
| 5 | media | Las cifras del §7 no tenían definición ni control. | Hay un control público nuevo, con registro. El §7 define «caso» y da una tabla. |
| 6 | media | G1 hasta 11 puntos se apoyaba en una reducción sin detalle. | El §5 usa la cuenta directa de la forma pura de G1. No usa la reducción. |
| 7 | menor | Los datos de criticidad empiezan en 8 puntos. | El §5 lo dice. Con 7 puntos la criticidad es inmediata. |
| 8 | menor | Faltaba la cifra de 8 puntos. | Agregada: 105 pares. |
| 9 | menor | El cruce de ventanas con la lista cubría solo 11 puntos. | El §6 cita el cruce del revisor para 7 y 9 puntos. |
| 10 | menor | La cuenta 8 688 088 supone la Proposición C10. | El §4 lo dice. |
| 11 | menor | Faltaba el recorrido de la lista hecho por el revisor. | Es el punto 6 del §4. |
| 12 | menor | «El punto $f$ es lleno» depende de la lista. | El resumen dice «según la lista». |
| 13 | menor | La disposición del §7 es alcanzable solo sin parejas debajo. | El §7 lo dice. |
| 14 | menor | Dos aclaraciones en la prueba del Lema V. | Agregadas. |
| 15 | menor | La cifra de la muestra previa no tenía fuente. | El §2 cita las dos muestras del puente: 2 y 9 sistemas. |
| 16 | menor | «14 puntos» sin fuente. | El §8 cita la Proposición 0 del puente y DOS_NUCLEOS. |

**No hecho en la segunda ronda.**

- No repitió las ventanas de 10, 11 y 12 puntos.
- No repitió la cifra de grado 2 del §5, punto 8.
- No repitió la criticidad exhaustiva de hasta 11 puntos.

**Discrepancias.** Ninguna.

## Tercera ronda: el Lema R y los datos de filas

**Encargo.** Después de la segunda ronda el autor agregó los puntos 9, 10 y 11 del §5, el Lema R, el párrafo de 12 puntos y el control del §7. Le pidió al mismo revisor que intentara romper cada afirmación: el lema a mano, las búsquedas del punto 10, un recuento propio sobre la lista y un ataque directo con su búsqueda.

**Revisado a mano.**

- *Lema R.* Revisó los tres casos. Son correctos. Revisó que $W$ sea un prefijo en cada caso, el caso en que $z$ es el punto más pesado, y que un prefijo de un sistema bueno es bueno. No falta ninguna hipótesis sustancial.
- *La lectura y la inducción.* Correctas. Agregó la vuelta: el segundo enunciado equivale a la criticidad de los sistemas no mínimos, dada la de tamaños menores.
- *Las búsquedas del punto 10.* La condición buscada es necesaria y suficiente para un contraejemplo de 12 puntos. Ninguna terna por $z$ fuera de $U$ puede chocar.
- *Doce puntos y la paridad.* La deducción de M, M0 y T3-D con 12 puntos es correcta, bajo su hipótesis.

**Confirmado de forma exhaustiva, con un programa propio sobre la lista.**

- *Punto 9.* 8 812 009 filas con alguna cima mala; hasta 50 por fila; 44 231 868 pares de cimas malas de una misma fila, ninguno sin pareja común; 4 596 824 filas con dos o más, todas con una pareja común a todas; el desglose 1 354 669, 1 594 691 y 1 647 464; 4 369 087 con la letra 9.
- *Punto 10.* Con $k=11$: 238 566 097 pares; filas con cima mala con $z=10$, 9 y 7 en 21 687 827, 4 309 176 y 6 sistemas; ninguna compatible. Con $k=9$: 32 787 sistemas, 104 618 ternas, ninguna compatible. Con $k=7$: 34 279 sistemas, 40 923 ternas, ninguna compatible.
- *Punto 11.* El histograma entero. Los 6 sistemas con tercer punto 8 fallan solo con $f=7$.
- *§7.* Las filas $c=5$ y $c=6$: 32 de 588 y 420 de 13 140. Con $c=3$ y $c=4$ no hay casos sin continuación con letras sueltas.

Estas cuentas confirman las cifras dada la lista. No confirman que la lista esté completa.

**Confirmado por muestra, con la búsqueda directa del revisor y sin la lista.**

- 200 sistemas de 12 puntos: un malo mínimo de 11 puntos más un emparejamiento al azar por el punto nuevo. Los 200 son malos con primer prefijo malo de 11 puntos. Quitar cada punto $z$ de 0 a 10 deja un sistema bueno: 2200 pares.
- 800 sistemas de 12 puntos: un malo mínimo de 11 puntos con un punto nuevo insertado abajo, de grado 0 a 5. Los 800 son buenos. No ponen a prueba el caso malo. No apareció ningún sistema malo mínimo de 12 puntos.

**Objeciones y respuesta.** No hubo objeciones graves.

| # | clase | objeción | respuesta |
|---|---|---|---|
| 1 | media | La viñeta $k=11$ del punto 10 era confusa y decía «solo» antes de una lista. | Reescrita: siempre con $z=10$, con $z=9$ en 4 309 176, con $z=7$ en 6, nunca con otro. |
| 2 | media | La frase sobre la cima llena con 12 puntos invitaba a concluir de más. | El párrafo dice ahora que la cima llena no está probada ni medida con 12 puntos. |
| 3 | media | Las cifras de la revisión estaban viejas y faltaba la tercera ronda. | El resumen, el §4 y el §10 están actualizados. |
| 4 | menor | Faltaba «según las listas» en el resumen. | Agregado. |
| 5 | menor | La prueba del Lema R no nombraba el rerrotulado. | Agregado al principio de la prueba. |
| 6 | menor | La hipótesis del lema incluye a $z$ como punto más pesado. | El «Uso» dice que ese caso lo cubre la definición. |
| 7 | menor | Faltaba un paso en el primer caso. | Agregado: $k'<k$. |
| 8 | menor | La lectura podía agregar la vuelta. | Agregada. |
| 9 | menor | «Compatible» y «disposición» sin precisar en el §7. | Precisados. |

**No hecho en la tercera ronda.**

- No repitió la fila $c=7$ del §7.
- No atacó con su búsqueda directa el caso de 12 puntos con primer prefijo malo de 9 puntos.
- No terminó la comparación de las cimas llenas al azar: quedan 11 227 de 208 816 sistemas. Terminó en la cuarta ronda, sin discrepancias.

**Discrepancias.** Ninguna.

## Cuarta ronda: el Lema C, la muestra de 12 puntos y los dos pasos

20 de diciembre de 2026, de 05:50 a 05:55 UTC. El mismo revisor, sin leer los programas del autor. Recibió el texto agregado y los dos archivos de datos de la muestra de 12 puntos. Escribió programas propios.

**Cierre de una tarea de la segunda ronda.** La comparación de las cimas llenas al azar terminó: 208 816 sistemas, sin discrepancias. La lista da 140 malos entre ellos.

**Confirmado a mano.**

- *Lema C.* La prueba es correcta. Las ternas por la cima solo tocan la palabra de arriba. Partir parejas solo agrega prefijos. No hay transición posterior. No falla con $n$ chico, con la cima vacía ni con parejas que tienen la letra $n-2$.
- *Consecuencias del Lema C.* Correctas. El Hecho 8 del puente dice lo que la consecuencia 2 usa, y su hipótesis de peso vale sola en el orden puro.
- *Ejemplo de $c=7$ del §7.* Correcto renglón por renglón: $B$ queda forzada y ninguna $E$ sirve.

**Confirmado por cómputo propio, completo.**

- *Modo D.* Decidió las 2400 filas con su búsqueda directa: 2303 buenas y 97 malas. Contó 129 868 cimas maximales: 708, 29 432, 85 995 y 13 733 con 2, 3, 4 y 5 parejas. Probó las 129 868 con su búsqueda directa: todas dan un sistema bueno.
- *Dos pasos.* Repitió todos los casos con $c=5$ a 8 y todas las cantidades de parejas. Coinciden las cifras de la tabla. Listó las 16 fallas de $c=7$: son las del texto.
- *Ejemplos.* $S_4$ es malo mínimo y con la terna `456` es bueno. El sistema `046 156 017 237` es bueno.

**Confirmado por muestra.**

- *Lema C.* 2084 sistemas buenos al azar de 7 a 9 puntos. Quitó todo subconjunto no vacío de sus ternas por la cima: 15 864 sistemas menores, todos buenos.
- *Modo A.* 300 sistemas del archivo, con ternas propias al azar por el punto nuevo: 3034 pares de sistema y punto $f<k$. En todos, el orden con último punto $f$ admite pila y quitar $f$ deja un sistema bueno.

**Objeciones y respuesta.** No hubo objeciones graves.

| # | Clase | Objeción | Respuesta |
|---|---|---|---|
| 1 | media | La tabla de dos pasos trae filas con 3 y 4 parejas y omite sin aviso las palabras sin letras sueltas, que tienen fallas desde $c=6$. | Aclarado: qué filas son el enunciado, cuáles son dato aparte y qué se omite, con las cifras del revisor. |
| 2 | media | La comparación de cimas llenas al azar terminó: 208 816 y no 197 589. | Cifra actualizada en el resumen, el §4 y el §10. |
| 3 | menor | La consecuencia 2 no dice que la fila debe ser buena ni que la hipótesis de peso del Hecho 8 vale sola. | Agregado. |
| 4 | menor | La definición de caso no dice con qué emparejamiento continúa $C$ ni que $C$ es cualquier disposición. | Precisado. |
| 5 | menor | «Aparecen 112 de las 120» depende del registro del autor. | El texto lo dice ahora, y dice qué parte confirmó el revisor. |
| 6 | menor | «A esa profundidad o más» es ambiguo. | Reescrito con las palabras $W_{c-2}$ y anteriores. |
| 7 | menor | El resumen no dice que las filas de la muestra no son al azar. | Agregado. |
| 8 | menor | La prueba del Lema C no dice por qué alcanza que el servidor siga. | Agregado: la transición solo pide que exista. |

**No hecho en la cuarta ronda.**

- No repitió la fila $c=9$ de la tabla de dos pasos.
- No repitió la cuenta de las 112 disposiciones de $W_5$ del ejemplo.
- No repitió las dos corridas sin registro público.

**Discrepancias.** Ninguna.

## Quinta ronda: el Lema P, la familia F y la reducción

20 de diciembre de 2026, de 06:18 a 06:22 UTC. El mismo revisor, sin leer los programas del autor. Recibió el texto nuevo del §7. Escribió un programa propio de búsqueda exhaustiva.

**Confirmado a mano.**

- *Lema P.* Las reglas R1 a R4 son correctas. Recalculó las ocho filas G1 a G4 y L1 a L4, tramo por tramo, con cada condición. No falta ningún orden. «Estrictamente entre» está bien enunciado. La letra $g$ siempre está en la pareja pesada. La letra $x$ puede compartir bloque con $u$: el cierre lo resuelve con el orden dentro del bloque. Los cortes que no son prefijos de $B$ quedan cubiertos.
- *Consecuencias 1 a 3.* Salen del lema y del Hecho 8.
- *Reducción.* Los tres puntos son correctos, con parejas en $C_0$ y con $e=0$ o $e=1$. $C'$ no es de la familia $F$.

**Confirmado por cómputo propio, completo.**

- *Lema P, sin las construcciones.* Búsqueda exhaustiva de continuaciones con $c=4$ a 8. Parejas no separadas: 178 200 casos con $c=7$ y 3 570 000 con $c=8$, siempre con continuación. Parejas separadas: 89 100 y 1 785 000 casos; sin continuación 5244 y 65 674, todos dentro de la excepción del punto 2. En la excepción, con $c=8$: 363 720 casos, 298 046 con continuación.
- *Familia $F$.* Las fallas de dos pasos con dos parejas son exactamente $F$ con $c=7$ y $c=8$: 16 y 144.
- *Tres pasos.* 72 casos con $c=7$ y 1512 con $c=8$, sin fallas.

**Objeciones y respuesta.** No hubo objeciones graves.

| # | Clase | Objeción | Respuesta |
|---|---|---|---|
| 1 | media | El resumen da la familia $F$ y los tres pasos «hasta $c=9$» sin decir que $c=9$ tiene un solo programa. | Dicho en el resumen. |
| 2 | menor | La consecuencia 3 no dice qué pasa si la pareja pesada contiene a $g$. | Agregado. |
| 3 | menor | La conjetura no dice que la reducción pide $c\ge 7$ ni qué pasa con $c\le 6$ y con una pareja. | Agregado. |
| 4 | menor | La prueba no dice que $g$ no está en la lista ni que quedan lugares vacíos. | Agregado. |
| 5 | menor | La prueba no dice que mira todos los cortes de la lista. | Agregado. |
| 6 | menor | El dato de la recíproca es de un solo programa. | El punto 2 reforzado lo reemplaza. El revisor repitió sus cifras en la segunda consulta. |

**Dos consultas posteriores al informe, de 06:26 a 06:30 UTC.**

- *Consecuencia 4.* Correcta a mano. La prueba del Lema P usa que $g$ es la letra más pesada de la palabra de arriba, y dos hechos de todo sistema de ternas. El «solo si» es la restricción de una pila a un prefijo del orden. Cómputo propio, con búsqueda directa: 420 pares de sistema y punto $f$ en todos los sistemas de 6 puntos, 13 230 en todos los de 7, y 4451 con sistemas malos mínimos de 9 puntos más un punto $f$ nuevo. Son 18 101 casos sin discrepancias. En los 4451, ni el orden con último punto $f$ ni el resto tienen pila.
- *Casos G5 y L5 y regla R5.* Correctos a mano, tramo por tramo. La transición de un lado es simétrica al invertir las dos disposiciones. Cómputo propio hasta $c=8$: todo caso sin continuación cae en la excepción nueva del punto 2. La excepción tiene 13 572 casos con $c=7$, 8328 con continuación; y 242 184 con $c=8$, 176 510 con continuación. Con $B$ sin parejas: 4920 y 28 con $c=7$; 61 296 y 1108 con $c=8$. Coinciden con las cifras del autor.

**No hecho en la quinta ronda.**

- No programó las construcciones de las tablas del Lema P. Las revisó a mano. El control del autor las arma en todos los casos hasta $c=8$.
- No repitió $c=9$ de la familia $F$ ni de los tres pasos.
- En el informe no repitió el dato de la recíproca con $B$ sin parejas. Lo repitió en la segunda consulta.

**Discrepancias.** Ninguna.

## Consulta sobre $c=10$: la familia $F$ no alcanza

Fecha: 20 de diciembre de 2026, 06:50 a 06:52 UTC. El revisor es la misma instancia de las cinco rondas. No leyó los programas del autor. Escribió un programa propio, con la definición literal de falla de dos pasos.

**Qué se le pidió.** Romper el dato nuevo: con $c=10$ hay fallas de dos pasos con dos parejas fuera de la familia $F$. El autor le dio las dos ternas de palabras, dos ejemplos y sus cuentas como cotas inferiores.

**Qué comprobó.**

- Los dos ejemplos del §7 son disposiciones vivas y fallan en dos pasos.
- Recorrió las 40 320 disposiciones $C$ de cada terna de palabras nueva. Las cotas del autor son las cuentas exactas.

| $W_9$ | $C$ vivas | fallas de dos pasos | con la letra 7 en una punta |
|---|---|---|---|
| $\{1,4\},\{5,6\}$ | 35 160 | 112 | 112 |
| $\{0,4\},\{5,6\}$ | 34 704 | 32 | 32 |

- Lema de tres pasos en esas dos ternas de palabras: 146 emparejamientos compatibles de $W_7$ y 27 072 casos en cada una. Ninguno falla. El control del autor da después la misma cuenta: 54 144 casos en las dos.
- Con $c=9$ y una letra menos en cada palabra: 4200 disposiciones vivas y ninguna falla de dos pasos, con las dos formas de $W_8$.
- Calibró su programa con $c=7$: 8 fallas y 36 casos de tres pasos por terna de palabras, como el autor.

**No hecho.** No recorrió todas las ternas de palabras de $c=10$. No sabe cuántas fallas hay en total fuera de $F$. En esa consulta no probó el lema de tres pasos en otras ternas de palabras de $c=10$ ni revisó el texto corregido del §7: lo hizo después.

**Discrepancias.** Ninguna.

**Lectura del texto corregido, de 07:28 a 07:30 UTC.** El revisor leyó el §7 ya publicado en el commit 4045d27.

- *Reducción.* El enunciado nuevo, por terna de palabras, está bien probado. La prueba ya era por terna.
- *Tres pasos hasta $c=10$.* El argumento está completo: con parejas no separadas alcanza un paso; en una terna de palabras sin fallas sirve cualquier continuación viva; en las 22 ternas de palabras con fallas está el cómputo. Supone que el recorrido completo del autor está bien: de él sale que son solo esas 22. Ese recorrido usa el punto 2 del Lema P como atajo. El revisor comprobó ese punto por búsqueda hasta $c=8$.
- *Cómputo propio.* Repitió dos de las 20 ternas de palabras de $F$ con $c=10$: $\{0,7\},\{1,8\}$ con $\{0,1\},\{2,3\}$, y $\{0,8\},\{1,7\}$ con $\{0,1\},\{4,6\}$. En las dos: 480 fallas de dos pasos y 20 088 casos de tres pasos, sin fallas.

| N.º | Gravedad | Objeción | Qué se hizo |
|---|---|---|---|
| 1 | media | El título de la Pregunta dice «datos completos hasta $c=10$» sin decir que dependen de programas del autor. | Cambiado: «sin fallas hasta $c=10$, según programas del autor». |
| 2 | menor | «Todas las fallas conocidas» debe decir «con dos parejas en $W_c$». | Corregido. |
| 3 | menor | «Sus letras más pesadas están sueltas» no nombra las letras. | Nombradas: 7 y 8. |
| 4 | menor | El §7 y el §10 pueden decir que repitió dos de las 20 ternas de palabras de $F$. | Agregado. |

No hecho en esa lectura: las otras 18 ternas de palabras de $F$ con $c=10$; comprobar que las 480 fallas son las de $F$, y no solo su cantidad; el recorrido completo de $c=10$; $c=9$ completo; la cifra de 1304 continuaciones.

## Sexta ronda: el Lema S

Fecha: 20 de diciembre de 2026, 07:32 a 07:34 UTC. El revisor es la misma instancia. No leyó los programas del autor. Recibió el enunciado del Lema P, ya revisado, y el texto nuevo: el Lema S, su prueba, la consecuencia 5 y el párrafo sobre los resultados previos.

**Qué se le pidió.** Revisar la prueba paso por paso. Buscar la cadena con un programa propio. Romper las hipótesis: una pareja en $W_{c-1}$, y tres parejas arriba. Decir si el texto afirma de más y si la cita de «Dos sueltas» es exacta.

**Resultado.** El Lema S es correcto. La consecuencia 5 también.

- *Sin mover.* Las parejas separadas cumplen $x\le c-2$, y $u$ y $v$ están en la lista de $C$. Con $x=c-2$, $x$ queda al final de $B$.
- *Moviendo una letra.* Los tres cortes valen con el centro anterior $c-2$: sin $w$, por (i); con $w$ y sin $x$, por (i), porque $w<c-2$; con $x$, por (ii).
- *Punto 2 del Lema P con $z=x$.* Se aplica también con $y=c-1$ y con $x=c-2$.

**Cómputo propio.** Búsqueda directa de la cadena $C\to B\to E$, con $W_{c-1}$ sin parejas. Cuenta cada $C$ como un orden de bloques, sin las formas de partirla. Por eso sus cuentas no son las del control del autor.

| $c$ | parejas en $W_c$ | casos | fallas |
|---|---|---|---|
| 4 | 2 | 6 | 0 |
| 5 | 2 | 126 | 0 |
| 6 | 2 / 3 | 2136 / 588 | 0 |
| 7 | 2 / 3 | 35 100 / 29 700 | 0 |
| 8 | 2 / 3 / 4 | 591 300 / 1 018 620 / 216 720 | 0 |

**Hipótesis.**

- Con una pareja en $W_{c-1}$ y dos parejas arriba no halló fallas hasta $c=8$. Es un dato.
- Con tres parejas arriba y $W_{c-1}$ sin parejas no halló contraejemplo hasta $c=8$. Con cuatro parejas y $c=8$, tampoco.
- Con una pareja en $W_{c-1}$ y tres parejas arriba sí hay fallas: 92 con $c=6$, 1620 con $c=7$ y 21 800 con $c=8$. El autor repitió las dos primeras cifras con su control.

| N.º | Gravedad | Objeción | Qué se hizo |
|---|---|---|---|
| 1 | menor | Quedó un marcador sin reemplazar en el último párrafo. | Reemplazado por las cifras del control. |
| 2 | menor | «Con tres a siete parejas arriba no lo miramos»: el revisor ya miró tres y cuatro. | Corregido con su dato. |
| 3 | menor | En el corte «$P$ con $x$» falta decir que $w$ está en $P$. | Agregado. |
| 4 | menor | El enunciado debe pedir $c\ge4$ y definir «cerrar». | Agregado. |
| 5 | menor | La cita de «Dos sueltas» debe decir «al menos uno» y «con al menos cuatro puntos». | Corregido. |

**No hecho.** $c=9$. La cuenta con las formas de partir $C$. Cinco o más parejas arriba. No leyó el texto ya corregido ni el párrafo «El límite de la hipótesis», escrito después con sus datos.

## Séptima ronda: el Lema S′

Fecha: 20 de diciembre de 2026, 07:47 a 07:50 UTC. El revisor es la misma instancia. No leyó los programas del autor. Recibió la definición de transición, el enunciado y las reglas del Lema P, y el texto nuevo: el Lema S′, su prueba y la consecuencia 6.

**Qué se le pidió.** Revisar cada afirmación de cortes. Programar la construcción desde el texto. Decir si falta algún caso.

**Resultado.** El Lema S′ es correcto.

- *Caso II.* $B_0$ por (R1); $z$ hacia antes por (R1); $z$ hacia después por (R2).
- *Caso I.* $B_1$ por (R1) y $B_2$ por (R2). En «$z$ entre $p$ y $q$»: $V_1$ con $z<p$ cumple (R3); si $P$ termina en $p$, el prefijo anterior cumple (R2); si termina en otra letra, cumple (R4).
- *Compatibilidades.* Son correctas: $x\ne n$; $y\le c-3$ si $a=x$; $z\notin\{a,b\}$. La letra suelta $w_2$ no es $q$. Al final de cada caso $z$ queda libre.

**Cómputo propio.** Programó la construcción desde el texto. Recorrió todo emparejamiento de $W_{c-2}$, toda disposición $C$, todo orden dentro de los bloques, toda pareja de $W_{c-1}$ y todo par compatible de parejas de $W_c$. Comprobó la transición de $C$ a $B$ con su función propia, y la letra libre de $B$. Con $c=5$, 6 y 7 no halló fallas. Con $c=7$ son 531 720 casos. Sus cuentas por caso coinciden con las del control del autor:

| Caso | Casos con $c=7$ |
|---|---|
| I, $B_1$ | 401 888 |
| I, $z$ antes de $p$ | 608 |
| I, $z$ después de $q$ | 456 |
| I, $z$ entre $p$ y $q$, $B_2$ | 448 |
| I, $z$ entre $p$ y $q$, $z$ hacia antes | 520 |
| II, $B_0$ | 124 388 |
| II, $z$ hacia antes | 1706 |
| II, $z$ hacia después | 1706 |

| N.º | Gravedad | Objeción | Qué se hizo |
|---|---|---|---|
| 1 | media | La consecuencia 6 dice «todas las fallas de dos pasos conocidas tienen dos parejas en $W_{c-1}$». Es falso sin restricción: con tres parejas en $W_c$ hay fallas con una pareja en $W_{c-1}$. | Agregado «con dos parejas en $W_c$» y la remisión al límite de la hipótesis. |
| 2 | menor | El texto no nombra el caso de $u$ o $v$ en $\{a,b\}$. El argumento no lo usa. | Agregada una frase. |
| 3 | menor | La consecuencia 6 pasa de «dos pasos alcanzan» a «cierra al menos dos ternas» sin citar el argumento. | Citado el argumento de la consecuencia 5. |

**No hecho.** La construcción con $c=8$: la corrió solo el control del autor. La continuación de $B$ a $E$ en este programa: la cubre el Lema P, revisado en la quinta ronda. No leyó el texto ya corregido.

## Octava ronda: la Proposición U

Fecha: 20 de diciembre de 2026, 08:04 a 08:07 UTC. El revisor es la misma instancia. No leyó los programas del autor. Recibió las definiciones y el texto nuevo: la Proposición U, su prueba, la consecuencia 7, los datos, la lectura y la Pregunta U.

**Qué se le pidió.** Revisar la prueba, también con $k=0$, con el prefijo completo y con $c$ chico. Revisar la consecuencia 7 y la lectura, con atención a las disposiciones sin continuación. Comprobar la proposición y buscar cadenas con programas propios. Decir si la pregunta está bien planteada.

**Resultado.** La Proposición U, la consecuencia 7 y la lectura son correctas. La Pregunta U estaba mal planteada.

- *Prueba.* Vale para todo prefijo. Con $k=0$, $V$ es la primera letra de $U_j$. Con el prefijo completo, $V$ es toda la palabra $W_{c-2}$ y $V=P+(c-3)$. Con $c=4$ no hay problema.
- *Consecuencia 7 y lectura.* La cadena $C_0\to U_j\to B\to E$ da tres pasos. Las disposiciones sin continuación no molestan: el lema de tres pasos las excluye por hipótesis. En una terna de palabras sin fallas, toda disposición viva tiene cadena por definición. La lectura depende del recorrido de dos pasos con $c=9$ y 10, que el revisor no repitió.

**Cómputo propio.** Comprobó $C_0\to U_j$ para todo emparejamiento de $W_{c-3}$, toda $C_0$ y todo $j$: 2, 9, 48, 330, 2700 y 25 830 casos para $c$ de 4 a 9, sin fallas. Las cuentas de $c=7$ y 8 coinciden con las del control del autor. Recorrió todas las ternas de palabras con $W_{c-2}$ sin parejas y dos parejas en $W_c$:

| $c$ | ternas de palabras | con fallas de dos pasos | con cadena desde $U_0$ | con cadena desde alguna $U_j$ |
|---|---|---|---|---|
| 5 | 57 | 0 | 57 | 57 |
| 6 | 525 | 0 | 525 | 525 |
| 7 | 3930 | 2 | 3870 | 3930 |
| 8 | 26 250 | 6 | 24 990 | 25 890 |

En las ternas de palabras de $F$ con $c=7$ y 8, toda $U_j$ tiene cadena menos la creciente. Coincide con el control del autor.

| N.º | Gravedad | Objeción | Qué se hizo |
|---|---|---|---|
| 1 | alta | La Pregunta U, sin restricción, tiene respuesta negativa con $c=8$: 360 ternas de palabras sin cadena desde ninguna $U_j$. Ejemplo: $W_7$ con $\{0,3\},\{1,4\},\{2,5\}$ y $W_8$ con $\{4,5\},\{6,7\}$. Esas ternas no tienen fallas de dos pasos. | La pregunta quedó restringida a las ternas de palabras con fallas de dos pasos. El dato quedó en el texto. El autor comprobó el ejemplo. |
| 2 | media | «En los datos conocidos la tiene $U_0$» es falso fuera de las 42 ternas: con $c=7$ hay 60 ternas de palabras sin cadena desde $U_0$. | Corregido: «en las 42 ternas de palabras conocidas». |
| 3 | menor | La prueba usa que $U_j$ es una disposición de $W_{c-2}$. | Agregado. |
| 4 | menor | «Un sí daría el lema de tres pasos en toda terna» es una implicación correcta con antecedente falso. | Reescrito con la pregunta restringida. |

**No hecho.** El recorrido de ternas de palabras con $c=9$ y 10. Las dos ternas nuevas de $c=10$. Las 42 cadenas del control del autor. No leyó el texto ya corregido.

## Lo que ninguna ronda cubre

- La completitud de la lista de 21 687 827 sistemas tiene un solo programa. La respaldan las muestras, los cruces del §4 y la segunda corrida del mismo programa.
- La cantidad de sistemas de 11 puntos tiene un solo programa.
- Las ventanas de 10, 11 y 12 puntos tienen un solo programa.
- Todo lo que el §5 dice de 11 y de 12 puntos depende de esa lista, salvo el Lema C y la muestra de 12 puntos.
- La fila $c=9$ de la tabla de dos pasos tiene un solo programa. Las dos corridas sin registro público del §5 también.
- La familia $F$ con $c=9$ tiene dos programas del autor y ninguno del revisor. Los tres pasos con $c=9$ tienen un solo programa.
- El recorrido completo de $c=10$ tiene un solo programa, el control fino, y usa el atajo del Lema P. De él depende que las fallas sean 9744 y no más. Las 144 fallas de fuera de $F$ tienen tres comprobaciones.
- La construcción del Lema S′ con $c=8$ tiene un solo programa. Con $c=7$ tiene dos.
- Las cadenas desde las listas universales en las ternas de palabras de $c=9$ y 10 tienen un solo programa. La Pregunta U restringida no tuvo lectura del revisor.
- De las 22 ternas de palabras de $c=10$ con fallas, el revisor repitió cuatro. Las otras 18 tienen un solo programa para los tres pasos, y además la reducción a mano. Las construcciones del Lema P tienen un solo programa; su existencia tiene dos.
