# Pesos casi iguales: puente con T3, dominancia de un lado y datos nuevos

18 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Esta nota continúa a [PEGADOS_Y_DOMINANCIA](PEGADOS_Y_DOMINANCIA.md), §6, y a [REGIMEN_LEXICOGRAFICO](REGIMEN_LEXICOGRAFICO.md). Usa el marco de [G2_CON_PESOS](G2_CON_PESOS.md), §2: puntos con pesos, orden de inserción, palabras, bloques, disposiciones, cortes y pila anidada.

Abreviamos tres textos previos.

- R3: [rectas de tres puntos, primera nota](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md), 28 de noviembre.
- R3B: [rectas de tres puntos, segunda nota](../../avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), 28 y 29 de noviembre.
- CSP: [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md), 14 de diciembre.

## 1. Resumen

No hay prueba general de la conjetura de Stanley. Esta nota trata las rectas de hasta tres puntos, sobre todo con pesos casi iguales.

**Aviso: lo principal de este tema ya estaba en el repositorio.** Las notas de diciembre no citaban a R3 ni a R3B. Esta nota no presenta como nuevo nada de esta lista.

- R3 y R3B. La regla R1 con primer centro libre y la conjetura T3. El Lema R: criterio con sumas de desvíos. El Lema D: una comparación vale en todo el cono si y solo si es una dominancia. La pila D y el Corolario R1. El enunciado T3-D. El Teorema D9: T3-D vale hasta 9 puntos. Las pilas uniformes y el Corolario U: T3 vale con todo peso hasta 9 puntos. Búsquedas de 10 a 15 puntos sin contraejemplo de T3-D. Ningún rango fijo de primer centro sirve.
- CSP. El criterio de la pila D en el lenguaje de inserción. Datos del plano de Fano.

**Puente (§2).** Es el aporte principal de esta nota. Es un diccionario, con un control.

- La regla R1 con primer centro libre es el orden por peso con último punto libre.
- T3 con R1 es la Conjetura P de [ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md), §8.
- La pila uniforme de R3B es la pila de dominancia de PEGADOS_Y_DOMINANCIA, §6. Los dos recorridos de 9 puntos dan las mismas cifras.
- La pila D de R3B es la pila del criterio casi igual de CSP.
- Consecuencia 1. La Conjetura P vale hasta 9 puntos con todo peso. Es el Corolario U de R3B. Es asistido por cómputo y no tiene revisión independiente.
- Proposición 0. T3 con R1 es falsa con 14 puntos. El contraejemplo es el de [DOS_NUCLEOS](DOS_NUCLEOS.md). Las tablas de noviembre la daban por abierta. Es el resultado más fuerte de esta nota. Usa el diccionario, dos lemas a mano y un cómputo de 7 puntos.
- Consecuencia 2. La Conjetura P con pesos casi iguales es «T3 casi igual» de R3B. Sigue abierta. Su forma uniforme es T3-D.

**Probado a mano.**

- Lema 1 (§3). La *dominancia de un lado* es una condición sin pesos. Está definida con cualquier orden de inserción y con rectas de cualquier largo. Una pila de un lado es anidada para todo peso casi igual compatible. Lleva el Corolario R1 de R3B a esos órdenes y a esas rectas.
- Hecho 3 (§4). En el orden por peso con rectas de hasta tres puntos, toda pila de un lado es una pila D.
- Hecho F3 (§5). Un rotulado del plano de Fano no tiene pila D con el punto más pesado al final. R3B lo tenía por cómputo.
- Hecho 4 (§6). Agregar un punto aislado, insertado primero, conserva la pila de un lado.
- Hecho 7 y Proposición 4 (§6). La letra de un punto aislado puede ir después de cualquier hilo de prefijos. Un punto de grado 1 conserva la pila si el otro punto de su terna es el centro siguiente.
- Hecho 8 (§6), a mano. Es el Lema F′ de DOS_NUCLEOS con dominancia. Si el punto más pesado está en a lo sumo una terna, toda pila del resto se extiende. La cima de un primer prefijo malo está en dos ternas o más.
- Proposición 5 (§6), a mano. Otro caso de la Pregunta G1: $z$ es el punto siguiente a $b$ y la palabra de $b$ no tiene parejas.
- Corolarios C y D con dominancia (§6), a mano. Todo sistema de ternas acíclico admite pila de dominancia, con todo rotulado. Responde la Pregunta B₃ en esos sistemas.
- Hecho 6 (§6). Agregar un punto aislado conserva la pila también si va último, o si va en el medio y pesa más que los anteriores. Corolario: en el orden por peso, un punto aislado de cualquier peso no quita últimos puntos buenos. T3-D, en la forma de un lado, se reduce a sistemas sin puntos aislados.
- Hecho 5 (§8). Una letra más liviana que las demás cambia la condición donde está de un solo lado. Ahí vale la otra mitad de la dominancia. Es el mecanismo por el que un punto liviano ayuda.

**Asistido por cómputo (§6).**

- Proposición 1. Segundo recorrido del Teorema D9. Usa otros programas y otra enumeración. Da la forma de un lado, que es más fuerte.
- Proposición 2. Sea un sistema de ternas rotulado de hasta 10 puntos. Si su punto más liviano es aislado, el orden por peso puro admite pila de un lado.
- Proposición 3 (§8). La Conjetura M vale en todo sistema de 10 puntos cuyo primer prefijo malo tiene menos de 10 puntos. Son 64 678 sistemas. Un punto nuevo dentro del primer prefijo malo arregla todo sistema malo de 9 puntos: 551 316 casos.
- Proposición C10 (20 de diciembre; [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md)). Ningún sistema de 10 puntos es malo mínimo. Con la Proposición 3, la Conjetura M vale en todo sistema de hasta 10 puntos. T3-D, en la forma de un lado, vale hasta 10 puntos.
- Once puntos (20 de diciembre; [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md)). **La Conjetura M es falsa con 11 puntos.** Un sistema malo mínimo de 11 puntos no admite pila con el último punto 9. La clasificación de 11 puntos da 21 687 827 sistemas malos mínimos, todos con la cima llena. Según esa lista, T3-D de un lado y M0 valen hasta 11 puntos. La lista depende de un solo programa.

**Comprobado en ejemplos (§6 y §7).**

- Dos planos de Fano malos apilados, con 14 puntos, tienen pila de un lado. Con pesos casi iguales, la forma del contraejemplo de DOS_NUCLEOS no sirve.
- El invariante de punta de REGIMEN_LEXICOGRAFICO no alcanza fuera de ese régimen.
- Pregunta D2 (§8). En los sistemas malos mínimos conocidos, todo punto está en dos ternas o más. Una respuesta afirmativa daría G1 y la Pregunta Z. La Pregunta G1 se reduce a los sistemas malos mínimos. D2 equivale a esto: un punto en a lo sumo una terna, con el prefijo anterior bueno, da un sistema bueno. Dos pruebas dirigidas, con 10 y con 11 puntos, no la refutan. Actualización del 20 de diciembre: vale en los 21 687 827 sistemas malos mínimos de 11 puntos, según la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md).
- Pregunta G1 (§6). Un punto de grado 1 no quita últimos puntos buenos en ningún sistema de hasta 9 puntos. Con 10 puntos solo puede fallar en un sistema malo mínimo, y no hay ninguno (Proposición C10, 20 de diciembre). Con grado 2 es falso. No tiene prueba. Actualización del 20 de diciembre: tampoco hay excepciones con 11 puntos, según la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md).

**Conjetura con datos (§8).**

- Conjetura M. Si el orden por peso puro no admite pila de un lado, fallan exactamente los últimos puntos de fuera del primer prefijo malo. Si el prefijo es todo el sistema, falla solo el más pesado. Vale hasta 9 puntos y en una muestra de 10 a 12 puntos. Daría T3-D con una regla de dos candidatos. No tiene prueba. **Actualización del 20 de diciembre: es falsa con 11 puntos** ([Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §2). Su caso $f=0$, M0, sigue en pie hasta 11 puntos. La regla de dos candidatos también.

**Alcance.** Los pesos casi iguales son una familia delgada. Los enunciados generales de esta nota son el Lema 1, los Hechos 3 a 8 con sus corolarios y las Proposiciones 4 y 5. El resto son datos, un diccionario, una conjetura y cuatro preguntas (§6 y §8). T3-D sigue abierta desde 10 puntos. Actualización del 20 de diciembre: la Conjetura M es falsa con 11 puntos. La reemplazan M0 y la criticidad de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §5, con datos hasta 11 puntos. T3-D de un lado sigue abierta desde 12 puntos. Con 12 puntos vale si no hay sistemas malos mínimos de 12 puntos (misma nota, §5, Lema R).

## 2. Puente entre los dos lenguajes

**Noviembre: borrado.** R3, §1, borra puntos en un orden $p_1,p_2,\dots$. El conjunto $Q_s$ tiene los puntos presentes antes de borrar $p_s$. El piso $s$ tiene centro $p_s$. Sus bloques son las rectas por $p_s$ dentro de $Q_s$, sin $p_s$. En la transición $s$, el piso superior es el $s+1$ y el inferior es el $s$. El centro superior es $q=p_{s+1}$. La pila es anidada si cada corte superior $l'$ tiene un corte inferior $l$ con $l'\le l\le l'+a_q$. La pila termina en un resto colineal.

La regla R1 dice: $p_1$ es libre. Para $s\ge2$, $p_s$ es un punto de peso máximo de $Q_s$. La conjetura T3 de R3 dice: con rectas de hasta tres puntos, R1 admite pila anidada con algún primer centro.

**Diciembre: inserción.** Las notas de diciembre insertan puntos en un orden $p_0,\dots,p_{n-1}$. La palabra de $p_i$ tiene las letras $p_0,\dots,p_{i-1}$. La transición va de la disposición vieja, de centro $g=p_{i-1}$, a la nueva, de centro $p_i$. Cada corte viejo $c$ pide un corte nuevo en $[c,c+a_g]$.

**Diccionario.**

| Noviembre | Diciembre |
|---|---|
| orden de borrado | orden de inserción, leído al revés |
| primer centro $p_1$ | último punto $f$ |
| R1 con primer centro libre | orden por peso con último punto libre |
| piso superior, piso inferior | disposición vieja, disposición nueva |
| centro superior $q$ | centro anterior $g$ |
| rango $0$: el punto más pesado | rótulo $n-1$: el punto más pesado |
| $X$ domina a $Y$, con tamaños iguales | $Y\preceq X$ |
| T3 con R1 (R3) | Conjetura P (ULTIMO_PUNTO_LIBRE, §8) |
| pila uniforme (R3B, §14.1) | pila de dominancia (PEGADOS_Y_DOMINANCIA, §6) |
| pila D (R3B, §3) | pila del criterio casi igual (CSP, §4) |
| T3-D (R3B, §10) | todo rotulado tiene pila D con algún último punto |

**Detalle.** La inserción tiene además las palabras de los primeros puntos, dentro del resto colineal. Esas transiciones de más son triviales: su disposición vieja tiene un solo bloque.

**Las cifras coinciden.** R3B, §14.1, recorre las órbitas de órdenes de rangos. El control de PEGADOS_Y_DOMINANCIA, §9, recorre los sistemas rotulados. Son los mismos objetos.

| Puntos | Órbitas en R3B | Sistemas rotulados en PEGADOS |
|---:|---:|---:|
| 7 | 5 596 | 5 596 |
| 8 | 231 577 | 231 577 |
| 9 | 21 286 940 | 21 286 940 |

Con 9 puntos, R3B halla 21 286 853 órbitas con pila uniforme para algún primer centro y 87 sin ella. PEGADOS halla 21 274 289 sistemas con pila de dominancia en el orden puro y 12 564 más con un último punto. Suman 21 286 853. Quedan 87. Las dos notas resuelven esos 87 de modo distinto. R3B corta el cono de pesos en hasta 7 partes y conserva R1. PEGADOS mueve un punto a otro lugar del orden y conserva la dominancia.

La suma 21 286 853 y los 87 casos ya estaban en R3B, §14.1. PEGADOS, §9, los repite con otro programa. Agrega el reparto entre orden puro y último punto, y la salida con un punto movido.

**Control del puente.** El programa [control_puente_r1.py](control_puente_r1.py) usa los programas de noviembre sin cambiarlos. Su [registro](control_puente_r1.log) da esto.

- Compara la pila D con primer centro $p$ y la pila del criterio de parejas con último punto $p$. Usa sistemas al azar de 5 a 9 puntos, los 30 rotulados del plano de Fano y una muestra de la lista de 9 puntos del §6.
- Compara la pila real de R1 con primer centro $p$ y la pila anidada del orden por peso con último punto $p$. Usa pesos enteros distintos, casi iguales y generales.
- Las respuestas coinciden en todos los casos. Las cantidades están en el registro.

**Consecuencia 1.** El Corolario U de R3B dice: T3 con R1 vale con todo peso en toda geometría de hasta 9 puntos con rectas de hasta tres puntos. En el otro lenguaje: la Conjetura P vale hasta 9 puntos. Las notas de diciembre no tenían este dato.

Estado de ese corolario: es asistido por cómputo y depende del catálogo de 9 puntos. No tiene revisión independiente. La [revisión de noviembre](../../revision/continuacion/rectas-de-tres-3/INFORME.md) cubre el Teorema U, de 5 a 8 puntos y en $AG(2,3)$, y el Teorema D9. No cubre el Teorema U9 completo ni el Corolario U. Hay un control cruzado: las 21 286 940 órbitas de R3B son los sistemas rotulados que cuenta el control de PEGADOS_Y_DOMINANCIA, con otro programa. Las cifras parciales de la tabla también coinciden.

**Proposición 0 (T3 con R1 es falsa con 14 puntos).** Sea $S$ el espacio de 14 puntos de DOS_NUCLEOS, §4. Tiene dos copias disjuntas del plano de Fano $T_2$. Las rectas entre las copias tienen dos puntos. Los pesos son $4,\dots,10$ en una copia y $200,250,\dots,500$ en la otra. Entonces la regla R1 no admite pila anidada con ningún primer centro.

*Prueba.* $S$ es una geometría de rango 3 con rectas de hasta tres puntos. Sus pesos son distintos. Por el diccionario, R1 con primer centro $f$ es el orden por peso con último punto $f$. Por la Proposición N de DOS_NUCLEOS, ese orden no admite pila anidada con ningún $f$. $\square$

*Qué usa.*

- El diccionario de esta sección. Lo comprueba el control del puente. La revisión lo leyó en las definiciones de R3, §1.
- El Lema A de ULTIMO_PUNTO_LIBRE, para $f$ en la copia pesada. El orden empieza con la copia liviana en su orden puro, que no admite pila. Es a mano.
- El Lema H de DOS_NUCLEOS con $N=50$, para $f$ en la copia liviana. Los puntos livianos suman menos de 50 y van antes. Una pila daría una pila de la copia pesada en su orden puro. Es a mano.
- Un cómputo de 7 puntos: $T_2$ con los pesos $4,\dots,10$ no admite pila anidada en el orden puro. El control del puente lo repite con el programa de noviembre: los primeros centros $0$ a $5$ tienen pila R1 y el $6$ no. La revisión lo repitió con un programa propio.

*Cómputo directo, incompleto.* La revisión corrió una búsqueda exacta en los 14 puntos. Decide «sin pila» para $f$ en la copia pesada. Para $f$ en la copia liviana no terminó, ni con su programa ni con el de noviembre. En ese caso el resultado se apoya solo en la prueba a mano.

*Alcance.* Hasta el 18 de diciembre, la tabla de la raíz daba a T3 con R1 como «abierta». R3 la da como «evidencia, 0 fallas». Alan autorizó el cambio el 19 de diciembre. La fila de la raíz dice ahora «falsa con 14 puntos» y cita esta proposición. R3 conserva su texto: es una nota fechada. El contraejemplo usa dos escalas de pesos. No toca a T3 con orden de borrado libre, de la [nota del 29 de noviembre](../../avances-2026-11-29/t3/RESULTADO.md): por el Lema U de DOS_NUCLEOS, el mismo espacio tiene pila anidada con otro orden.

**Consecuencia 2.** Con pesos casi iguales, la Conjetura P es «T3 casi igual» de R3B, §10. Sigue abierta. La Proposición E de R3B la vuelve un enunciado finito por geometría. Su forma uniforme es T3-D: todo orden de rangos tiene pila D con algún primer centro. El Teorema D9 la prueba hasta 9 puntos. R3B, §12, no halló contraejemplo de 10 a 15 puntos.

Los dos regímenes no son iguales. R3B pide (CI): $w_0>(m-2)D$, con $D$ la diferencia entre el peso máximo y el mínimo. Esta nota pide $N>\sum e_x$. Ninguno contiene al otro. En los dos, el criterio con sumas de desvíos es el mismo y no depende de $N$: es el Lema R de R3B y el Hecho 2 del §4. Por eso las dos formas de la conjetura dicen lo mismo. El Lema 1 admite además el borde $N=\sum e_x$.

**Consecuencia 3.** El Corolario L1 de REGIMEN_LEXICOGRAFICO dice, en este lenguaje: si los desvíos de todos los puntos son superincrecientes, R1 admite pila anidada con todo primer centro. Es T3 casi igual en la parte lexicográfica de cada cono. El Teorema L pide menos: desvíos superincrecientes solo en los puntos distintos del primer centro. El peso del primer centro es libre.

## 3. Dominancia de un lado y Lema 1

Rotulamos los puntos $0,\dots,n-1$. Las rectas tienen cualquier largo en esta sección. Dos rectas distintas comparten a lo sumo un punto. El orden de inserción es cualquiera.

Sean $X$ e $Y$ conjuntos de puntos. Escribimos $X\preceq Y$ si, para todo rótulo $\theta$, $X$ tiene a lo sumo tantos puntos de rótulo $\ge\theta$ como $Y$. Es el orden de PEGADOS_Y_DOMINANCIA, §6. Con $\theta=0$ sale $|X|\le|Y|$.

Sean $B$ y $A$ las disposiciones de dos centros seguidos. Sea $g$ el primero de esos centros. Las letras de $A$ son las de $B$ y la letra $g$. Un *prefijo* es el conjunto de letras de los primeros bloques. Un *sufijo* es el conjunto de letras de los últimos bloques.

**Definición.** La transición de $B$ a $A$ es *de dominancia de un lado* si cada prefijo $P$ de $B$ tiene un prefijo $P''$ de $A$ con una de dos condiciones:

- (i) $|P''|=|P|$ y $P\preceq P''$;
- (ii) $|P''|=|P|+1$ y $P''\preceq P\cup\{g\}$.

Una *pila de un lado* elige una disposición por palabra, con todas las transiciones de dominancia de un lado.

**Comparación.** La dominancia de PEGADOS_Y_DOMINANCIA pide $P\preceq P''\preceq P\cup\{g\}$. Con $\theta=0$ sale $|P|\le|P''|\le|P|+1$. Entonces vale (i) o vale (ii). Toda pila de dominancia es una pila de un lado.

**Forma simétrica.** Sea $Q$ el sufijo que completa a $P$ en $B$. Sea $Q''$ el sufijo que completa a $P''$ en $A$. La condición (ii) equivale a: $|Q''|=|Q|$ y $Q\preceq Q''$.

*Prueba.* Sea $L$ el conjunto de letras de $B$. Sea $n_\theta(X)$ la cantidad de puntos de $X$ con rótulo $\ge\theta$. Vale $n_\theta(Q)=n_\theta(L)-n_\theta(P)$ y $n_\theta(Q'')=n_\theta(L\cup\{g\})-n_\theta(P'')$. Entonces $n_\theta(Q)\le n_\theta(Q'')$ equivale a $n_\theta(P'')\le n_\theta(P)+n_\theta(\{g\})$. El lado derecho es $n_\theta(P\cup\{g\})$, porque $g$ no es letra de $B$. Las igualdades de tamaños salen de $|Q|=|L|-|P|$ y $|Q''|=|L|+1-|P''|$. $\square$

Entonces la definición dice: el prefijo nuevo domina al prefijo viejo del mismo tamaño, o el sufijo nuevo domina al sufijo viejo del mismo tamaño. Invertir las dos disposiciones no cambia la condición.

**Pesos casi iguales compatibles.** Sea $f$ el último punto del orden de inserción. Pedimos enteros $N\ge1$ y $e_x\ge0$ para $x\ne f$, con:

- $a_x=N+e_x$ para todo $x\ne f$;
- $e_x\le e_y$ si $x<y$;
- $N\ge\sum_{x\ne f}e_x$.

El peso de $f$ es cualquiera. El punto $f$ no es letra de ninguna palabra ni ventana de ninguna transición. Escribimos $e(X)$ para la suma de los $e_x$ con $x\in X$.

**Hecho 1.** Sean $X$ e $Y$ conjuntos de puntos distintos de $f$. Si $X\preceq Y$, entonces $e(X)\le e(Y)$.

*Prueba.* Es la ida del Lema D de R3B. Sea $d_\theta=e_\theta-e_{\theta'}$, con $\theta'$ el rótulo anterior a $\theta$ entre los puntos distintos de $f$. Para el primer rótulo, $d_\theta=e_\theta$. Vale $d_\theta\ge0$ y $e_x=\sum_{\theta\le x}d_\theta$. Entonces $e(X)=\sum_\theta d_\theta\,n_\theta(X)$. Cada término crece al pasar de $X$ a $Y$. $\square$

**Lema 1.** Con pesos casi iguales compatibles, toda pila de un lado es una pila anidada.

*Prueba.* Sea una transición de $B$ a $A$ con centro anterior $g$. El punto $g$ no es $f$. Sea $P$ un prefijo de $B$. Su corte vale $c=|P|N+e(P)$. Sea $P''$ el prefijo de $A$ de la definición, con corte $c''$. Hay que ver $c\le c''\le c+a_g$.

Caso (i). Vale $c''-c=e(P'')-e(P)$. Por el Hecho 1 es $\ge0$. Además $e(P'')\le\sum e_x\le N\le a_g$.

Caso (ii). Vale $c''-c=N+e(P'')-e(P)$. Es $\ge0$ porque $e(P)\le N$. Por el Hecho 1, $e(P'')\le e(P\cup\{g\})=e(P)+e_g$. Entonces $c''-c\le N+e_g=a_g$. $\square$

El lema no pide que $g$ sea la letra más pesada. No pide rectas cortas. Con $e=0$ da los pesos todos iguales. La prueba mira una transición por vez: alcanza con que $N$ sea al menos la suma de los $e_x$ sobre las letras de $A$. La cota hace falta: con $N=\sum e_x-1$ la revisión halló transiciones de un lado incompatibles.

**Antecedente.** El Corolario R1 de R3B es este lema para rectas de hasta tres puntos y el orden R1, con la pila D. El Lema 1 cambia la condición por una más simple, sin el caso de las letras sueltas. A cambio vale con cualquier orden y cualquier largo de recta. El Lema U2 de R3B, §14.1, es el análogo de dos lados: una pila uniforme es anidada con todo peso de su cono, sin (CI) y sin cota para el largo de las rectas. El Hecho B de REGIMEN_LEXICOGRAFICO limita su uso con rectas largas: ahí el orden por peso puede no tener ninguna pila.

## 4. La pila D en el lenguaje de inserción

Desde acá las rectas tienen a lo sumo tres puntos. El orden es el orden por peso con último punto libre: los rótulos crecen, salvo el último punto. En cada transición, $g$ es la letra de mayor rótulo.

Usamos la notación de REGIMEN_LEXICOGRAFICO, §2. Una disposición $V$ con $m$ letras se lee como lista de letras. Un entero $k$ es *corte* de $V$ si las primeras $k$ letras son una unión de bloques. $V_{\le k}$ es el conjunto de las primeras $k$ letras. $V_{>k}$ es el de las demás. De dos enteros seguidos, al menos uno es corte.

Sea $B$ una disposición con $m$ letras. Sea $A$ una disposición con esas letras y $g$. Una pareja de $A$ *ocupa los lugares* $j$ y $j+1$ si tiene $j-1$ letras antes.

**Criterio de parejas.** Cada pareja de $A$, en los lugares $j$ y $j+1$, cumple:

- (L) si $j-1\ge1$ y $j-1$ es corte de $B$: $B_{\le j-1}\preceq A_{\le j-1}$;
- (R) si $j\le m-1$ y $j$ es corte de $B$: $B_{>j}\preceq A_{>j+1}$.

Las letras sueltas de $A$ no imponen nada. Una *pila D* cumple el criterio de parejas en cada transición.

**Antecedentes.** Es la «pila anidada por dominancia» de R3B, §3, con sus casos (a), (b′) y (c′). Es el «criterio casi igual» de CSP, §4. El caso (a) de R3B es la frase sobre las letras sueltas. El enunciado que sigue es la unión del Lema R, el Lema D y el Corolario R1 de R3B. También es la Proposición 2 de CSP con su criterio. Lo repetimos con la cota $N>\sum e_x$, algo más débil que las de esas notas, y con la prueba completa.

**Hecho 2 (previo).** Sea $\mathcal P$ el conjunto de los pesos $a_x=N+e_x$ sobre las letras de $A$, con $e_x\ge0$ entero, $e_x\le e_y$ si $x<y$, y $N>\sum e_x$. La transición de $B$ a $A$ es compatible con todos los pesos de $\mathcal P$ si y solo si vale el criterio de parejas.

*Prueba.* Fijamos un peso de $\mathcal P$. Sea $\Sigma=\sum e_x$.

*Paso 1: lugares.* El corte $k$ de $B$ vale $c=kN+e(B_{\le k})$. El corte $k'$ de $A$ vale $k'N+e(A_{\le k'})$. Las sumas de $e$ están entre $0$ y $\Sigma<N$. Si $k'<k$, el corte nuevo es menor que $kN\le c$. Si $k'\ge k+2$, el corte nuevo es al menos $(k+2)N$. Vale $c+a_g=(k+1)N+e(B_{\le k})+e_g<(k+2)N$, porque $g$ no está en $B_{\le k}$. Entonces solo sirven $k'=k$ y $k'=k+1$.

- El lugar $k$ sirve si y solo si $e(A_{\le k})\ge e(B_{\le k})$. La otra cota vale sola.
- El lugar $k+1$ sirve si y solo si $e(A_{\le k+1})\le e(B_{\le k})+e_g$. Equivale a $e(A_{>k+1})\ge e(B_{>k})$, porque las letras de $A$ suman $e_g$ más que las de $B$.

*Paso 2: las sueltas no imponen nada.* Los cortes $0$ y $m$ de $B$ quedan servidos por los cortes $0$ y $m+1$ de $A$. Sea $k$ un corte de $B$ con $1\le k\le m-1$. Supongamos que $k$ y $k+1$ son cortes de $A$. La letra $x$ del lugar $k+1$ de $A$ es suelta. Si el lugar $k$ no sirve, vale $e(A_{\le k})<e(B_{\le k})$. Entonces $e(A_{\le k+1})<e(B_{\le k})+e_x\le e(B_{\le k})+e_g$, porque $x\le g$. El lugar $k+1$ sirve.

*Paso 3: las parejas.* Si $k$ es corte de $A$ y $k+1$ no, una pareja ocupa los lugares $k+1$ y $k+2$. Solo puede servir el lugar $k$. Es la condición (L) de esa pareja, con sumas. Si $k+1$ es corte de $A$ y $k$ no, una pareja ocupa los lugares $k$ y $k+1$. Solo puede servir el lugar $k+1$. Es la condición (R) de esa pareja, con sumas.

Entonces, para un peso fijo, la transición es compatible si y solo si cada pareja cumple (L) y (R) con sumas: $e(B_{\le j-1})\le e(A_{\le j-1})$ y $e(B_{>j})\le e(A_{>j+1})$.

*Paso 4: todos los pesos.* Sean $X$ e $Y$ conjuntos de letras del mismo tamaño. Si $X\preceq Y$, el Hecho 1 da $e(X)\le e(Y)$ para todo peso. Si no, hay un rótulo $\theta$ con $n_\theta(X)>n_\theta(Y)$. Tomamos $e_x=1$ si $x\ge\theta$ y $e_x=0$ si no, con $N=\Sigma+1$. Ese peso está en $\mathcal P$ y da $e(X)>e(Y)$. Entonces las desigualdades con sumas valen para todo peso de $\mathcal P$ si y solo si valen con $\preceq$. $\square$

**Hecho 3.** En el orden por peso con rectas de hasta tres puntos, una transición de dominancia de un lado cumple el criterio de parejas. Toda pila de un lado es una pila D.

*Prueba.* Sea una pareja de $A$ en los lugares $j$ y $j+1$. Los cortes de $A$ junto a ella son $j-1$ y $j+1$. El entero $j$ no es corte de $A$.

(L). Sea $j-1\ge1$ un corte de $B$. Sea $P=B_{\le j-1}$. La definición da un prefijo $P''$ de $A$ con $j-1$ letras y $P\preceq P''$, o con $j$ letras. No hay prefijo de $A$ con $j$ letras. Entonces $P''=A_{\le j-1}$ y vale (L).

(R). Sea $j\le m-1$ un corte de $B$. Sea $P=B_{\le j}$. No hay prefijo de $A$ con $j$ letras. Entonces $P''=A_{\le j+1}$ y $P''\preceq P\cup\{g\}$. Por la forma simétrica del §3, $B_{>j}\preceq A_{>j+1}$. Vale (R). $\square$

La prueba no usa el orden por peso. Solo usa que cada bloque tiene una o dos letras. El criterio de parejas se enuncia igual con cualquier orden de inserción. Su lectura con pesos, el Hecho 2, sí usa que $g$ es la letra más pesada.

La vuelta es falsa. Con un peso fijo, cada corte bajo una letra suelta queda servido por un lado o por el otro. El lado depende del peso. En el sorteo del control, 71 de 40 000 transiciones cumplen el criterio y no son de dominancia de un lado. En las listas del §6 las dos condiciones dieron las mismas respuestas sobre la existencia de pilas.

## 5. Hecho F3: un plano de Fano sin pila D, a mano

Sea el plano de Fano con rectas $014$, $025$, $036$, $123$, $156$, $246$, $345$. Tomamos el orden por peso puro $0,1,\dots,6$. El punto más pesado va al final. En el lenguaje de R3B es el primer centro de rango $0$.

**Hecho F3.** Ese orden no admite pila D. Tampoco admite pila de un lado.

**Antecedente.** R3B, §13, lo tiene por cómputo: con primer centro de rango $0$, el plano de Fano falla en 3 de sus 30 estructuras de rangos. Las tres tienen la recta de rangos $\{1,2,3\}$. En rótulos es la recta $345$. CSP, §5, cuenta lo mismo. Lo nuevo acá es la prueba a mano de un caso.

*Prueba.* Las palabras de los tres últimos centros son:

- $W_4$: $[1\,0]$, $2$, $3$;
- $W_5$: $1$, $[2\,0]$, $[4\,3]$;
- $W_6$: $[5\,1]$, $[4\,2]$, $[3\,0]$.

*De $D_5$ a $D_6$.* $D_6$ tiene tres parejas, en los lugares $(1,2)$, $(3,4)$ y $(5,6)$. Acá $m=5$. Las condiciones son: (L) en los cortes $2$ y $4$ de $D_5$ y (R) en los cortes $1$ y $3$ de $D_5$. Ninguna pareja de $W_6$ domina a $\{4,3\}$: sus letras menores son $1$, $2$ y $0$.

- $D_5=1\,[2\,0]\,[4\,3]$ o $[2\,0]\,1\,[4\,3]$: el corte $3$ pide $\{4,3\}\preceq$ última pareja. Falla.
- $D_5=[4\,3]\,1\,[2\,0]$ o $[4\,3]\,[2\,0]\,1$: el corte $2$ pide $\{4,3\}\preceq$ primera pareja. Falla.

Quedan $D_5=1\,[4\,3]\,[2\,0]$ y su inversa $[2\,0]\,[4\,3]\,1$. Invertir todas las disposiciones conserva el criterio. Basta la segunda.

*De $D_4$ a $D_5=[2\,0]\,[4\,3]\,1$.* Acá $m=4$. La pareja $[4\,3]$ ocupa los lugares $3$ y $4$. Sus condiciones son: (L) si $2$ es corte de $D_4$: $(D_4)_{\le2}\preceq\{2,0\}$; (R) si $3$ es corte de $D_4$: $(D_4)_{>3}\preceq\{1\}$.

- $D_4$ termina en una letra suelta, $2$ o $3$, con corte $3$: (R) pide que esa letra sea $\le1$. Falla. Son los cuatro órdenes que no terminan en $[1\,0]$.
- $D_4=2\,3\,[1\,0]$ o $3\,2\,[1\,0]$: el corte $2$ pide $\{3,2\}\preceq\{2,0\}$. Falla.

Ninguna disposición de $W_4$ sirve. Por el Hecho 3, tampoco hay pila de un lado. $\square$

**Mecanismo.** La palabra $W_6$ no tiene letras sueltas y sus parejas son livianas de un lado. Eso obliga a $D_5$ a tener puntas livianas: $\{2,0\}$ y $\{1\}$. Entonces $D_4$ necesita una punta más liviana todavía. No la tiene, porque $0$ y $1$ forman pareja en $W_4$.

Con pesos concretos el orden puro puede servir. [G2_CON_PESOS](G2_CON_PESOS.md), §6, y CSP, §5, tratan otro rotulado malo. En sus sorteos, con desvíos distintos, hubo pila anidada exactamente cuando $e_3+e_4\le e_0+e_5$. Es un dato de 3000 y de 400 vectores. Con empates la equivalencia falla (CSP, §5). El Hecho F3 dice que ninguna pila sirve para todos los pesos a la vez.

## 6. Cómputo

El [control](control_dominancia_un_lado.py) tiene su [registro](control_dominancia_un_lado.log). Arma las pilas por búsqueda exhaustiva con memoria. Rótulo quiere decir rango de peso creciente.

**Proposición 1 (asistida por cómputo; segundo recorrido del Teorema D9).** Todo sistema de ternas rotulado de hasta 9 puntos admite una pila de un lado en el orden por peso con algún último punto.

*Prueba.* Con 3 a 7 puntos, el control recorre todos los sistemas rotulados. Con 8 y 9 puntos usamos el control de PEGADOS_Y_DOMINANCIA, [control_dominancia_ternas.py](control_dominancia_ternas.py). Ese programa recorre todos los sistemas rotulados y lista los que no tienen pila de dominancia en el orden por peso puro. Son 97 con 8 puntos y 12 651 con 9. Los demás tienen pila de dominancia, que es pila de un lado. El control nuevo lee esas listas y halla, en cada sistema, un último punto con pila de un lado. $\square$

La prueba depende de que las listas del control previo estén completas. La revisión repitió la lista de 8 puntos con un programa propio. No repitió la de 9.

**Relación con el Teorema D9.** Por el Hecho 3 y el diccionario, la Proposición 1 da el Teorema D9. Las diferencias son tres.

- La condición. La pila de un lado es más fuerte que la pila D.
- La enumeración. R3B usa un catálogo de 163 geometrías de 9 puntos y sus $9!$ órdenes. Acá se recorren los 21 286 940 sistemas rotulados, sin catálogo.
- Los programas. Son los dos controles de diciembre. No comparten código con R3B.

R3B avisa que su teorema depende del catálogo y que su revisor no repitió la corrida completa. Este recorrido cubre ese aviso, salvo por la lista de 9 puntos: depende de un solo programa, el control previo. El control más directo del catálogo de R3B es la coincidencia de los 21 286 940 sistemas (§2).

**Corolario (previo).** Con hasta 9 puntos y pesos casi iguales, el orden por peso con algún último punto admite pila anidada. Es el Teorema D9. El Corolario U de R3B da más: lo mismo con todo peso.

**Hecho 4.** Sea $S$ un sistema con un orden de inserción y una pila de un lado. Agregamos un punto $z$ sin rectas, insertado primero. El orden nuevo admite pila de un lado. Si $z$ es más liviano que todos y el orden era el orden por peso puro, el orden nuevo también lo es.

*Prueba.* El punto $z$ es letra suelta de todas las palabras. Ponemos $z$ primero en cada disposición. El resto queda igual. Miramos una transición de la pila de $S$. Sea $P$ un prefijo de su disposición vieja. Sea $P''$ el prefijo de la disposición nueva que le toca. En el sistema agrandado, los prefijos son $\{z\}$ y los conjuntos $\{z\}\cup P$. Agregar el mismo punto a los dos lados conserva $\preceq$ y la diferencia de tamaños. Entonces $\{z\}\cup P''$ sirve a $\{z\}\cup P$, con la misma condición, (i) o (ii). El prefijo $\{z\}$ queda servido por $\{z\}$, con (i). Falta una transición: la primera. La palabra del primer punto de $S$ tiene solo la letra $z$. Su único prefijo es $\{z\}$ y vale lo mismo. $\square$

**Hecho 6 (punto aislado en cualquier lugar).** Agregado del 19 de diciembre. Sea $S$ un sistema de ternas con un orden de inserción $\sigma$ y una pila de un lado. Agregamos un punto $z$ sin rectas y lo insertamos en algún lugar de $\sigma$. El orden nuevo admite pila de un lado en estos tres casos.

- (a) $z$ va primero. Es el Hecho 4.
- (b) $z$ va último.
- (c) $z$ va en el medio y es más pesado que todos los puntos anteriores a él.

Vale igual con la pila de dominancia del §6 de PEGADOS_Y_DOMINANCIA en lugar de la pila de un lado. Vale también con la pila anidada para un vector de pesos fijo, si en (c) el peso de $z$ es mayor o igual que el de cada punto anterior.

*Prueba.* (b) Sea $g$ el último centro de $\sigma$ y $D_g$ su disposición. La palabra de $z$ tiene todas las letras sueltas: las de $D_g$ y la letra $g$. Ponemos las letras en el orden de $D_g$, con cada pareja partida en dos, y $g$ al final. Todo prefijo $P$ de $D_g$ es prefijo de la disposición nueva. Lo sirve él mismo, con (i).

(c) Sean $c_1$ el centro anterior a $z$ y $c_2$ el siguiente. Las letras de la palabra de $z$ son las de la palabra vieja de $c_2$. Todas son sueltas. Sea $D_{c_2}$ la disposición de $c_2$ en la pila de $S$.

- Disposición de $z$: las letras en el orden de $D_{c_2}$, con cada pareja partida en dos. La letra más liviana de la pareja va primero.
- Disposiciones de $c_2$ y de los centros posteriores: la letra $z$ primero y después la disposición vieja.
- Las demás disposiciones no cambian.

Transición de $c_1$ a $z$. El centro anterior es $c_1$, como en la transición vieja de $c_1$ a $c_2$. Cada prefijo $P$ de $D_{c_1}$ tenía un prefijo $V$ de $D_{c_2}$ que lo servía. $V$ es prefijo de la disposición de $z$. Lo sirve igual.

Transición de $z$ a $c_2$. El centro anterior es $z$. Los prefijos de la disposición de $z$ son de dos tipos. Tipo 1: un prefijo $V$ de $D_{c_2}$. Lo sirve $\{z\}\cup V$, con (ii): tiene una letra más y $\{z\}\cup V\preceq V\cup\{z\}$. Tipo 2: $V\cup\{u\}$, con $u$ la letra más liviana de la pareja que sigue a $V$. Lo sirve $\{z\}\cup V$, con (i): tienen el mismo tamaño y $V\cup\{u\}\preceq V\cup\{z\}$, porque $u\le z$. Acá se usa la hipótesis de peso.

Transiciones posteriores. Las dos palabras tienen la letra suelta $z$, puesta primero. Es la cuenta del Hecho 4: $\{z\}$ sirve a $\{z\}$ y $\{z\}\cup V$ sirve a $\{z\}\cup P$ con la misma condición que antes.

Con la dominancia, cada paso da las dos desigualdades. En (b): $P\preceq P\preceq P\cup\{g\}$. En el tipo 1: $V\preceq\{z\}\cup V\preceq V\cup\{z\}$. En el tipo 2: $V\cup\{u\}\preceq V\cup\{z\}\preceq V\cup\{u\}\cup\{z\}$. En las posteriores, agregar $z$ a los tres conjuntos conserva $\preceq$.

Con un vector de pesos $a$, la condición es de cortes: cada corte viejo $c$ necesita un corte nuevo en $[c,c+a_g]$. Las mismas parejas de prefijos sirven. En (b) el corte es el mismo. En el tipo 1 el corte nuevo es $c+a_z$, con $g=z$. En el tipo 2 los cortes son $a(V)+a_u$ y $a(V)+a_z$, con $a_u\le a_z$. En las posteriores, los dos cortes suben en $a_z$. $\square$

La prueba de (c) usa menos: cada pareja de la palabra de $c_2$ tiene una letra más liviana que $z$. Usa también que los bloques tienen a lo sumo dos letras.

La hipótesis de peso de (c) hace falta. Ejemplo del revisor: 6 puntos, una sola terna $\{3,4,5\}$ y $z=0$. El orden $2,3,4,5,1$ tiene pila. El orden $2,3,4,0,5,1$ no la tiene, ni de un lado ni de dominancia.

**Corolario (los puntos aislados no quitan últimos puntos buenos).** Sea $S$ un sistema de ternas rotulado y $S^+$ el sistema $S$ más un punto aislado $z$ de cualquier peso.

1. Si $f$ es un último punto bueno de $S$, también lo es de $S^+$.
2. Si el orden por peso puro de $S$ admite pila, $z$ es un último punto bueno de $S^+$.

*Prueba.* 1. En el orden por peso de $S^+$ con último punto $f$, el punto $z$ va en su lugar de peso entre los demás. Si es el más liviano de ellos, va primero: caso (a). Si no, va en el medio y los anteriores son más livianos: caso (c). 2. Es el caso (b). $\square$

*Lectura.*

- T3-D, en la forma de un lado, se reduce a sistemas sin puntos aislados. Con la dominancia, el caso (a) reduce del mismo modo la Pregunta B₃, con orden libre.
- Explica parte de un dato de ULTIMO_PUNTO_LIBRE, §4, Parte 2. Ahí hay puntos pesados aislados sobre el plano de Fano malo, y sirven de último punto los siete puntos del plano. La variante con pesos fijos del caso (c), aplicada a cada punto pesado agregado en orden creciente de peso, da los que ya eran buenos en el plano solo. La cima del plano no sale de este hecho.
- La recíproca es falsa. Un plano de Fano malo más un punto aislado más liviano tiene pila en el orden puro: es la Proposición 2. Sin ese punto no la tiene.
- El [control](control_punto_aislado.py) comprueba el corolario en todos los sistemas de 4 a 7 puntos, con cada rango de $z$ y los dos tipos de pila. Son 743 688 casos. Arma además 15 778 pilas como dice la prueba y revisa cada transición. El [registro](control_punto_aislado.log) no tiene fallas.

**Pregunta G1 (punto de grado 1; datos, sin prueba).** Sea $z$ un punto que está en una sola terna. ¿Todo último punto bueno del sistema sin $z$ es un último punto bueno del sistema entero? El control responde que sí en todos los sistemas rotulados de 5 a 8 puntos: 439 053 pares de sistema y punto, con la pila de un lado y con la de dominancia. De esos pares, 424 368 son de 8 puntos. Una muestra sin control de 100 000 sistemas de 9 puntos y 60 000 de 10 puntos tampoco dio excepciones, con la pila de un lado. Con un punto de grado 2 es falso. Con 7 puntos hay 63 excepciones de un lado y 90 de dominancia, sobre 19 845 pares. Con 8 puntos hay 144 y 648, sobre 949 200 pares. Una respuesta afirmativa reduciría T3-D, en la forma de un lado, a sistemas donde todo punto está en dos ternas o más.

*Forma pura de G1.* El punto $f$ no es letra de ninguna palabra y su peso no interviene (§3). El orden con último punto $f$ es entonces el orden puro del sistema con $f$ rotulado como el más pesado. La Pregunta G1 equivale a esta. Sea $z$ un punto de grado 1, distinto del más pesado. Si el orden puro del sistema sin $z$ admite pila, ¿la admite el del sistema entero? Dicho al revés: quitar $z$ no arregla un sistema malo. Con grado 0, eso es el corolario del Hecho 6. Con el punto más pesado en lugar de $z$, es la consecuencia 3 del Hecho 8.

**Recorrido directo con 9 puntos.** El [control de G1](control_g1_nueve.py) recorrió todos los sistemas de ternas rotulados de 9 puntos con algún punto de grado 1. Para cada uno de esos puntos comparó los últimos puntos buenos del sistema sin el punto y del sistema entero. Se usó la pila de un lado. El [registro](control_g1_nueve.log) da 13 759 459 sistemas y 25 726 932 pares de sistema y punto. En ninguno se perdió un último punto bueno. El cálculo prescinde de cualquier lista previa de fallas.

Datos de 9 y 10 puntos, en la forma pura y con la pila de un lado. El [control](control_g1_listas.py) lee la lista de 9 puntos del control previo. Sus 1920 sistemas sin pila tienen 114 pares de sistema y punto de grado 1 distinto del más pesado. En los 114, el sistema sin el punto tampoco admite pila. Con 10 puntos, el control recorre los 64 678 sistemas de la Proposición 3. Tienen 5760 pares así y en todos pasa lo mismo. Este segundo control para 9 puntos supone completa la lista. La comprobación directa de G1 es independiente de esa hipótesis. Con 10 puntos solo puede fallar en un sistema malo mínimo, y no se conoce ninguno. Actualización del 20 de diciembre: no hay ninguno ([Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md)). G1 tiene respuesta afirmativa en todo sistema de hasta 10 puntos. Con grado 2, quitar el punto arregla el sistema en 2832 de 2949 pares de 9 puntos y en 42 658 de 58 840 pares de 10 puntos. El [registro](control_g1_listas.log) da las cifras.

Intento de prueba de G1 y su obstrucción. Sean $a$ y $b$ los otros dos puntos de la terna de $z$, con $a$ antes que $b$ en el orden. Si $z$ va antes que $b$, la palabra de $b$ gana la pareja $\{z,a\}$. La construcción del Hecho 6 sirve entonces si el sistema sin $z$ tiene una pila con la letra $a$ primera en la disposición de $b$: el bloque $\{z,a\}$ va primero y lo demás no cambia. Esa pila no existe siempre. Ejemplo de una exploración sin control: en el sistema $013\ 025\ 046\ 156\ 236\ 345$, ninguna pila del orden puro tiene la letra $3$ primera en la disposición del centro $4$. Si $z$ va después de $a$ y de $b$, la palabra de $z$ tiene la pareja $\{a,b\}$ y la construcción pide más todavía. Los datos dicen que G1 vale igual. Una prueba debe mover más de una disposición.

**Precisión del 19 de diciembre.** En el ejemplo anterior, el par $34$ ya está en la terna $345$. La falta de una punta en esa pila no da por sí sola un ejemplo de inserción legal por ese par. [Hilos simultáneos, §4](HILOS_SIMULTANEOS.md) da un ejemplo con el par libre $37$ para el que ninguna punta sirve. En §§1 a 3 trata varias inserciones a la vez si los pares admiten hilos en una misma pila.

**Hecho 7 (hilos).** Agregado del 19 de diciembre. Es el Hecho 6 con más libertad para la letra $z$. Sea $S$ un sistema de ternas con un orden de inserción $\sigma$ y una pila de un lado, con disposiciones $D_c$. Agregamos un punto aislado $z$. Lo insertamos primero, o en el medio con más peso que todos los puntos anteriores. Sean $c_2,c_3,\dots,c_m$ los centros posteriores a $z$, en orden.

Un *hilo* es una lista $Q_2,\dots,Q_m$. Cada $Q_j$ es un prefijo de $D_{c_j}$; el prefijo vacío y el total valen. Se pide que $Q_{j+1}$ sirva a $Q_j$ en la transición de $c_j$ a $c_{j+1}$, con (i) o con (ii). El prefijo vacío sirve al vacío.

Para todo hilo, el orden nuevo admite esta pila de un lado.

- Disposición de $z$, si $z$ no va primero: las letras en el orden de $D_{c_2}$, con cada pareja partida en dos, en cualquier orden.
- Disposición de $c_j$: la de $S$, con la letra $z$ puesta justo después de $Q_j$.
- Las demás disposiciones no cambian.

Vale igual con la pila de dominancia, si el hilo es de dominancia: $Q_j\preceq Q_{j+1}\preceq Q_j\cup\{c_j\}$. El hilo de prefijos vacíos da el Hecho 4 y el caso (c) del Hecho 6. El hilo de prefijos totales pone $z$ al final de cada disposición.

*Prueba.* Un servidor de un prefijo $P$ tiene $|P|$ o $|P|+1$ letras. Los prefijos de una disposición están encajados: el de menos letras está contenido en el otro.

Transición de $c_j$ a $c_{j+1}$, con centro anterior $c_j\ne z$. Los prefijos viejos son de dos tipos: $P$ sin $z$, con $P\subseteq Q_j$, y $P\cup\{z\}$, con $P\supseteq Q_j$. Los nuevos son $V$ sin $z$, con $V\subseteq Q_{j+1}$, y $V\cup\{z\}$, con $V\supseteq Q_{j+1}$.

- $P\subsetneq Q_j$. Su servidor $V$ en $S$ tiene a lo sumo $|P|+1\le|Q_j|\le|Q_{j+1}|$ letras. Entonces $V\subseteq Q_{j+1}$ y $V$ es prefijo nuevo. Lo sirve igual.
- $P=Q_j$, sin $z$. Lo sirve $Q_{j+1}$.
- $P=Q_j$, con $z$. Lo sirve $Q_{j+1}\cup\{z\}$: agregar $z$ a los dos lados conserva (i) y (ii).
- $P\supsetneq Q_j$, con $z$. Su servidor $V$ en $S$ tiene al menos $|P|\ge|Q_j|+1\ge|Q_{j+1}|$ letras. Entonces $V\supseteq Q_{j+1}$ y $V\cup\{z\}$ es prefijo nuevo. Lo sirve, por la misma razón.

Transición de $z$ a $c_2$, con centro anterior $z$. Sea $V$ un prefijo de $D_{c_2}$ y $[u\,u']$ la pareja que lo sigue, con $u$ la letra que va primero al partirla. Los prefijos viejos son $V$ y $V\cup\{u\}$.

- $V\subseteq Q_2$. Lo sirve $V$, con (i).
- $V\supseteq Q_2$. Lo sirve $V\cup\{z\}$, con (ii).
- $V\cup\{u\}$ con $V\cup\{u,u'\}\subseteq Q_2$. Lo sirve $V\cup\{u,u'\}$, con (ii): $V\cup\{u,u'\}\preceq V\cup\{u,z\}$ porque $u'\le z$.
- $V\cup\{u\}$ con $V\supseteq Q_2$. Lo sirve $V\cup\{z\}$, con (i): $V\cup\{u\}\preceq V\cup\{z\}$ porque $u\le z$.

No hay más casos: $V\cup\{u,u'\}$ es el prefijo que sigue a $V$. La transición del centro anterior a $z$ usa los servidores viejos, como en el Hecho 6. Si $z$ va primero, la palabra del primer centro es la letra $z$ sola y el hilo arranca en el prefijo vacío. Con la dominancia, cada servidor de arriba cumple las dos desigualdades: es la cuenta del Hecho 6. $\square$

**Proposición 4 (un caso de la Pregunta G1, a mano).** Sea $z$ un punto de grado 1, con terna $\{z,a,b\}$. Sea $\sigma$ un orden de inserción de $S$ en el que $a$ va antes que $z$, $b$ es el centro siguiente a $z$ y $z$ pesa más que todos los puntos anteriores. Si el sistema sin $z$ tiene pila de un lado para $\sigma$ sin $z$, el sistema entero tiene pila de un lado para $\sigma$. Vale igual con la pila de dominancia.

En el orden por peso con último punto $f$ hay dos situaciones así. Una: $b$ es el punto que sigue a $z$ en peso, entre los distintos de $f$, y $a\ne f$ es más liviano que $z$. Otra: $b=f$ y $z$ es el más pesado de los demás.

*Prueba.* Sean $D_c$ las disposiciones de la pila del sistema sin $z$. La letra $a$ es suelta en $D_b$: $a$ y $b$ no son colineales sin $z$.

- Disposición de $z$: $D_b$ con cada pareja partida.
- Disposición de $b$: $D_b$ con la pareja $[z\,a]$ en el lugar de la letra $a$.
- Sea $A$ el primer prefijo de $D_b$ que contiene $a$. Sea $Q$ un servidor de $A$ en la disposición del centro siguiente a $b$. Desde ahí, $z$ sigue un hilo que arranca en $Q$, como en el Hecho 7.

Transición de $z$ a $b$. Los prefijos nuevos son $V$, si $a\notin V$, y $V\cup\{z\}$, si $a\in V$. Los viejos son $V$ y $V\cup\{u\}$, como en el Hecho 7. Si $a\notin V$: a $V$ lo sirve $V$, y a $V\cup\{u\}$ lo sirve $V\cup\{u,u'\}$, que no contiene $a$. Si $a\in V$: a $V$ y a $V\cup\{u\}$ los sirve $V\cup\{z\}$. Son las cuentas del Hecho 7. Si $b$ es el último centro, la prueba termina acá.

Transición de $b$ al centro siguiente. Los prefijos viejos son $V$, con $V\subsetneq A$, y $V\cup\{z\}$, con $V\supseteq A$. Es la transición del Hecho 7 con $A$ en el lugar de $Q_j$, salvo que $A$ aparece solo con $z$. Las mismas cuentas valen. Las transiciones posteriores son las del Hecho 7. $\square$

*Lectura.* La Proposición 4 no cierra la Pregunta G1. Cuando hay centros entre $z$ y $b$, el hilo debe llegar a $b$ con $z$ pegada a la letra $a$. Eso pide un prefijo con dos servidores a la vez, uno a cada lado de $a$. No toda pila los tiene. Es la obstrucción de esta construcción, no de la pregunta. El [control](control_hilos.py) arma 61 026 pilas con hilos al azar y 29 370 pilas de la Proposición 4, y revisa cada transición. El [registro](control_hilos.log) no tiene fallas.

**Hecho 8 (Lema F′ con dominancia).** Agregado del 19 de diciembre. Es el Lema F′ de [dos núcleos](DOS_NUCLEOS.md), §7, con la transición de dominancia en lugar de la compatibilidad con pesos. Las disposiciones son las de esa prueba. Supongamos rectas de tres puntos. Sean $g$ y $c$ centros seguidos de un orden de inserción cualquiera. Supongamos que la palabra de $c$ tiene a lo sumo una pareja. Si esa pareja no contiene a $g$, supongamos que alguna de sus dos letras es más liviana que $g$. Entonces toda disposición $B$ de la palabra de $g$ tiene una disposición $A$ de la palabra de $c$ con transición de dominancia. En particular, la transición es de un lado.

*Prueba.* Las letras de la palabra de $c$ son las de $B$ y la letra $g$. *Partir* $B$ es escribir sus letras como sueltas, bloque por bloque. El orden dentro de cada bloque es cualquiera. Todo prefijo de $B$ es prefijo de $B$ partida. Sea $P$ un prefijo de $B$.

Sin pareja. Es la construcción del Hecho 6 (b). $A$ es $B$ partida, con $g$ al final. $P$ es prefijo de $A$. Sirve $V=P$: vale $P\preceq P\preceq P\cup\{g\}$.

Pareja $\{x,g\}$. $A$ es $B$ partida, con la pareja $[x\,g]$ en el lugar de $x$. Si $x\notin P$, $P$ es prefijo de $A$ y sirve $V=P$. Si $x\in P$, $P\cup\{g\}$ es prefijo de $A$. Sirve $V=P\cup\{g\}$: vale $P\preceq P\cup\{g\}$.

Pareja $\{x,y\}$ sin $g$. Las letras $x$ e $y$ están en bloques distintos de $B$. Si no, $\{x,y,g\}$ y $\{x,y,c\}$ serían dos rectas con dos puntos comunes. Sea $x$ la letra del bloque anterior. Si $P$ no contiene a $x$, tampoco contiene a $y$.

- Caso $y<g$. $A$ es $B$ partida, con la pareja $[x\,y]$ en el lugar de $x$, sin $y$ en su lugar viejo, y con $g$ al final. Si $P$ no contiene a $x$, o contiene a $x$ y a $y$, $P$ es prefijo de $A$ y sirve $V=P$. Si $P$ contiene a $x$ y no a $y$, $P\cup\{y\}$ es prefijo de $A$. Sirve $V=P\cup\{y\}$. Vale $P\preceq V$. Vale $V\preceq P\cup\{g\}$ porque $y<g$.
- Caso $y>g$. Por hipótesis, $x<g$. $A$ es $B$ partida, con $g$ en el lugar de $x$ y la pareja $[x\,y]$ en el lugar de $y$. Si $P$ no contiene a $x$, $P$ es prefijo de $A$ y sirve $V=P$. Si $P$ contiene a $x$ y no a $y$, $V=(P\setminus\{x\})\cup\{g\}$ es prefijo de $A$. Vale $P\preceq V$ porque $x<g$. Vale $V\preceq P\cup\{g\}$ porque $V\subseteq P\cup\{g\}$. Si $P$ contiene a $x$ y a $y$, $P\cup\{g\}$ es prefijo de $A$ y sirve. $\square$

La hipótesis de peso es exacta para la dominancia. Si las dos letras de la pareja son más pesadas que $g$, ninguna $A$ sirve: es el corolario de [pegados y dominancia](PEGADOS_Y_DOMINANCIA.md), §6. Ejemplo: la terna $123$ con el orden $1,2,0,3$. Ahí $g=0$ y la palabra de $c=3$ tiene la pareja $[2\,1]$ y la suelta $0$. Las disposiciones $B=1\;2$ y $B=2\;1$ no tienen ninguna $A$, ni siquiera de un lado.

Con dos parejas el enunciado falla. Ejemplo: las ternas $014$ y $234$ con el orden puro. La palabra de $4$ tiene las parejas $[1\,0]$ y $[3\,2]$. La disposición $B=0\;2\;1$ de la palabra de $3$ no tiene ninguna $A$. El prefijo $\{0\}$ obliga a $A=[1\,0]\,[3\,2]$. Entonces el prefijo $\{2,0\}$ no tiene servidor. El sistema admite pila con otra disposición $B$. Agregado del 20 de diciembre: cambiar solo $B$ tampoco alcanza siempre. Un lema de dos pasos con dos parejas es falso desde 8 puntos ([Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7). El Lema P de esa nota dice cuándo alcanza un paso con dos parejas: siempre que no estén separadas por peso. Vale para la pila de un lado.

*Consecuencias.* Fijemos un orden por peso, puro o con último punto $f$. Ahí el centro anterior es la letra más pesada de cada palabra. La hipótesis de peso vale sola. Las cuatro valen con la pila de un lado y con la de dominancia.

1. Si la cima de un prefijo del orden puro está en a lo sumo una terna del prefijo y el prefijo anterior admite pila, el prefijo admite pila. Las transiciones anteriores no cambian.
2. La cima de un primer prefijo malo está en dos ternas o más del prefijo. Es una respuesta parcial a la Pregunta de paridad (§8), que pide la cima llena.
3. Quitar el punto más pesado de un sistema malo deja un sistema malo, si ese punto está en a lo sumo una terna. Es el análogo de la forma pura de G1 para el punto más pesado, caso que G1 excluye.
4. Si $f$ está en a lo sumo una terna, $f$ es un último punto bueno si y solo si el orden por peso de los demás puntos admite pila. El «solo si» es la restricción de una pila a un prefijo del orden.

*Lectura.* El Hecho 8 implica el Lema F′. Se rotula por peso, con $g$ arriba en los empates. Una transición de dominancia es anidada con todo peso compatible con los rótulos (PEGADOS, §6). El Lema F′ no da la dominancia. Las consecuencias 1 y 4 son la Consecuencia del Lema F de [último punto libre](ULTIMO_PUNTO_LIBRE.md), §3, en el modelo de dominancia. El [control](control_cima_una_pareja.py) arma la disposición $A$ para toda disposición $B$ en los sistemas de 5 a 7 puntos con la cima en a lo sumo una terna. Son 142 920 disposiciones. Revisa 20 000 órdenes al azar con la hipótesis de peso; en 2166 la segunda letra es más pesada que $g$. Revisa los dos ejemplos. Comprueba la consecuencia 1 en los sistemas de hasta 8 puntos. El [registro](control_cima_una_pareja.log) no tiene fallas.

**Corolarios C y D con dominancia.** Agregado del 19 de diciembre. Un punto *cierra* una terna si es el último de sus tres puntos en el orden de inserción. Sea $p_1,\dots,p_m$ un orden de inserción de un sistema de ternas rotulado. Supongamos que cada punto cierra a lo sumo una terna. Supongamos además: si $p_i$ cierra $\{x,y,p_i\}$, entonces $p_{i-1}$ es $x$ o $y$, o es más pesado que $x$ o que $y$. Entonces el orden admite pila de dominancia.

*Prueba.* Es la del Corolario C de DOS_NUCLEOS, §7, con el Hecho 8 en lugar del Lema F′. La palabra de $p_1$ es vacía y la de $p_2$ tiene una letra. Cada palabra posterior tiene a lo sumo una pareja: la terna que cierra su centro. El Hecho 8 da cada transición. $\square$

Un sistema de ternas es *acíclico* si su grafo de incidencia entre puntos y ternas no tiene ciclos. El orden de la prueba del Corolario D de DOS_NUCLEOS no depende de los rótulos. En él, cada punto cierra a lo sumo una terna y su centro anterior está en ella. Entonces todo sistema de ternas acíclico admite pila de dominancia, con todo rotulado. La Pregunta B₃ de [pegados y dominancia](PEGADOS_Y_DOMINANCIA.md), §6, tiene respuesta afirmativa en los sistemas acíclicos. En particular sale el Corolario D: se rotula por peso y la pila de dominancia es anidada con esos pesos.

Contexto. El caso acíclico del objetivo final ya estaba cubierto por otra vía. El Teorema F de la [nota de arreglos](../../avances-2026-11-29/arreglos/RESULTADO.md) realiza todo bosque de ternas como arreglo en posición general. Su Corolario F da la O-sucesión pura con todo peso. No habla de pilas. Lo nuevo acá es la pila de dominancia. El [control](control_aciclicos_dominancia.py) arma esa pila en 6000 sistemas acíclicos de 6 a 12 puntos, con el orden del Corolario D. En los 2602 de hasta 8 puntos busca además la pila sin la construcción. El [registro](control_aciclicos_dominancia.log) no tiene fallas.

**Proposición 5 (otro caso de la Pregunta G1, a mano).** Agregado del 19 de diciembre. Es el espejo de la Proposición 4: allá $b$ es el centro siguiente a $z$; acá es el anterior. El enunciado y la prueba son de un subagente de exploración. Sea $z$ un punto de grado 1, con terna $\{z,a,b\}$. Sea $\sigma$ un orden de inserción de $S$ con tres condiciones. El punto $a$ va antes que $b$, y $z$ es el punto siguiente a $b$. El punto $z$ es más pesado que todos los puntos anteriores. La palabra de $b$ no tiene parejas. Entonces toda pila de un lado de $S\setminus z$ para $\sigma$ sin $z$ se extiende a una pila de un lado de $S$ para $\sigma$. La extensión conserva las disposiciones de los centros anteriores a $z$. En las posteriores solo agrega la letra $z$. Vale igual con la pila de dominancia: los servidores $U_j$ y los del hilo se eligen de dominancia.

*Prueba.* Sea $B=s_1\,s_2\cdots s_m$ la disposición de $b$. Todas sus letras son sueltas. Sea $S_j=\{s_1,\dots,s_j\}$ y sea $a=s_\alpha$. La disposición de $z$ es $B$ con la pareja $[a\,b]$ en el lugar de $a$. Sus prefijos son $S_j$ con $j<\alpha$ y $S_j\cup\{b\}$ con $j\ge\alpha$. La transición de $b$ a $z$ es el caso «pareja $\{x,g\}$» del Hecho 8.

Si $z$ es el último punto, la prueba termina ahí. Si no, sea $c$ el centro siguiente y $A$ su disposición en la pila dada. Para cada $j$, sea $U_j$ un prefijo de $A$ que sirve a $S_j$ en esa pila, con centro anterior $b$. Sea $Q=U_\alpha$. La disposición nueva de $c$ es $A$ con la letra $z$ justo después de $Q$. La letra $z$ es suelta ahí: su única terna no contiene a $c$. Los prefijos nuevos son los prefijos de $A$ contenidos en $Q$ y los conjuntos $V\cup\{z\}$, con $V$ prefijo de $A$ que contiene a $Q$. El centro anterior es ahora $z$. Los prefijos de $A$ están encajados: el de menos letras está contenido en el otro.

- Prefijo viejo $S_j$ con $j<\alpha$. Vale $|U_j|\le j+1\le\alpha\le|Q|$. Entonces $U_j\subseteq Q$ y $U_j$ es prefijo nuevo. Si $U_j$ servía con (i), sirve igual. Si servía con (ii), vale $U_j\preceq S_j\cup\{b\}\preceq S_j\cup\{z\}$, porque $b<z$.
- Prefijo viejo $S_j\cup\{b\}$ con $j\ge\alpha$. Vale $U_j\supseteq Q$: si $j=\alpha$, $U_j=Q$; si $j>\alpha$, $|U_j|\ge j\ge\alpha+1\ge|Q|$. Entonces $U_j\cup\{z\}$ es prefijo nuevo. Si $U_j$ servía con (i), vale $S_j\cup\{b\}\preceq U_j\cup\{z\}$ con tamaños iguales, porque $b<z$. Si servía con (ii), vale $U_j\cup\{z\}\preceq S_j\cup\{b\}\cup\{z\}$ con una letra más.

Si $c$ es el último centro, la prueba termina en la transición de $z$ a $c$. Si no, desde $c$ la letra $z$ es suelta en toda palabra, porque $a$ y $b$ van antes que $z$. Elegimos un hilo $Q_2=Q,Q_3,\dots$ de servidores de la pila dada. Las transiciones posteriores cumplen las cuentas del Hecho 7 con centro anterior distinto de $z$. Esas cuentas solo usan que $z$ es suelta. $\square$

*Lectura.* En el orden por peso con último punto $f$, la hipótesis dice tres cosas. El punto $a$ es distinto de $f$ y más liviano que $b$. El punto $z$ es el siguiente a $b$ entre los distintos de $f$. El punto $b$ no está en ninguna terna con dos puntos más livianos distintos de $f$. La hipótesis sin parejas es de la construcción: con parejas en la palabra de $b$, la disposición de $z$ tiene prefijos a mitad de pareja, y la pila dada no dice nada de ellos. La Proposición 5 tampoco cierra la Pregunta G1. El [control](control_prop_cinco.py) arma la pila de la prueba en 405 664 casos de sistemas de 5 a 8 puntos, con los dos tipos de pila. El [registro](control_prop_cinco.log) no tiene fallas.

**Proposición 2 (asistida por cómputo).** Sea un sistema de ternas rotulado de hasta 10 puntos. Si su punto más liviano no está en ninguna terna, el orden por peso puro admite pila de un lado.

*Prueba.* Quitamos el punto más liviano. Queda un sistema rotulado $S'$ de hasta 9 puntos. Si $S'$ tiene pila de un lado en el orden puro, vale el Hecho 4. Supongamos que no la tiene. Con 1 o 2 puntos no hay ternas y eso no pasa. Con 3 a 7 puntos, el control recorre todos los sistemas rotulados: los únicos sin pila son los seis de 7 puntos de la lista de abajo. Con 8 y 9 puntos, $S'$ está en las listas del control previo, porque no tiene pila de dominancia en el orden puro. El control halla 15 y 1920 sistemas así. En cada uno de los 6, 15 y 1920 sistemas, el control arma la pila de un lado del sistema con el punto agregado. $\square$

Con 9 y 10 puntos también depende de las listas del control previo.

Por el Lema 1, en esos sistemas el orden por peso puro admite pila anidada con todo peso casi igual compatible.

**Datos del control.**

- Plano de Fano, 30 rotulados, orden por peso puro. Con pila de dominancia: 22. Con pila de un lado: 27. Con pila D: 27. Los tres sin pila son $013\,024\,056\,125\,146\,236\,345$, $014\,023\,056\,125\,136\,246\,345$ y el del §5. Todo rotulado tiene al menos 5 últimos puntos buenos. El 22 ya está en PEGADOS_Y_DOMINANCIA, §9. El 27 y el mínimo de 5 ya están en R3B, §13, y en CSP, §5, para la pila D. Lo nuevo es que la pila de un lado da las mismas cifras.
- Sistemas rotulados de 3 a 7 puntos: 2, 5, 26, 271 y 5596. Solo 6, de 7 puntos, no tienen pila de un lado en el orden puro. Son los tres planos malos y los mismos sin la recta contenida en $\{0,1,2,3\}$. Cada uno tiene 6 últimos puntos buenos. Coincide con R3B, §13: 576 órdenes de rangos, que son $3\cdot168+3\cdot24$.
- Listas de 7, 8 y 9 puntos del control previo: 14, 97 y 12 651 sistemas. Contamos los últimos puntos con pila de un lado. En la lista de 7 puntos: 5 en 2 sistemas, 6 en 6 y 7 en 6. En la de 8: 7 en 45 y 8 en 52. En la de 9: 7 en 262, 8 en 2274 y 9 en 10 115. Con la pila D las cuentas son las mismas.
- Sin pila de un lado en el orden puro: 6, 15 y 1920 sistemas rotulados de 7, 8 y 9 puntos. Con la pila D son los mismos. En el lenguaje de R3B: el primer centro de rango $0$ falla en esos y solo en esos.
- Primer prefijo malo. En cada uno de esos sistemas miramos el primer prefijo $\{0,\dots,k-1\}$ sin pila de un lado en su orden puro. Con 7 y 8 puntos tiene siempre 7 puntos. Con 9 puntos tiene 7 puntos en 246 sistemas y 9 puntos en 1674. Ninguno tiene 8 puntos. Los últimos puntos que fallan son exactamente los de fuera de ese prefijo. Si el prefijo es todo el sistema, falla solo el más pesado. Los de fuera fallan por el Lema A de ULTIMO_PUNTO_LIBRE. El dato nuevo es que no falla ningún otro.
- Dos planos de Fano malos apilados: uno en los rótulos $0$ a $6$ y otro en $7$ a $13$. Son 9 casos, con los tres rotulados malos. Los últimos puntos buenos son exactamente $0,\dots,6$. Con un punto aislado más liviano, el orden puro de los 15 puntos tiene pila de un lado.

**Lectura de los datos.** DOS_NUCLEOS refuta la Conjetura P con dos núcleos malos a escalas separadas. Ahí los puntos livianos no ayudan al núcleo pesado: es el Lema H de esa nota. Con pesos casi iguales pasa lo contrario: los puntos livianos arreglan el núcleo pesado. Alcanza con mover un punto del núcleo liviano. Por eso ese contraejemplo no toca a T3 casi igual.

## 7. El invariante de punta no alcanza

La prueba de REGIMEN_LEXICOGRAFICO mantiene la letra más pesada en el primer bloque o en el último. Fuera de ese régimen el invariante no alcanza. R3B, §6, ya decía algo parecido para pesos numéricos y la regla Pa. El ejemplo que sigue es exacto y sin pesos.

**Ejemplo.** Sea el plano de Fano $013$, $025$, $046$, $124$, $156$, $236$, $345$ en el orden puro. El control lista todas sus pilas de un lado: son 16. En todas, la palabra del centro $5$ tiene a su letra más pesada, el $4$, en el bloque del medio: $1\,[4\,3]\,[2\,0]$ o su inversa. Con la pila D pasa lo mismo.

La razón es la del §5. Una disposición hace dos papeles. Como nueva, le conviene tener puntas pesadas. Como vieja, le conviene tener puntas livianas. En el régimen lexicográfico alcanza con mirar la letra más pesada. Con sumas hay que equilibrar las dos puntas.

## 8. Preguntas, exploración y obstrucciones

**T3-D (R3B, §10).** Todo sistema de ternas rotulado admite una pila D en el orden por peso con algún último punto. Sigue abierta. Vale hasta 9 puntos. En la forma de un lado vale hasta 10 puntos: [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §5 (20 de diciembre). Daría la Conjetura P con todo peso casi igual. Con 11 puntos también vale en la forma de un lado, según la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §5.

**Pregunta Z (nueva).** Si el punto más liviano no está en ninguna terna, ¿el orden por peso puro admite pila de un lado? La Proposición 2 responde que sí hasta 10 puntos. Los planos apilados del §6 dan nueve casos con 15 puntos. La pregunta no tiene sentido para la dominancia de PEGADOS_Y_DOMINANCIA: por el Lema S de esa nota, quitar el punto más liviano conserva esa pila.

**Conjetura M (nueva, con datos; agregada después de la segunda ronda).** Sea $S$ un sistema de ternas rotulado de $n$ puntos. Supongamos que su orden por peso puro no admite pila de un lado. Sea $k$ el tamaño de su primer prefijo malo (§6). Entonces el orden por peso con último punto $f$ admite pila de un lado si y solo si $f<\min(k,\,n-1)$.

**Refutada con 11 puntos (20 de diciembre).** El sistema `018 348 129 369 479 589 09a 13a 28a 45a 67a` es malo mínimo, con $k=n=11$. La conjetura predice pila con todo último punto $f<10$. El orden con último punto 9 no admite pila de un lado. Lo comprueban el control de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §2, con la búsqueda de esta nota, y la búsqueda directa de su revisor. Según la lista completa de 11 puntos de esa nota, la conjetura falla en 59 762 de 288 902 222 casos. En todos, $k=11$ y el sistema $S^{f\uparrow}$ es otra vez malo mínimo. El caso $f=0$ no falla nunca: M0 y la regla de dos candidatos siguen en pie hasta 11 puntos. Los datos de abajo, hasta 10 puntos y por muestra, siguen siendo ciertos. La muestra no alcanzó: las fallas son una de cada 363 sistemas malos mínimos de 11 puntos.

En palabras: fallan los puntos de fuera del primer prefijo malo. Si el prefijo es todo el sistema, falla solo el más pesado.

- La mitad «solo si» está probada. Una pila de un orden contiene una pila de cada prefijo de ese orden. Si $f\ge k$, el orden empieza con el orden puro del prefijo malo. Si $k=n$ y $f=n-1$, el orden es el orden puro. Es el argumento del Lema A de ULTIMO_PUNTO_LIBRE.
- La mitad «si» es la conjetura. No tiene prueba.

*Datos.*

- Asistido por cómputo: vale en todo sistema rotulado de hasta 9 puntos. Son los 6, 15 y 1920 sistemas del §6. Con 8 y 9 puntos depende de las listas del control previo. Actualización del 20 de diciembre: vale hasta 10 puntos, por la Proposición 3 y la Proposición C10.
- Asistido por cómputo: vale en todo sistema de 10 puntos cuyo primer prefijo malo tiene menos de 10 puntos. Es la Proposición 3, más abajo.
- Muestra con control: [control_conjetura_m.py](control_conjetura_m.py) y su [registro](control_conjetura_m.log). Sortea 20 000 sistemas de 10 a 12 puntos. En 7392 el orden puro no tiene pila de un lado. El primer prefijo malo tiene 7 puntos en 3714, 9 puntos en 3676 y 11 puntos en 2. Los 7392 cumplen la conjetura.
- Los planos apilados del §6, con 14 puntos, también la cumplen: ahí $k=7$.
- Exploración sin control: otro sorteo, de 15 minutos, dio unos 42 000 sistemas de 10 a 12 puntos sin pila en el orden puro. Todos la cumplen. Nueve tienen un primer prefijo malo de 11 puntos.

El sorteo no es uniforme. Parte de los sistemas malos de 7 y de 9 puntos. Les agrega puntos más pesados, o puntos de rango al azar, con ternas nuevas. Agrega sistemas al azar. Un sistema al azar casi nunca es malo.

*Consecuencias, si la conjetura vale.* Usan solo el caso $f=0$. Lo llamamos M0: si el orden puro no admite pila de un lado, el orden con el punto más liviano al final la admite.

1. M0 da T3-D, en la forma de un lado, con una regla de dos candidatos: el punto más pesado al final; si no hay pila, el más liviano al final. Por el Hecho 3 da T3-D. Por el Lema 1 da pila anidada con todo peso casi igual compatible.
2. M0 responde que sí a la Pregunta Z. Da más: si el orden puro de $S$ falla, el orden puro de $S$ sin su punto más liviano no falla. *Prueba.* Por M0, el orden $1,2,\dots,n-1,0$ admite pila de un lado. Sus primeros $n-1$ puntos son el orden puro de $S$ sin el punto $0$, con los rótulos bajados en 1. La relación $\preceq$ solo depende del orden de los rótulos. Para la Pregunta Z, sea $0$ un punto sin ternas. Si el orden puro de $S$ fallara, el de $S$ sin $0$ tendría pila. El Hecho 4 daría una pila del orden puro de $S$. Es absurdo. $\square$

3. La conjetura completa da más. Sea $T$ un sistema sin pila de un lado en el orden puro, con primer prefijo malo de $k$ puntos. Agregamos un punto nuevo de rango $f<k$, con ternas nuevas que pasan todas por el punto nuevo. Los rótulos de $T$ desde $f$ suben en 1. Entonces el sistema nuevo $S$ admite pila de un lado en el orden puro. *Prueba.* Supongamos que no. Sea $k_S$ el tamaño del primer prefijo malo de $S$. Los prefijos de $S$ de hasta $f$ puntos son prefijos de $T$ con menos de $k$ puntos: tienen pila. Luego $k_S>f$. El punto nuevo no es el más pesado de $S$, porque $T$ tiene un punto de rango $k-1\ge f$. Por la conjetura, el orden de $S$ con el punto nuevo al final admite pila. Sus primeros puntos son el orden puro de $T$, con los rótulos corridos. La relación $\preceq$ solo depende del orden de los rótulos. Es absurdo. $\square$

En palabras: un punto nuevo dentro del primer prefijo malo arreglaría el sistema, con cualquier juego de ternas por ese punto. Es lo contrario de DOS_NUCLEOS, donde los puntos de otra escala no ayudan. Vale cuando $S$ tiene hasta 9 puntos, porque la conjetura vale ahí.

*Observación (el rango del último punto no cuenta).* En la dominancia de un lado, una transición depende de las letras, de los bloques y del centro anterior. No depende del rango del centro nuevo. Entonces el orden con último punto $f$ admite pila de un lado si y solo si la admite el orden puro del sistema $S^{f\uparrow}$: el mismo sistema, con $f$ subido al rango más alto. La Conjetura M dice cuáles $S^{f\uparrow}$ tienen pila en el orden puro.

*Antecedentes.* La conjetura es la forma de un lado de un patrón que ya estaba, con pesos generales, en ULTIMO_PUNTO_LIBRE, §4.

- Parte 2 de esa nota: con $T_2$ malo en los siete puntos más livianos y puntos pesados aislados, «los últimos puntos válidos fueron exactamente los siete de $T_2$». Con ternas al azar, «los siete puntos de $T_2$ sirvieron siempre»: 950 y 28 500 casos.
- Después de su Parte 7: en tres núcleos malos de 11 puntos, «todo punto distinto del más pesado es un último punto válido».
- Con pesos generales el patrón se rompe con 14 puntos: ningún último punto sirve (DOS_NUCLEOS). La regla estrella de esa nota es la regla análoga a la de dos candidatos, y falla ahí.
- La misma Parte 2 trae el antecedente de la Pregunta Z: «el punto liviano extra da una letra suelta a cada palabra, y esa letra parece reparar el encadenamiento».
- R3B, §13, lee en sus certificados la regla R9: el primer centro de Pa; si no tiene pila D, el más liviano; si tampoco, el segundo más liviano. El primer centro de Pa es el tercer punto de la recta de los dos más pesados. No es el más pesado. R9 y la regla de dos candidatos difieren en el primer candidato.
- R3B, §11: cuando Pa falla con 9 puntos, el más liviano sirvió en 2952 órdenes y el segundo más liviano en los otros 252. En esos 252 el más liviano falla. M0 pide que ahí sirva el más pesado. El dato completo de 9 puntos de esta nota lo da, con la pila D, que tiene las mismas respuestas (§6): si el más pesado falla, el más liviano sirve. Nadie repitió esos 252 órdenes con el programa de R3B.
- R3B, §13, avisa que ningún rango fijo sirve siempre. La regla de dos candidatos no es un rango fijo: pide decidir si el primer candidato tiene pila. Tampoco es una regla sin búsqueda.

**Proposición 3 (asistida por cómputo; 10 puntos).** Las dos partes hablan de sistemas de ternas rotulados.

- (a) Sea $S$ un sistema de 10 puntos sin pila de un lado en el orden puro. Si su primer prefijo malo tiene menos de 10 puntos, $S$ cumple la Conjetura M.
- (b) Sea $T$ un sistema de 9 puntos sin pila de un lado en el orden puro, con primer prefijo malo de $k$ puntos. Agregamos un punto nuevo de rango $f<k$, con ternas que pasan todas por el punto nuevo. El sistema de 10 puntos que resulta admite pila de un lado en el orden puro.

*Prueba.* (a) Sea $k<10$ el tamaño del primer prefijo malo de $S$. Sea $T$ la restricción de $S$ a sus 9 puntos más livianos. El orden puro de $T$ empieza con el prefijo malo: $T$ no tiene pila y su primer prefijo malo es el mismo. Entonces $T$ es uno de los 1920 sistemas del §6. Las ternas de $S$ que no están en $T$ pasan por el punto $9$. Dos de ellas solo comparten ese punto. Sus otros dos puntos forman pares disjuntos, y ninguno de esos pares está en una terna de $T$. El [control](control_m_diez.py) recorre los 1920 sistemas y, en cada uno, todos los conjuntos de pares libres disjuntos, incluido el vacío. Son 64 678 sistemas de 10 puntos: 15 393 con $k=7$ y 49 285 con $k=9$. En cada uno calcula los últimos puntos con pila de un lado. Son exactamente $0,\dots,k-1$. (b) El control recorre los mismos conjuntos de pares, con el punto nuevo en cada rango $f<k$. Son 551 316 sistemas. Todos tienen pila de un lado en el orden puro. El [registro](control_m_diez.log) tiene las cuentas. $\square$

La prueba depende de que la lista de 9 puntos del control previo esté completa.

**Actualización del 20 de diciembre (10 puntos completos).** [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md) clasifica los 4 392 750 641 sistemas de 10 puntos con otro método. Los sistemas malos son los 64 678 de la parte (a). Ningún sistema de 10 puntos es malo mínimo. La Conjetura M vale entonces en todo sistema de hasta 10 puntos. T3-D, en la forma de un lado, también. Esa nota cuenta 1920 sistemas malos de 9 puntos con dos programas independientes: en el modelo de un lado, la lista de 9 puntos está completa. La *Lectura* que sigue es del 19 de diciembre.

*Lectura.*

- Con 10 puntos, la Conjetura M solo puede fallar en un sistema malo mínimo: uno cuyo primer prefijo malo es todo el sistema. No se conoce ninguno de 10 puntos. Una respuesta afirmativa a la Pregunta de paridad diría que no existen.
- La parte (b) con $f=0$ dice: si un sistema de 10 puntos sin su punto más liviano no tiene pila en el orden puro, el sistema entero sí la tiene. Son 64 678 casos. Los casos sin ternas nuevas dan otra vez la Proposición 2 con 10 puntos.
- T3-D, en la forma de un lado, vale entonces en todo sistema de 10 puntos que no sea malo mínimo. Falta decidir si hay sistemas malos mínimos de 10 puntos y, si los hay, si tienen un último punto bueno.
- El recorrido no es el de todos los sistemas de 10 puntos. En (a) usa los que dan un sistema malo al quitar el punto más pesado. En (b) usa los que lo dan al quitar el punto nuevo, de rango menor que $k$.

**Pregunta de paridad (nueva en el modelo de un lado).** ¿El punto más pesado de un primer prefijo malo está en una terna con cada uno de los demás puntos del prefijo? Es la *cima llena*: la palabra de la cima no tiene letras sueltas. Si es así, todo primer prefijo malo tiene una cantidad impar de puntos: las ternas por la cima cubren a los demás puntos de a dos. La Pregunta Z también tendría respuesta afirmativa: un punto sin ternas es letra suelta de toda cima. Agregado del 20 de diciembre: quitar ternas por la cima conserva los sistemas buenos (Lema C de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §5). Ese lema no responde la pregunta.

- Respuesta parcial, a mano: la cima de un primer prefijo malo está en dos ternas o más del prefijo. Es la consecuencia 2 del Hecho 8 (§6). Agregado del 20 de diciembre: si está en exactamente dos, sus parejas están separadas por peso (Lema P de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7).
- Datos: la cima es llena en los 6 sistemas malos mínimos de 7 puntos y en los 1674 de 9 puntos. Ningún sistema de 8 puntos es malo mínimo. Esos tres datos son completos. Vale en los primeros prefijos malos de 11 puntos hallados: 2 del control y 9 de la exploración. No apareció ningún primer prefijo malo de 10 ni de 12 puntos.
- Actualización del 20 de diciembre: ningún sistema de 10 puntos es malo mínimo ([Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md)). Es un dato completo, con revisión por IA. Ningún primer prefijo malo tiene 8 ni 10 puntos.
- Segunda actualización del 20 de diciembre: los 21 687 827 sistemas malos mínimos de 11 puntos tienen la cima llena ([Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §3). Depende de un solo programa, con revisión por muestra. Ninguna ventana de 12 puntos es mala (§6 de esa nota).
- Exploración sin control: una búsqueda de 25 minutos sorteó unos 70 000 sistemas de 10 y de 12 puntos. Usó sistemas al azar, sistemas malos de 9 y de 11 puntos con un punto más o un punto menos, y partes del sistema de Steiner de 13 puntos. Los primeros prefijos malos tuvieron 7, 9 u 11 puntos. Ninguno tuvo 10 ni 12.
- Con pesos generales la respuesta es no. Es la Conjetura L de ULTIMO_PUNTO_LIBRE, §8, refutada con 10 puntos. Ese ejemplo no sirve acá: con sus rótulos por rango, su orden puro admite pila de un lado. Ahí falla solo el último punto $0$. No hay control en el repositorio para este dato. El revisor lo confirmó con un programa propio.
- La Conjetura L′ de esa nota pide menos: que los dos puntos más pesados de un primer prefijo malo sean colineales. Sigue abierta con pesos generales.

**Pregunta D2 (nueva, del 19 de diciembre).** ¿Todo punto de un sistema malo mínimo está en dos ternas o más? Un sistema es *malo mínimo* si es su propio primer prefijo malo. Para el punto más pesado la respuesta es sí: es la consecuencia 2 del Hecho 8 (§6). Actualización del 20 de diciembre: la respuesta es sí en todo sistema malo mínimo de hasta 11 puntos, según la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md). La Pregunta G1 tiene entonces respuesta afirmativa hasta 11 puntos.

*Reducción (a mano).* Una respuesta afirmativa a D2 da la Pregunta G1 (§6). Sin D2, la Pregunta G1 se reduce a los sistemas malos mínimos. El §6 ya lo decía con datos para 10 puntos. Acá es un enunciado general. Usamos la forma pura de G1. Sea $S$ un sistema malo. Sea $z$ un punto en a lo sumo una terna, distinto del más pesado. Hay que ver que $S\setminus z$ es malo. Sea $U$ el primer prefijo malo de $S$. Es malo mínimo: sus prefijos propios son prefijos de $S$ anteriores al primer prefijo malo. Usamos el Lema A de ULTIMO_PUNTO_LIBRE: una pila se restringe a cada prefijo del orden.

1. Si $z\notin U$, $z$ es más pesado que todo punto de $U$. Los primeros $|U|$ puntos de $S\setminus z$ son los de $U$, con las mismas ternas. Entonces $S\setminus z$ es malo.
2. Si $z$ es el punto más pesado de $U$, está en a lo sumo una terna de $U$. Contradice la consecuencia 2 del Hecho 8. Este caso no ocurre.
3. Si $z\in U$ no está en ninguna terna de $U$ y no es su punto más pesado, $z$ es aislado en $U$. En el orden puro de $U$ va primero, o va en el medio y pesa más que los anteriores. Por el Hecho 6 (a) o (c), una pila de $U\setminus z$ daría una pila de $U$. Entonces $U\setminus z$ es malo. Sus puntos son los primeros $|U|-1$ de $S\setminus z$. Entonces $S\setminus z$ es malo.
4. Queda el caso en que $z$ está en exactamente una terna de $U$ y no es su punto más pesado. Basta probar que $U\setminus z$ es malo: sus puntos son los primeros $|U|-1$ de $S\setminus z$. Es la forma pura de G1 para el sistema malo mínimo $U$. $\square$

Con respuesta afirmativa a D2 no ocurren los casos 3 ni 4.

- Datos. En los 6 sistemas malos mínimos de 7 puntos, el grado mínimo es 2 en tres y 3 en tres. En los 1674 de 9 puntos es 2, 3 o 4: son 1146, 506 y 22 sistemas. En cinco sistemas malos mínimos de 11 puntos de la exploración es 3. Ninguno tiene un punto en menos de dos ternas. Los datos de 7 y de 9 puntos son completos, si la lista del control previo lo es. El [control](control_grado_minimo.py) y su [registro](control_grado_minimo.log) dan las cifras.
- Lectura. Supongamos que la cima de un sistema malo mínimo es llena (Pregunta de paridad). Entonces un punto $z$ de grado 1 tiene su terna $\{z,a,b\}$ por la cima: $b$ es el punto más pesado. La Pregunta de paridad y ese caso de G1 dan G1. La Proposición 4 cubre el subcaso en que $z$ es el segundo punto más pesado.
- Forma equivalente (a mano). D2 equivale a esto. Sea $S$ un sistema de ternas y $z$ un punto de $S$ en a lo sumo una terna. Si el prefijo de los puntos más livianos que $z$, con sus ternas, es bueno, $S$ es bueno. *Prueba.* Supongamos D2. Sea $S$ malo y $U$ su primer prefijo malo. Si $z\in U$, $z$ está en a lo sumo una terna de $U$. Contradice D2. Entonces $z\notin U$. $U$ es un segmento inicial del orden puro. Entonces todo punto de $U$ es más liviano que $z$. El prefijo anterior a $z$ contiene a $U$: es malo por el Lema A. Es la contrarrecíproca de la forma equivalente. Al revés, sea $U$ un sistema malo mínimo con un punto $z$ en a lo sumo una terna. El prefijo de los puntos de $U$ más livianos que $z$ es un prefijo propio de $U$. Es bueno. Por la forma equivalente, $U$ sería bueno. $\square$ Para el punto más pesado, la forma equivalente vale sin D2: es la consecuencia 1 del Hecho 8.
- D2 daría la Pregunta Z. Es la forma equivalente con $z$ igual al punto más liviano. El prefijo anterior es vacío, y el sistema vacío es bueno: no tiene palabras ni transiciones. Da también el caso en que el punto más liviano está en una sola terna.
- Prueba dirigida. Tomamos un sistema malo mínimo y un punto $z$ distinto del más pesado. Quitamos ternas por $z$ hasta dejar una o ninguna. La forma equivalente predice un sistema bueno. Vale en los 235 sistemas que dan los cinco de 11 puntos: es la Parte 3 del control. El revisor comprobó los 24 casos del plano de Fano rotulado del §5.
- Prueba dirigida con 10 puntos. Tomamos cada sistema malo de 9 puntos: son 1920. Insertamos un punto nuevo $z$ dentro de su primer prefijo malo, sin ternas o con una sola terna. La forma equivalente predice un sistema bueno. Vale en los 16 788 sistemas con $z$ aislado y en los 137 097 con $z$ en una terna. Un sistema malo ahí refutaría D2. El [control](control_d2_diez.py) y su [registro](control_d2_diez.log) dan las cifras. Ningún revisor repitió este dato.
- Alcance. D2 no tiene prueba ni intento de prueba. El revisor comprobó los datos solo en el plano de Fano rotulado del §5.

**Hecho 5 (ventana de la letra más liviana).** Sea una transición con centro anterior $g$. Sea $z$ una letra de las dos palabras, más liviana que todas las demás. Sea $P$ un prefijo de la disposición vieja y $V$ un prefijo de la nueva. Escribimos $P'=P\setminus\{z\}$ y $V'=V\setminus\{z\}$.

- Si $z$ está en los dos o en ninguno, $V$ sirve a $P$ exactamente cuando $V'$ y $P'$ cumplen (i) o (ii). Acá $P'$ puede ser vacío.
- Si $z\in V$ y $z\notin P$, $V$ sirve a $P$ exactamente cuando $|V'|=|P|$ y $V'\preceq P\cup\{g\}$.
- Si $z\in P$ y $z\notin V$, $V$ sirve a $P$ exactamente cuando $|V|=|P'|+1$ y $P'\preceq V$.

*Prueba.* «Sirve» quiere decir que vale (i) o (ii) del §3. Usamos una forma equivalente de $\preceq$: $X\preceq Y$ si y solo si $|X|\le|Y|$ y, para cada $j\le|X|$, la $j$-ésima letra más pesada de $X$ no supera a la $j$-ésima de $Y$. Para verlo, tomamos como umbral $\theta$ esa letra de $X$; para la vuelta, tomamos $j=n_\theta(X)$. Llamamos *comparaciones* a esas desigualdades. El primer caso es la cuenta del Hecho 4: la misma letra más liviana en los dos lados agrega una comparación trivial. Segundo caso. La condición (i) pide $|V|=|P|$ y $P\preceq V$. La letra más liviana de $V$ es $z$, y $z\notin P$: la última comparación falla. La condición (ii) pide $|V|=|P|+1$ y $V\preceq P\cup\{g\}$. La última comparación es $z$ contra la letra más liviana de $P\cup\{g\}$: vale. Las otras son las de $V'\preceq P\cup\{g\}$. Tercer caso. La condición (ii) pide $V\preceq P\cup\{g\}$ con $|V|=|P|+1$. La letra más liviana de $P\cup\{g\}$ es $z$, y $z\notin V$: la última comparación falla. La condición (i) pide $|V|=|P|$ y $P\preceq V$. La última comparación es $z$ contra una letra de $V$: vale. Las otras son las de $P'\preceq V$. $\square$

*Lectura.* Sin $z$, la dominancia de un lado pide la mitad fuerte: $P\preceq V$ con tamaños iguales, o $V\preceq P\cup\{g\}$ con un tamaño más. En la ventana donde $z$ está de un solo lado, pide la otra mitad: $V'\preceq P\cup\{g\}$ con tamaños iguales, o $P'\preceq V$ con un tamaño más. Esas mitades son las que la dominancia de PEGADOS_Y_DOMINANCIA agrega. Si $g$ es la letra más pesada, comparan los conjuntos corridos un lugar. Por eso una letra liviana da holgura. Sea $z$ un punto aislado. Con $z$ primero en todas las disposiciones no hay ganancia: las condiciones son las del sistema sin $z$. Con $z$ último en todas, tampoco. Dato de exploración, sin control: tomamos los 6 y 15 sistemas sin pila de 7 y 8 puntos, y 400 de los de 9 puntos, con un punto aislado más liviano. Ninguno tiene una pila con $z$ en una punta de cada disposición. La holgura sale de mover $z$ por el medio.

**Exploración sin control.** No hay programa en el repositorio para estos datos.

- Búsqueda local de un contraejemplo de T3-D en la forma de un lado. Cinco corridas de 25 minutos, con 10, 11 y 12 puntos. Parten de sistemas al azar y de sistemas de Steiner de 13 y 15 puntos sin algunos puntos. Cambian rótulos y ternas para bajar la cantidad de últimos puntos buenos. Visitaron 807 123 sistemas rotulados. El mínimo fue 7 últimos puntos buenos. Ninguno quedó sin pila. R3B, §12, ya tenía una búsqueda parecida, de 10 a 15 puntos.
- $PG(3,2)$ con un plano de Fano de rotulado malo. Con el plano en los 7 rótulos más pesados, los 15 últimos puntos sirvieron en 4 rotulados. Con el plano en los 7 más livianos, sirvieron exactamente los 7 puntos del plano en 421 rotulados.
- Punto aislado en otro rango. En los 1920 sistemas del §6, un punto aislado de rango $0$ a $6$ arregla el orden puro en todos. Con rango $7$ u $8$ lo arregla en 1674.
- Sistema de Steiner de 13 puntos, entero y sin dos puntos, con 150 rotulados al azar de cada uno. El orden puro tuvo pila de un lado en todos.
- Reglas fijas para ordenar los bloques de cada palabra, en el orden puro. Probamos diez: por letra máxima, por letra mínima o por promedio, creciente o decreciente, y con las sueltas o las parejas primero. Probamos también alternar dos reglas según la paridad del centro. Ninguna da pila en todos los sistemas que la tienen. Con 7 puntos, la mejor es el promedio creciente: 4030 de 5590. Una pila no sale de una regla local de este tipo.
- Las mismas reglas con un punto aislado más liviano que todos, y con el lugar de ese punto libre en cada disposición. Tampoco sirven. Con 6 puntos más el punto aislado, la mejor regla da pila en 258 de 271 sistemas. Alternar dos reglas da 260. La Pregunta Z no sale de una regla fija con una letra libre.
- Extensión de una pila dada. No toda pila de un prefijo se extiende, ni siquiera con la letra $g$ suelta en la palabra nueva. Ejemplo de 6 puntos: las ternas $015$ y $235$. La palabra del centro $4$ tiene cuatro letras sueltas. Con las letras en el orden $0,2,3,1$ esa disposición sale de una pila y no tiene extensión al centro $5$. El sistema tiene pila con otras disposiciones. Una prueba debe elegir la pila entera, no extenderla paso a paso.

**Obstrucciones para una prueba de T3-D.**

- El invariante de punta no alcanza (§7).
- Una palabra nueva con dos parejas ya pide elegir la disposición anterior mirando esa palabra. Es lo que hace el Lema 4 de REGIMEN_LEXICOGRAFICO con la terna.
- Las parejas de dos palabras seguidas forman caminos y ciclos alternados. Un ciclo solo se ordena bien en un tramo seguido. Dos transiciones seguidas piden tramos distintos para las mismas parejas.
- La pila de un lado no se restringe a los puntos más pesados. El punto aislado del §6 lo muestra.

## 9. Controles

`control_dominancia_un_lado.py` tiene estas partes.

- Parte 0. Compara dos formas de calcular $\preceq$.
- Parte 1. Lema 1. Sortea transiciones con orden de inserción libre y rectas de hasta 4 puntos. Si la transición es de un lado, comprueba la compatibilidad con pesos enteros: $e=0$, escalones, sorteos con empates y sorteos sin empates, con $N=\sum e$ y con $N$ mayor.
- Parte 2. Hechos 2 y 3. Sortea transiciones en el orden por peso con último punto libre. Compara el criterio de parejas con la compatibilidad para los pesos de prueba, con $N>\sum e$. Los escalones del Paso 4 están entre esos pesos. Comprueba que una transición de un lado cumple el criterio.
- Parte 3. Plano de Fano: los tres modos en los 30 rotulados, el ejemplo del §7 y todos los sistemas rotulados de 3 a 7 puntos.
- Parte 4. Las listas del control previo: últimos puntos buenos, punto aislado, primer prefijo malo y cima de los sistemas malos mínimos. Las listas se regeneran con `python3 -B control_dominancia_ternas.py n 6 2000 archivo`, con $n=7$, $8$ y $9$. Cada renglón de una lista tiene un número y las ternas de un sistema. El número es el tamaño del primer prefijo sin pila de dominancia, según el control previo. No es una terna: los controles de esta nota lo saltean. Las listas incluyen sistemas con puntos sin ternas.
- Parte 5. Los planos apilados.

La búsqueda prueba varios órdenes de los bloques, con topes de estados crecientes. Un orden distinto cambia el tiempo y no la respuesta. El último intento no tiene tope.

`control_puente_r1.py` es el control del §2. Importa los programas de R3 y de R3B.

`control_punto_aislado.py` es el control del Hecho 6, de su corolario y del dato de la Pregunta G1. Uso: `python3 -B control_punto_aislado.py 3`. Tarda unos 2 minutos con 3 procesos.

`control_cima_una_pareja.py` es el control del Hecho 8. Importa el control de esta nota. Arma la disposición de la prueba para toda disposición anterior, en los sistemas de 5 a 7 puntos con la cima en a lo sumo una terna. Revisa órdenes al azar con la hipótesis de peso, los dos ejemplos de la nota y la consecuencia 1 hasta 8 puntos. Uso: `python3 -B control_cima_una_pareja.py`. Tarda 25 segundos.

`control_grado_minimo.py` es el control del dato de la Pregunta D2. Lee las listas de 7 y de 9 puntos. Su Parte 3 es la prueba dirigida de la forma equivalente. Uso: `python3 -B control_grado_minimo.py lista7 lista9`. Tarda un minuto.

`control_d2_diez.py` es el control de la prueba dirigida de D2 con 10 puntos. Lee la lista de 9 puntos. Uso: `python3 -B control_d2_diez.py lista9 procesos`. Tarda dos minutos con 3 procesos.

`control_prop_cinco.py` es el control de la Proposición 5. Importa el control del Hecho 7. Recorre los sistemas de 5 a 8 puntos. Uso: `python3 -B control_prop_cinco.py 3`. Tarda 20 segundos con 3 procesos.

`control_aciclicos_dominancia.py` es el control de los corolarios C y D con dominancia. Importa el control del Hecho 8. Sortea sistemas acíclicos con semilla fija. Uso: `python3 -B control_aciclicos_dominancia.py`. Tarda un segundo.

Para repetir el recorrido directo de G1 con 9 puntos, ejecutar `python3 -u -B control_g1_nueve.py 9 6`. Requiere `control_dominancia_un_lado.py` y ningún archivo de fallas. Se procesan lotes de 400 sistemas, con una tabla de resultados reutilizables para los sistemas de 8 puntos en cada proceso.

`control_g1_listas.py` es el control del dato de 9 y 10 puntos de la Pregunta G1. Lee la lista de 9 puntos. Uso: `python3 -B control_g1_listas.py lista9`. Tarda un minuto.

`control_hilos.py` es el control del Hecho 7 y de la Proposición 4. Arma las pilas como dicen las pruebas y revisa cada palabra y cada transición. Uso: `python3 -B control_hilos.py 3`. Tarda 5 segundos.

`control_m_diez.py` es el control de la Proposición 3. Importa el control de esta nota y lee la lista de 9 puntos. Uso: `python3 -B control_m_diez.py 4 lista9`. Tarda 7 minutos con 4 procesos.

`control_conjetura_m.py` es el control de la Conjetura M del §8. Importa el control de esta nota. Lee las listas de 7 y de 9 puntos. Sortea sistemas de 10 a 12 puntos con semilla fija. En cada sistema sin pila en el orden puro calcula el primer prefijo malo y los últimos puntos buenos. Cuenta también los primeros prefijos malos de 10 puntos o más con cima llena. Uso: `python3 -B control_conjetura_m.py 4 20000 lista7 lista9`. Tarda 4 minutos con 4 procesos.

Los controles comprueban casos. Las pruebas del §3 al §5 y las de los Hechos 4 y 5 son a mano. La [revisión independiente](REVISION_DOMINANCIA_DE_UN_LADO.md) registra las rondas.
